const API_URL = "/api";

async function addUser() {
    const data = {
        name: document.getElementById('u_name').value,
        location: document.getElementById('u_loc').value,
        age: document.getElementById('u_age').value
    };
    await fetch(`${API_URL}/users`, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(data)
    });
    alert("User Created");
}

async function record() {
    const data = {
        user_id: document.getElementById('i_uid').value,
        product_id: document.getElementById('i_pid').value,
        action_type: document.getElementById('i_type').value
    };
    await fetch(`${API_URL}/interact`, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(data)
    });
    alert("Interaction Saved");
}