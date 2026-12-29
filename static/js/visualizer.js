// HTML elements
const container = document.getElementById("visualization-container");
const algorithmDropdown = document.getElementById("algorithm");
const arraySizeSlider = document.getElementById("array-size");
const playButton = document.getElementById("play-button");
const shuffleButton = document.getElementById("shuffle-button");
const saveButton = document.getElementById("save-button");
const exportButton = document.getElementById("export-button");

// current array
let currentArray = [];

/* Fetch Array from Flask */
async function fetchArray(size) {
    const response = await fetch(`/api/array?size=${size}`);
    const data = await response.json();
    return data.array;
}

// array size control
arraySizeSlider.addEventListener("input", async function() {
    stopSorting();
    resetExecutionFooter();
    resetFooterFeedback();
    const size = arraySizeSlider.value;
    const array = await fetchArray(size);
    currentArray = array;
    renderArray(array);
});

// algorithm dropdown event listener
algorithmDropdown.addEventListener("change", function() {
    resetExecutionFooter();
});

// play button
playButton.addEventListener("click", async function() {
    if (isSorting) {
        clearInterval(animationTimer);
        animationTimer = null;
        isSorting = false;
        return;
    }
    if (sortingSteps.length === 0) {
        const statistics = await fetchSortingSteps(currentArray);

        lastExecution = {algorithm: algorithmDropdown.options[algorithmDropdown.selectedIndex].text, array_size: currentArray.length, execution_time: (statistics.execution_time * 1000).toFixed(2), iterations: statistics.iterations};

        showExecutionResult(statistics);
    }
    const targetDuration = 2000;
    const minInterval = 10;
    const interval = Math.max(minInterval, targetDuration / sortingSteps.length);
    animationTimer = setInterval(animateSorting, interval);
    isSorting = true;
});

// shuffle button
shuffleButton.addEventListener("click", async function() {
    stopSorting();
    resetExecutionFooter();
    resetFooterFeedback();
    const size = arraySizeSlider.value;
    const array = await fetchArray(size);
    currentArray = array;
    renderArray(array);
});

// save button
saveButton.addEventListener("click", function() {
    if (lastExecution === null) {
        showFooterFeedback("No completed execution available to save.");
        return;
    }
    savedRecords.push({...lastExecution});
    showFooterFeedback("Execution successfully added to export list.");
    console.log(savedRecords);
});

// export button
exportButton.addEventListener("click", async function() {
    if (savedRecords.length === 0) {
        showFooterFeedback("No saved executions available to export.");
        return;
    }
    try {
        const response = await fetch("/api/export", {method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify({records: savedRecords})});
        if (!response.ok) {
            throw new Error("CSV export failed.");
        }
        const blob = await response.blob();
        const url = URL.createObjectURL(blob);
        const link = document.createElement("a");
        link.href = url;
        link.download = "sorting_results.csv";
        link.click();
        URL.revokeObjectURL(url);
        showFooterFeedback("CSV file exported successfully.");
    } catch (error) {
        showFooterFeedback("Unable to export CSV file.");
        console.error(error);
    }
});

// saved execution
let savedRecords = [];
let lastExecution = null;

// initial array
fetchArray(arraySizeSlider.value).then(array => {
    currentArray = array;
    renderArray(array);

    updateExecutionPreview();
});

// render array
function renderArray(array, step = null) {
    container.innerHTML = "";
    array.forEach((value, index) => {
        const bar = document.createElement("div");
        bar.classList.add("bar");
        bar.style.height = `${value / array.length * 100}%`;
        if (step !== null) {
            if (step.sorted.includes(index)) {
                bar.classList.add("sorted");
            }
            else if (step.comparing.includes(index)) {
                bar.classList.add("comparing");
            }
        }
        container.appendChild(bar);
    });
}

// animation state
let sortingSteps = [];
let currentStep = 0;
let isSorting = false;
let animationTimer = null;

// fetch sorting steps
async function fetchSortingSteps(array) {
    const response = await fetch("/api/sort", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            array: array,
            algorithm: algorithmDropdown.value
        })
    });
    const data = await response.json();
    sortingSteps = data.steps;
    currentStep = 0;
    return data.statistics;
}

// animate sorting
function animateSorting() {
    if (currentStep >= sortingSteps.length) {
        clearInterval(animationTimer);
        animationTimer = null;
        isSorting = false;
        return;
    }
    const step = sortingSteps[currentStep];
    renderArray(step.array, step);
    currentStep++;
}

// stop sorting
function stopSorting() {
    clearInterval(animationTimer);
    animationTimer = null;
    isSorting = false;
    sortingSteps = [];
    currentStep = 0;
}

// footer execution
function updateExecutionPreview() {
    document.getElementById("element-count").textContent = arraySizeSlider.value;
    const algorithm = algorithmDropdown.options[algorithmDropdown.selectedIndex].text;
    document.getElementById("algorithm-name").textContent = algorithm;
}
function showExecutionResult(statistics) {
    const executionTime = (statistics.execution_time * 1000).toFixed(2);
    document.getElementById("execution-time").textContent = `${executionTime}ms`;
    document.getElementById("iteration-count").textContent = statistics.iterations;
    document.getElementById("execution-result").hidden = false;
}
function resetExecutionFooter() {
    document.getElementById("execution-result").hidden = true;
    updateExecutionPreview();
}

// footer feedback
function showFooterFeedback(message) {
    document.getElementById("execution-info").hidden = true;
    const feedback = document.getElementById("footer-feedback");
    feedback.textContent = message;
    feedback.hidden = false;
}
function resetFooterFeedback() {
    document.getElementById("footer-feedback").hidden = true;
    document.getElementById("execution-info").hidden = false;
}