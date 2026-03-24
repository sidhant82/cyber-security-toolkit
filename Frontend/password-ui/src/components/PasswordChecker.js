import React, { useState } from "react";

function PasswordChecker() {

const [password,setPassword]=useState("");
const [result,setResult]=useState(null);

// 🔥 NEW: Add leak password state
const [leakPassword,setLeakPassword]=useState("");
const [message,setMessage]=useState("");


// -------- Strength Color --------

const getStrengthColor = () => {

if(!result) return "gray";

if(result.strength.includes("Weak")) return "red";

if(result.strength.includes("Medium")) return "orange";

return "lime";

};


// -------- Check Password --------

const scanPassword = async ()=>{

try{

const res = await fetch("http://localhost:5000/check-password",{

method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({password})

});

const data = await res.json();

setResult(data);

}catch(err){
console.log(err);
}

};


// -------- 🔥 Add Leak Password --------

const addLeakPassword = async ()=>{

if(!leakPassword){
setMessage("⚠ Enter password first");
return;
}

try{

const res = await fetch("http://localhost:5000/add-leak",{

method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({password: leakPassword})

});

const data = await res.json();

setMessage(data.message || "Added!");

setLeakPassword("");

}catch(err){
setMessage("❌ Error adding password");
}

};


// -------- UI --------

return(

<div className="card">

<h1>Password Strength Analyzer with Breach Check Dashboard</h1>

{/* -------- PASSWORD INPUT -------- */}

<input
type="password"
placeholder="Enter password..."
value={password}
onChange={(e)=>setPassword(e.target.value)}
/>

<button onClick={scanPassword}>
Scan Password
</button>


{/* -------- RESULT -------- */}

{result && (

<div className="result">

<h3>Password Strength</h3>

<div className="meter">

<div
className="meter-bar"
style={{
background:getStrengthColor(),
width:
result.strength.includes("Weak") ? "33%" :
result.strength.includes("Medium") ? "66%" :
"100%"
}}
></div>

</div>

<p>{result.strength}</p>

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


{/* -------- 🔥 ADD LEAK PASSWORD -------- */}

<div style={{marginTop:"30px"}}>

<h3>🔥 Add Leaked Password</h3>

<input
type="text"
placeholder="Enter leaked password..."
value={leakPassword}
onChange={(e)=>setLeakPassword(e.target.value)}
/>

<button onClick={addLeakPassword}>
Add Leak
</button>

<p style={{color:"lime",marginTop:"10px"}}>
{message}
</p>

</div>

</div>

)

}

export default PasswordChecker;