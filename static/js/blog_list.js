console.log("hello");

document.addEventListener("DOMContentLoaded", function () {
    const categorySelect = document.getElementById("categories");
    const posts = document.querySelectorAll(".post-card");

    categorySelect.addEventListener("change", function () {
        const selected = this.value;

        posts.forEach(post => {
            const postCategory = post.dataset.category;

            if (selected === "all" || postCategory === selected) {
                post.style.display = "block";
            } else {
                post.style.display = "none";
            }
        });
    });
});
