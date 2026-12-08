const categories = {
  respiratory: ["cough","sore_throat","runny_nose","sneezing","shortness_of_breath","loss_of_smell"],
  general: ["fever","headache","fatigue","body_ache","chills","dizziness","weight_loss","muscle_weakness"],
  digestive: ["nausea","vomiting","diarrhea","abdominal_pain"],
  other: ["chest_pain","joint_pain","rash","itching","frequent_urination","increased_thirst","blurred_vision","back_pain","burning_urination","swelling"]
};
const labels = {
  sore_throat:"Sore throat", runny_nose:"Runny nose", body_ache:"Body ache",
  shortness_of_breath:"Shortness of breath", abdominal_pain:"Abdominal pain",
  frequent_urination:"Frequent urination", increased_thirst:"Increased thirst",
  blurred_vision:"Blurred vision", loss_of_smell:"Loss of smell",
  burning_urination:"Burning urination", muscle_weakness:"Muscle weakness",
  chest_pain:"Chest pain", joint_pain:"Joint pain", back_pain:"Back pain",
  weight_loss:"Unplanned weight loss"
};
const pretty = s => labels[s] || s.replaceAll("_"," ").replace(/\b\w/g,c=>c.toUpperCase());
let selected = new Set();
let activeCategory = "all";
const symptomList = document.getElementById("symptomList");
const search = document.getElementById("symptomSearch");
const analyzeBtn = document.getElementById("analyzeBtn");

function renderSymptoms(){
  const query = search.value.trim().toLowerCase();
  const visible = window.SYMPTOMS.filter(s => {
    const categoryMatch = activeCategory === "all" || (categories[activeCategory] || []).includes(s);
    return categoryMatch && pretty(s).toLowerCase().includes(query);
  });
  symptomList.innerHTML = visible.length ? visible.map(s => `
    <label class="symptom-option ${selected.has(s) ? "selected":""}">
      <input type="checkbox" value="${s}" ${selected.has(s)?"checked":""}>
      <span>${pretty(s)}</span>
    </label>`).join("") : '<div class="no-match">No matching symptoms found.</div>';
  symptomList.querySelectorAll("input").forEach(input => input.addEventListener("change", e => {
    e.target.checked ? selected.add(e.target.value) : selected.delete(e.target.value);
    renderSymptoms(); renderSelected();
  }));
}
function renderSelected(){
  document.getElementById("selectedCount").textContent = selected.size;
  document.getElementById("selectedHint").textContent = selected.size ? "Review your selected symptoms below" : "Your selections will appear here";
  document.getElementById("selectedChips").innerHTML = [...selected].map(s=>`<span class="chip">${pretty(s)}</span>`).join("");
  analyzeBtn.disabled = selected.size < 2;
}
document.getElementById("categoryTabs").querySelectorAll("button").forEach(btn=>btn.addEventListener("click",()=>{
  activeCategory=btn.dataset.category;
  document.querySelectorAll(".tab").forEach(t=>t.classList.toggle("active",t===btn));
  renderSymptoms();
}));
search.addEventListener("input",renderSymptoms);
document.getElementById("clearBtn").addEventListener("click",()=>{selected.clear();renderSymptoms();renderSelected();});
analyzeBtn.addEventListener("click",async()=>{
  analyzeBtn.disabled=true; analyzeBtn.innerHTML='<span>◌</span> Analysing patterns...';
  try{
    const response=await fetch("/api/predict",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({symptoms:[...selected]})});
    const data=await response.json();
    if(!response.ok) throw new Error(data.error || "Could not analyse symptoms.");
    showResults(data);
  }catch(err){alert(err.message);}
  finally{analyzeBtn.disabled=selected.size<2;analyzeBtn.innerHTML='<span>✦</span> Analyse symptom patterns <span class="arrow">→</span>';}
});
function showResults(data){
  document.getElementById("emptyState").classList.add("hidden");
  const root=document.getElementById("results");root.classList.remove("hidden");
  root.innerHTML=`
    <div class="result-summary"><b>Pattern analysis complete</b><p>${data.selected.length} symptoms reviewed · ${data.generated_at}</p></div>
    ${data.results.map((r,i)=>`<div class="result-item"><div class="result-row"><b>${i+1}. ${r.condition}</b><span class="score">${r.score} model score</span></div><div class="bar"><span style="width:${r.score}%"></span></div><small>${r.explanation}</small></div>`).join("")}
    <div class="result-warning"><b>Important limitation</b><br>These rankings come from a synthetic teaching dataset. They are not validated probabilities, diagnoses, or medical advice. Do not use them to make healthcare decisions. Consult a qualified clinician about symptoms.</div>`;
}
renderSymptoms();renderSelected();
