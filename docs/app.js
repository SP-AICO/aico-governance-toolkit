(function () {
  "use strict";

  var data = window.AICO_SCAN_DATA;
  if (!data) {
    var title = document.getElementById("page-title");
    if (title) title.textContent = "Tool unavailable: questions data missing.";
    return;
  }

  var answers = {};
  var lang = (navigator.language || "en").toLowerCase().indexOf("it") === 0 ? "it" : "en";

  function tr(obj) {
    return obj && (obj[lang] || obj.en) || "";
  }

  function byId(id) {
    return document.getElementById(id);
  }

  function setHeader() {
    document.documentElement.lang = lang;
    byId("page-title").textContent = tr(data.title);
    byId("page-subtitle").textContent = tr(data.subtitle);
    byId("disclaimer").textContent = tr(data.disclaimer);
    byId("privacy").textContent = tr(data.privacy);
    byId("lang-label").textContent = tr(data.ui.language);
    byId("reset-btn").textContent = tr(data.ui.reset);
    byId("print-btn").textContent = tr(data.ui.print);
    byId("footer-text").textContent = tr(data.ui.footer);
    byId("repo-link").textContent = tr(data.ui.repo_link);
    byId("sources-link").textContent = tr(data.ui.source_link);
    byId("advisor-link").textContent = tr(data.ui.advisor_link);
    byId("results-title").textContent = tr(data.ui.results_title);
    byId("score-label").textContent = tr(data.ui.score);
    byId("score-total").textContent = tr(data.ui.total_of);
    byId("actions-title").textContent = tr(data.ui.next_actions);
  }

  function renderQuestions() {
    var container = byId("questions");
    container.innerHTML = "";

    data.dimensions.forEach(function (dim, index) {
      var section = document.createElement("section");
      section.className = "dimension";

      var number = document.createElement("p");
      number.className = "dimension-id";
      number.textContent = String(index + 1).padStart(2, "0");

      var heading = document.createElement("h2");
      heading.textContent = tr(dim.name);

      section.appendChild(number);
      section.appendChild(heading);

      dim.questions.forEach(function (question) {
        var fieldset = document.createElement("fieldset");
        fieldset.className = "question";

        var legend = document.createElement("legend");
        legend.textContent = tr(question.text);
        fieldset.appendChild(legend);

        var options = document.createElement("div");
        options.className = "options";

        data.scale.forEach(function (item) {
          var label = document.createElement("label");
          label.className = "option";

          var input = document.createElement("input");
          input.type = "radio";
          input.name = question.id;
          input.value = String(item.value);
          input.checked = answers[question.id] === item.value;
          input.addEventListener("change", function () {
            answers[question.id] = item.value;
            update();
          });

          var text = document.createElement("span");
          text.textContent = item.value + " — " + tr(item.label);

          label.appendChild(input);
          label.appendChild(text);
          options.appendChild(label);
        });

        fieldset.appendChild(options);
        section.appendChild(fieldset);
      });

      container.appendChild(section);
    });
  }

  function setProgress() {
    var answered = Object.keys(answers).length;
    byId("progress").textContent = tr(data.ui.answered).replace("{n}", String(answered));
  }

  function update() {
    setProgress();
    setHeader();

    var answered = Object.keys(answers).length;
    var results = byId("results");
    if (answered !== 10) {
      results.hidden = true;
      return;
    }

    var dimensionScores = data.dimensions.map(function (dim) {
      var score = dim.questions.reduce(function (sum, question) {
        return sum + Number(answers[question.id] || 0);
      }, 0);
      return { dim: dim, score: score };
    });

    var total = dimensionScores.reduce(function (sum, item) {
      return sum + item.score;
    }, 0);

    var band = data.bands.find(function (item) {
      return total >= item.min && total <= item.max;
    });

    results.hidden = false;
    byId("score-value").textContent = String(total);
    byId("band-name").textContent = band ? tr(band.name) : "";
    byId("band-summary").textContent = band ? tr(band.summary) : "";

    var dimensions = byId("dimensions");
    dimensions.innerHTML = "";

    dimensionScores.forEach(function (item) {
      var row = document.createElement("div");
      row.className = "dim-row";

      var head = document.createElement("div");
      head.className = "dim-head";
      var name = document.createElement("span");
      name.textContent = tr(item.dim.name);
      var value = document.createElement("strong");
      value.textContent = item.score + "/4";
      head.appendChild(name);
      head.appendChild(value);

      var bar = document.createElement("div");
      bar.className = "bar";
      bar.setAttribute("role", "progressbar");
      bar.setAttribute("aria-valuemin", "0");
      bar.setAttribute("aria-valuemax", "4");
      bar.setAttribute("aria-valuenow", String(item.score));
      bar.setAttribute("aria-label", tr(item.dim.name) + " " + item.score + "/4");

      var fill = document.createElement("span");
      fill.style.width = (item.score / 4 * 100) + "%";
      bar.appendChild(fill);

      row.appendChild(head);
      row.appendChild(bar);
      dimensions.appendChild(row);
    });

    var actions = byId("actions");
    actions.innerHTML = "";
    var low = dimensionScores.filter(function (item) {
      return item.score < 4;
    });

    if (low.length === 0) {
      var good = document.createElement("p");
      good.className = "all-good";
      good.textContent = tr(data.ui.all_good);
      actions.appendChild(good);
    } else {
      var list = document.createElement("ul");
      list.className = "actions-list";
      low.forEach(function (item) {
        var entry = document.createElement("li");
        var strong = document.createElement("strong");
        strong.textContent = tr(item.dim.name) + ": ";
        entry.appendChild(strong);
        entry.appendChild(document.createTextNode(tr(item.dim.action)));
        list.appendChild(entry);
      });
      actions.appendChild(list);
    }
  }

  function setLanguage(next) {
    lang = next;
    document.querySelectorAll(".lang-switch button").forEach(function (button) {
      button.setAttribute("aria-pressed", button.getAttribute("data-lang") === lang ? "true" : "false");
    });
    renderQuestions();
    update();
  }

  document.querySelectorAll(".lang-switch button").forEach(function (button) {
    button.addEventListener("click", function () {
      setLanguage(button.getAttribute("data-lang"));
    });
  });

  byId("print-btn").addEventListener("click", function () {
    window.print();
  });

  byId("scan-form").addEventListener("reset", function () {
    answers = {};
    window.setTimeout(function () {
      renderQuestions();
      update();
    }, 0);
  });

  byId("page-title").textContent = tr(data.title);
  setHeader();
  renderQuestions();
  update();
})();
