function sendData(element, csrftoken, url) {
    let id = element.getAttribute("data-catid");
    let data = { articleId: id};
    // ------------------------------------------------------
    let icon = element.querySelector("i");
    if (icon.classList.contains("bi-heart")) {
        icon.classList.remove("bi-heart");
        icon.classList.add("bi-heart-fill");
    } else {
        icon.classList.remove("bi-heart-fill");
        icon.classList.add("bi-heart");
    }
    // ------------------------------------------------------
    fetch(url, {
        method: "POST",
        headers:{
            "Content-Type": "application/json",
            "X-CSRFToken": csrftoken
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(responseData => {
        if (icon.classList.contains("bi-heart-fill")) {
            alert(JSON.stringify(responseData));
        } else {
            alert("UnLike!");
        }
        
    })
    .catch(error => {
        alert(error);
    })
}

