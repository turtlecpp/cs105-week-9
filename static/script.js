const button = document.querySelector("#theme");
function setTheme(dark) {
    document.body.classList.toggle("dark", dark);
    button.textContent = dark ? "Light mode" : "Dark mode";
}
button.addEventListener("click", () => {
    const dark = !document.body.classList.contains("dark");
    setTheme(dark);
    localStorage.setItem("theme", dark ? "dark" : "light");
});
setTheme(localStorage.getItem("theme") === "dark");
