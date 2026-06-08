async function loadCustomers() {

    let response = await fetch("/customers");
    let data = await response.json();

    let table = document.getElementById("tableBody");

    table.innerHTML = "";

    data.forEach(customer => {

        table.innerHTML += `
        <tr>
            <td>${customer.id}</td>
            <td>${customer.name}</td>
            <td>${customer.age}</td>
            <td>${customer.salary}</td>
            <td>${customer.spending}</td>
            <td>${customer.prediction}</td>

            <td>
                <button onclick="deleteCustomer(${customer.id})">
                    Delete
                </button>
            </td>
        </tr>
        `;
    });
}

async function addCustomer(){

    let customer = {
        name: document.getElementById("name").value,
        age: document.getElementById("age").value,
        salary: document.getElementById("salary").value,
        spending: document.getElementById("spending").value
    };

    await fetch("/add",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body: JSON.stringify(customer)
    });

    loadCustomers();
}

async function deleteCustomer(id){

    await fetch(`/delete/${id}`,{
        method:"DELETE"
    });

    loadCustomers();
}

loadCustomers();