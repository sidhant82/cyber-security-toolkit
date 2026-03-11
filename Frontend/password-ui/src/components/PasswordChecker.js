import React, { useState } from "react";

function PasswordChecker() {

const [password,setPassword]=useState("");
const [result,setResult]=useState(null);

const getStrengthColor = () => {

if(!result) return "gray";

if(result.strength.includes("Weak")) return "red";

if(result.strength.includes("Medium")) return "yellow";

return "lime";

};

const scanPassword = async ()=>{

const res = await fetch("http://localhost:5000/check-password",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({password})

});

const data = await res.json();

setResult(data);

};

return(

<div className="card">

<h1>Password Checker Dashboard</h1>

<input
type="password"
placeholder="Enter password..."
value={password}
onChange={(e)=>setPassword(e.target.value)}
/>

<button onClick={scanPassword}>
Scan Password
</button>

{result && (

<div className="result">

<h3>Password Strength</h3>

<div className="meter">

<div
className="meter-bar"
style={{background:getStrengthColor()}}
></div>

</div>

<p>{result.strength}</p>

{/* ALERT MESSAGE FROM BACKEND */}

<p style={{color:"red",fontWeight:"bold"}}>
{result.alert}
</p>

<p>
Breach Status :
{result.breached ? "⚠ Password Found in Breach" : "✅ Safe"}
</p>

<p className="hash">{result.sha1}</p>

<h4>Security Suggestions</h4>

{result.analysis.length === 0
? <p>✔ Secure Password</p>
: result.analysis.map((item,i)=>(
<p key={i}>⚠ {item}</p>
))
}

</div>

)}

</div>

)

}

export default PasswordChecker