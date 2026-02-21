let __currentPage = 1;
const __defaultPerPage = 10;

function normalizePagedResponse(data) {
    if (Array.isArray(data)) {
        return {
            items: data,
            pagination: {
                page: 1,
                per_page: data.length || __defaultPerPage,
                total: data.length,
                pages: 1,
                has_prev: false,
                has_next: false
            }
        };
    }

    return {
        items: data?.items || [],
        pagination: data?.pagination || {
            page: 1,
            per_page: __defaultPerPage,
            total: 0,
            pages: 1,
            has_prev: false,
            has_next: false
        }
    };
}

function renderStandardPagination(targetId, pagination, onPageChange) {
    const container = document.getElementById(targetId);
    if (!container) return;

    const page = pagination.page || 1;
    const pages = pagination.pages || 1;
    const total = pagination.total || 0;

    if (pages <= 1) {
        container.innerHTML = "";
        return;
    }

    container.innerHTML = `
        <div class="d-flex justify-content-between align-items-center mt-3">
            <div class="text-muted small">Total: ${total}</div>
            <div class="btn-group">
                <button class="btn btn-sm btn-outline-secondary" ${!pagination.has_prev ? "disabled" : ""} id="${targetId}-prev">Prev</button>
                <button class="btn btn-sm btn-outline-primary disabled">Page ${page} of ${pages}</button>
                <button class="btn btn-sm btn-outline-secondary" ${!pagination.has_next ? "disabled" : ""} id="${targetId}-next">Next</button>
            </div>
        </div>
    `;

    const prevBtn = document.getElementById(`${targetId}-prev`);
    const nextBtn = document.getElementById(`${targetId}-next`);
    if (prevBtn) prevBtn.onclick = () => onPageChange(page - 1);
    if (nextBtn) nextBtn.onclick = () => onPageChange(page + 1);
}

function loadData(page = 1) {
    __currentPage = page;
    $.ajax({
        url: `/api/crud/${ENTITY}?page=${page}&per_page=${__defaultPerPage}`,
        type: "GET",
        success: function (data) {
            const payload = normalizePagedResponse(data);
            renderDataInTable(payload.items || []);
            renderStandardPagination("pagination-controls", payload.pagination, loadData);
        },
        error: function (err) {
            console.error(err);
            Swal.fire("Error", "Failed to load data", "error");
        }
    });
}

function getAllUsers(ENTITY) {
    return $.ajax({
        url: `/api/crud/${ENTITY}?page=1&per_page=100`,
        type: "GET"
    })
    .then(data => normalizePagedResponse(data).items || [])
    .catch(err => {
        console.error(err);
        Swal.fire("Error", "Failed to load data", "error");
        return [];
    });
}


async function getData(ENTITY) {
    try {
        const data = await $.ajax({
            url: `/api/crud/${ENTITY}?page=1&per_page=100`,
            type: "GET"
        });

        return normalizePagedResponse(data).items || [];
    } catch (err) {
        console.error(err);
        Swal.fire("Error", "Failed to load data", "error");
        return [];
    }
}



function addNewRecord(payload) {
    fetch(`/api/crud/${ENTITY}`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(payload)
    })
    .then(res => {
        if (!res.ok) {
            throw new Error("Failed to save");
        }
        return res.json();
    })
    .then(() => {
        Swal.fire("Success", "User added successfully", "success");
        loadData(1);
    })
    .catch(err => {
        console.error(err);
        Swal.fire("Error", "Failed to add user", "error");
    });
}



function updateRecord(id, payload) {
    fetch(`/api/crud/${ENTITY}/${id}`, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(payload)
    })
    .then(res => {
        if (!res.ok) {
            throw new Error("Failed to update");
        }
        return res.json();
    })
    .then(() => {
        Swal.fire("Success", "User updated successfully", "success");
        loadData(__currentPage);
    })
    .catch(err => {
        console.error(err);
        Swal.fire("Error", "Failed to update user", "error");
    });
}

function deleteItem(id) {
    fetch(`/api/crud/${ENTITY}/${id}`, {
        method: "DELETE"
    }).then(() => loadData(__currentPage));
}

function deleteBook(id) {
    fetch(`/api/crud/${ENTITY}/${id}`, {
        method: "DELETE"
    }).then(() => getBooksData(__currentPage));
}

function updateBookRecord(id, payload) {
    fetch(`/api/${ENTITY}/${id}`, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(payload)
    })
    .then(res => {
        if (!res.ok) {
            throw new Error("Failed to update");
        }
        return res.json();
    })
    .then(() => {
        Swal.fire("Success", "User updated successfully", "success");
        getBooksData(__currentPage);
    })
    .catch(err => {
        console.error(err);
        Swal.fire("Error", "Failed to update user", "error");
    });
}

function getBooksData(page = 1) {
    __currentPage = page;
    $.ajax({
        url: `/api/${ENTITY}?page=${page}&per_page=${__defaultPerPage}`,
        type: "GET",
        success: function (data) {
            const payload = normalizePagedResponse(data);
            renderDataInTable(payload.items || []);
            renderStandardPagination("pagination-controls", payload.pagination, getBooksData);
        },
        error: function (err) {
            console.error(err);
            Swal.fire("Error", "Failed to load data", "error");
        }
    });
}
function addBookRecord(payload) {
    const formData = new FormData();
    formData.append("booktitle", payload.booktitle);
    formData.append("bookprice", payload.bookprice);
    formData.append("bookquantity", payload.bookquantity);
    
  //  formData.append("categories", payload.categories);
  //  formData.append("authors", payload.authors);
   
    payload.categories.forEach(c => formData.append("categories[]", c));
    payload.authors.forEach(a => formData.append("authors[]", a));

    for (let [key, value] of formData.entries()) {
    console.log(key, value);
}


     const imageFile = document.getElementById("bookImage").files[0];
    if (imageFile) {
        formData.append("image", imageFile);
    }


    fetch(`/api/${ENTITY}`, {
       method: "POST",
       body: formData  
    })
    .then(res => {
        if (!res.ok) {
            throw new Error("Failed to save");
        }
        return res.json();
    })
    .then(() => {
        Swal.fire("Success", "User added successfully", "success");
        getBooksData(1);
    })
    .catch(err => {
        console.error(err);
        Swal.fire("Error", "Failed to add user", "error");
    });
}
