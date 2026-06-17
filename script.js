async function predictCareer(){

let data = {
    cgpa:Number(
        document.getElementById("cgpa").value
    ),
    programming:Number(
        document.getElementById("programming").value
    ),
    communication:Number(
        document.getElementById("communication").value
    ),
    maths:Number(
        document.getElementById("maths").value
    ),
    ai_interest:Number(
        document.getElementById("ai_interest").value
    )
};

let response = await fetch("/predict",{
    method:"POST",
    headers:{
        "Content-Type":"application/json"
    },
    body:JSON.stringify(data)
});

let result = await response.json();

document.getElementById("result").innerHTML =
`
<h2>Predicted Career:
${result.career}</h2>

<p>Recommended Skills:</p>

<ul>
${result.skills.map(skill =>
`<li>${skill}</li>`).join("")}
</ul>
`;
}