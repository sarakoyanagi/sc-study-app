(function () {
  "use strict";

  const STORAGE_KEY = "scstudy_progress_v1";
  const NOTES_KEY = "scstudy_notes_v1";
  const WEAK_THRESHOLD = 0.7;

  const root = document.getElementById("app");
  let DATA = null; // { categories, periods, questions }
  let progress = loadProgress();
  let notes = loadNotes(); // { [qid]: [{q, a, ts}] }

  let state = {
    view: "home",
    selectedPeriods: null, // null = all
    queue: [],
    index: 0,
    sessionCorrect: 0,
    sessionAnswered: 0,
    answeredCurrent: false,
    noteQDraft: "",
    noteADraft: "",
  };

  function loadProgress() {
    try {
      return JSON.parse(localStorage.getItem(STORAGE_KEY)) || {};
    } catch (e) {
      return {};
    }
  }

  function saveProgress() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(progress));
  }

  function recordAnswer(qid, correct) {
    const rec = progress[qid] || { attempts: 0, correct: 0 };
    rec.attempts += 1;
    if (correct) rec.correct += 1;
    progress[qid] = rec;
    saveProgress();
  }

  function loadNotes() {
    try {
      return JSON.parse(localStorage.getItem(NOTES_KEY)) || {};
    } catch (e) {
      return {};
    }
  }

  function saveNotes() {
    localStorage.setItem(NOTES_KEY, JSON.stringify(notes));
  }

  function notesFor(qid) {
    return notes[qid] || [];
  }

  function addNote(qid, question, answer) {
    if (!notes[qid]) notes[qid] = [];
    notes[qid].push({ q: question, a: answer, ts: Date.now() });
    saveNotes();
  }

  function deleteNote(qid, idx) {
    if (!notes[qid]) return;
    notes[qid].splice(idx, 1);
    if (notes[qid].length === 0) delete notes[qid];
    saveNotes();
  }

  function totalNotesCount() {
    return Object.values(notes).reduce((sum, arr) => sum + arr.length, 0);
  }

  function resetAskState() {
    state.noteQDraft = "";
    state.noteADraft = "";
  }

  function saveManualNote(qid) {
    const q = state.noteQDraft.trim();
    const a = state.noteADraft.trim();
    if (!q && !a) return;
    addNote(qid, q, a);
    resetAskState();
    render();
  }

  function statsFor(questions) {
    let attempts = 0, correct = 0, attemptedQuestions = 0;
    questions.forEach((q) => {
      const rec = progress[q.id];
      if (rec && rec.attempts > 0) {
        attempts += rec.attempts;
        correct += rec.correct;
        attemptedQuestions += 1;
      }
    });
    const accuracy = attempts > 0 ? correct / attempts : null;
    return { attempts, correct, attemptedQuestions, total: questions.length, accuracy };
  }

  function fetchData() {
    fetch("data/questions.json")
      .then((r) => r.json())
      .then((json) => {
        DATA = json;
        state.selectedPeriods = new Set(DATA.periods.map((p) => p.code));
        render();
      })
      .catch((err) => {
        root.innerHTML = `<div style="padding:20px;color:#b0492f;">データの読み込みに失敗しました: ${err}</div>`;
      });
  }

  function filteredQuestions() {
    return DATA.questions.filter((q) => state.selectedPeriods.has(q.period_code));
  }

  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  function startQueue(questions) {
    state.queue = shuffle(questions);
    state.index = 0;
    state.sessionCorrect = 0;
    state.sessionAnswered = 0;
    state.answeredCurrent = false;
    state.view = "quiz";
    render();
  }

  function startAll() {
    startQueue(filteredQuestions());
  }

  function startWeak() {
    const qs = filteredQuestions();
    const catAcc = {};
    Object.keys(DATA.categories).forEach((c) => {
      const st = statsFor(qs.filter((q) => q.category === c));
      catAcc[c] = st.accuracy === null ? 0 : st.accuracy;
    });
    const weakCats = new Set(
      Object.keys(catAcc).filter((c) => catAcc[c] < WEAK_THRESHOLD)
    );
    const weakQs = qs.filter((q) => weakCats.has(q.category));
    startQueue(weakQs.length > 0 ? weakQs : qs);
  }

  function startGenre(catKey) {
    const qs = filteredQuestions().filter((q) => q.category === catKey);
    startQueue(qs);
  }

  function togglePeriod(code) {
    if (state.selectedPeriods.has(code)) {
      if (state.selectedPeriods.size > 1) state.selectedPeriods.delete(code);
    } else {
      state.selectedPeriods.add(code);
    }
    render();
  }

  function resetProgress() {
    if (confirm("学習履歴をすべてリセットします。よろしいですか？")) {
      progress = {};
      saveProgress();
      render();
    }
  }

  function goHome() {
    state.view = "home";
    render();
  }

  function answerChoice(letter) {
    if (state.answeredCurrent) return;
    const q = state.queue[state.index];
    const correct = letter === q.answer;
    state.answeredCurrent = true;
    state.sessionAnswered += 1;
    if (correct) state.sessionCorrect += 1;
    recordAnswer(q.id, correct);
    resetAskState();
    render(letter);
  }

  function nextQuestion() {
    resetAskState();
    if (state.index + 1 >= state.queue.length) {
      state.view = "result";
      render();
    } else {
      state.index += 1;
      state.answeredCurrent = false;
      render();
    }
  }

  function openNotes() {
    state.view = "notes";
    render();
  }

  function esc(s) {
    const d = document.createElement("div");
    d.textContent = s;
    return d.innerHTML;
  }

  function render(selectedLetter) {
    if (!DATA) return;
    if (state.view === "home") renderHome();
    else if (state.view === "quiz") renderQuiz(selectedLetter);
    else if (state.view === "result") renderResult();
    else if (state.view === "notes") renderNotes();
  }

  function renderHome() {
    const qs = filteredQuestions();
    const overall = statsFor(qs);
    const rateText = overall.attempts > 0
      ? `${Math.round(overall.accuracy * 100)}%`
      : "―";

    const periodChips = DATA.periods
      .map((p) => {
        const active = state.selectedPeriods.has(p.code) ? "active" : "";
        return `<button class="chip ${active}" data-period="${p.code}">${p.label}</button>`;
      })
      .join("");

    const genreRows = Object.entries(DATA.categories)
      .map(([key, label]) => {
        const catQs = qs.filter((q) => q.category === key);
        const st = statsFor(catQs);
        let rateClass = "none";
        let rateText2 = "―";
        if (st.accuracy !== null) {
          rateText2 = `${Math.round(st.accuracy * 100)}%`;
          rateClass = st.accuracy < WEAK_THRESHOLD ? "weak" : "strong";
        }
        return `
          <div class="genre-row" data-genre="${key}">
            <div>
              <span class="name">${esc(label)}</span>
              <span class="count">(${catQs.length}問)</span>
            </div>
            <div class="rate ${rateClass}">${rateText2}</div>
          </div>`;
      })
      .join("");

    root.innerHTML = `
      <div class="topbar"><h1>SC試験 学習</h1></div>
      <div class="summary-card">
        <div class="rate">${rateText}</div>
        <div class="sub">${overall.correct} / ${overall.attempts} 回答 (対象 ${qs.length}問)</div>
      </div>
      <div class="section-title">対象年度</div>
      <div class="chip-row">${periodChips}</div>
      <div class="big-buttons">
        <button class="btn" id="btn-all">全問学習</button>
        <button class="btn secondary" id="btn-weak">苦手ジャンルだけ</button>
      </div>
      <div class="section-title">ジャンル別正答率(タップでそのジャンルだけ学習)</div>
      <div class="genre-list">${genreRows}</div>
      <div class="big-buttons">
        <button class="btn ghost" id="btn-notes">マイノート (${totalNotesCount()}件)</button>
      </div>
      <button class="reset-link" id="btn-reset">学習履歴をリセット</button>
    `;

    root.querySelectorAll("[data-period]").forEach((el) =>
      el.addEventListener("click", () => togglePeriod(el.dataset.period))
    );
    root.querySelectorAll("[data-genre]").forEach((el) =>
      el.addEventListener("click", () => startGenre(el.dataset.genre))
    );
    document.getElementById("btn-all").addEventListener("click", startAll);
    document.getElementById("btn-weak").addEventListener("click", startWeak);
    document.getElementById("btn-notes").addEventListener("click", openNotes);
    document.getElementById("btn-reset").addEventListener("click", resetProgress);
  }

  function renderQuiz(selectedLetter) {
    const q = state.queue[state.index];
    const letters = ["ア", "イ", "ウ", "エ"];

    const choiceButtons = letters
      .map((letter) => {
        let cls = "";
        if (state.answeredCurrent) {
          if (letter === q.answer) cls = "correct";
          else if (letter === selectedLetter) cls = "wrong";
        }
        return `<button class="choice-btn ${cls}" data-letter="${letter}" ${state.answeredCurrent ? "disabled" : ""}>
          <span class="label">${letter}</span>${esc(q.choices[letter] || "")}
        </button>`;
      })
      .join("");

    let answerSection = "";
    if (state.answeredCurrent) {
      const isCorrect = selectedLetter === q.answer;
      answerSection = `
        <div class="answer-box">
          <div class="verdict ${isCorrect ? "ok" : "ng"}">${isCorrect ? "正解！" : "不正解"} 正解: ${q.answer}　${esc(q.choices[q.answer] || "")}</div>
          <div class="explanation">${esc(q.explanation).replace(/\n/g, "<br>")}</div>
          <div class="diagram-wrap"><img src="../${q.diagram}" onerror="this.style.display='none'"></div>
        </div>
        ${renderNotesAndAsk(q)}
        <button class="next-btn" id="btn-next">次へ</button>
      `;
    }

    root.innerHTML = `
      <div class="topbar">
        <button class="back" id="btn-back">← ホーム</button>
        <div class="progress">${state.index + 1} / ${state.queue.length}</div>
      </div>
      <div class="quiz-body">
        <div class="q-source">[${q.period_label} ${q.session_label} 問${q.no}] ${esc(q.category_label)}</div>
        <div class="q-text">${esc(q.question)}</div>
        ${choiceButtons}
        ${answerSection}
      </div>
    `;

    document.getElementById("btn-back").addEventListener("click", goHome);
    if (!state.answeredCurrent) {
      root.querySelectorAll(".choice-btn").forEach((el) =>
        el.addEventListener("click", () => answerChoice(el.dataset.letter))
      );
    } else {
      document.getElementById("btn-next").addEventListener("click", nextQuestion);

      root.querySelectorAll("[data-note-idx]").forEach((el) =>
        el.addEventListener("click", () => {
          deleteNote(q.id, Number(el.dataset.noteIdx));
          render(selectedLetter);
        })
      );

      const noteQInput = document.getElementById("note-q-input");
      if (noteQInput) {
        noteQInput.addEventListener("input", (e) => {
          state.noteQDraft = e.target.value;
        });
      }
      const noteAInput = document.getElementById("note-a-input");
      if (noteAInput) {
        noteAInput.addEventListener("input", (e) => {
          state.noteADraft = e.target.value;
        });
      }
      const btnSaveNote = document.getElementById("btn-save-note");
      if (btnSaveNote) {
        btnSaveNote.addEventListener("click", () => saveManualNote(q.id));
      }
    }
  }

  function renderNotes() {
    const entries = [];
    Object.keys(notes).forEach((qid) => {
      const q = DATA.questions.find((x) => x.id === qid);
      notes[qid].forEach((n, idx) => entries.push({ qid, q, n, idx }));
    });
    entries.sort((a, b) => b.n.ts - a.n.ts);

    const listHtml = entries.length
      ? entries
          .map(
            (e) => `
        <div class="note-item">
          <div class="q-source">${e.q ? `[${e.q.period_label} ${e.q.session_label} 問${e.q.no}] ${esc(e.q.category_label)}` : ""}</div>
          <div class="note-q">Q. ${esc(e.n.q)}</div>
          <div class="note-a">${esc(e.n.a).replace(/\n/g, "<br>")}</div>
          <button class="note-del" data-del-qid="${e.qid}" data-del-idx="${e.idx}">削除</button>
        </div>`
          )
          .join("")
      : `<div class="sub" style="text-align:center; padding:24px;">まだメモがありません</div>`;

    root.innerHTML = `
      <div class="topbar">
        <button class="back" id="btn-back">← ホーム</button>
        <h1>マイノート</h1>
        <div></div>
      </div>
      <div class="quiz-body">${listHtml}</div>
    `;

    document.getElementById("btn-back").addEventListener("click", goHome);
    root.querySelectorAll("[data-del-qid]").forEach((el) =>
      el.addEventListener("click", () => {
        deleteNote(el.dataset.delQid, Number(el.dataset.delIdx));
        renderNotes();
      })
    );
  }

  function renderNotesAndAsk(q) {
    const savedNotes = notesFor(q.id);
    const savedHtml = savedNotes
      .map(
        (n, idx) => `
        <div class="note-item">
          <div class="note-q">Q. ${esc(n.q)}</div>
          <div class="note-a">${esc(n.a).replace(/\n/g, "<br>")}</div>
          <button class="note-del" data-note-idx="${idx}">削除</button>
        </div>`
      )
      .join("");

    const askHtml = `
      <div class="ask-hint">わからない点はClaudeに直接聞いて、質問と回答をここに貼り付けて保存できます。</div>
      <textarea id="note-q-input" class="ask-input" placeholder="Claudeに聞いた質問">${esc(state.noteQDraft)}</textarea>
      <textarea id="note-a-input" class="ask-input" placeholder="Claudeの回答を貼り付け">${esc(state.noteADraft)}</textarea>
      <button class="btn" id="btn-save-note">メモとして保存</button>
    `;

    return `
      <div class="notes-box">
        <div class="section-title" style="margin:0 0 8px;">メモ${savedNotes.length ? ` (${savedNotes.length}件)` : ""}</div>
        ${savedHtml}
        <div class="ask-box">
          ${askHtml}
        </div>
      </div>
    `;
  }

  function renderResult() {
    const rate = state.sessionAnswered > 0
      ? Math.round((state.sessionCorrect / state.sessionAnswered) * 100)
      : 0;
    root.innerHTML = `
      <div class="topbar"><h1>結果</h1></div>
      <div class="result-card">
        <div class="big">${rate}%</div>
        <div class="sub">${state.sessionCorrect} / ${state.sessionAnswered} 問正解</div>
      </div>
      <div class="big-buttons">
        <button class="btn ghost" id="btn-home">ホームへ</button>
      </div>
    `;
    document.getElementById("btn-home").addEventListener("click", goHome);
  }

  fetchData();
})();
