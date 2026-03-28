function analyze() {
    let text = document.getElementById("inputText").value;

    fetch("/analyze", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ text: text })
    })
    .then(res => res.json())
    .then(data => {

        let color = data.score < 50 ? "#cb6a6a" : "#ddffdd";

        document.getElementById("result").innerHTML =
            `<div style="background:${color}; padding:15px; border-radius:10px;">
                
                <h3>🔍 Result</h3>

                <p><b>Trust Score:</b> ${data.score}%</p>

                <div style="background:#ccc; border-radius:10px; overflow:hidden; margin:10px 0;">
                    <div style="width:${data.score}%; background:green; color:white; padding:5px;">
                        ${data.score}%
                    </div>
                </div>

                <p><b>Buzzwords:</b> ${data.buzzwords.join(", ") || "None"}</p>
                <p><b>Analysis:</b> ${data.analysis}</p>

            </div>`;
    });
    
}