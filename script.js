// Function to make a request to Flask server
function controlLED(action) {
    const statusDiv = document.getElementById('status');
    const url = `http://192.168.0.148:5000/${action}`;  // Replace with the correct IP if needed

    // Log action to ensure it's working
    console.log(`Requesting action: ${action}`);

    // Make the AJAX request to the Flask server
    fetch(url)
        .then(response => response.json())
        .then(data => {
            // Update the status div with the server's response
            statusDiv.innerHTML = `Status: ${data.status}`;
        })
        .catch(error => {
            // In case of error, show the message
            statusDiv.innerHTML = 'Error: Could not communicate with the server';
        });
}
