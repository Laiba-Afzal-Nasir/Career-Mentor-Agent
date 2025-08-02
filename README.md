# 🎓 Career Mentor Agent

Yeh ek interactive career guidance system hai jo hamare interests ke base pe hume relevant career paths, unke liye required skills, aur job titles suggest karta hai — sab kuch intelligent agents ke through!

## 💡 Project Ka Objective

Is project ka goal hai ki user ke interests ke base pe:

1. Unke liye suitable careers suggest kiye jaayein.
2. Har career ke liye essential skills batayein.
3. Us career se related job titles list karein.

Yeh saara process multiple **AI agents** ke coordination se hota hai.

---

## 🧠 Agents Ka Breakdown

### 🔹 `Main Agent`
- Yeh primary coordinator hai.
- Sabse pehle user se uske **interests** puchhta hai.
- Phir handoff karta hai Career Agent ko, phir Skill Agent ko, aur end mein Job Agent ko.

### 🔹 `Career Agent`
- User ke interests ke base pe **5–7 career paths** suggest karta hai.
- Example: Agar interest programming hai toh suggest karega: Software Engineer, Data Scientist, etc.

### 🔹 `Skill Agent`
- Jab ek career select kiya jaata hai, toh yeh agent **get_career_roadmap** function use karke us career ke liye required skills batata hai.
- Jaise Software Engineer ke liye: Python, Data Structures, System Design.

### 🔹 `Job Agent`
- Career ke basis pe **common job roles** list karta hai.
- Jaise Software Engineer ke liye roles ho sakte hain: Backend Developer, Frontend Engineer, etc.

---

## 🛠️ Function Tools

### `get_career_roadmap(career: str) -> list[str]`
Yeh ek tool/function hai jo predefined mapping ke through skills return karta hai for each career.

```python
"Software Engineer" => ["Python", "Data Structures", "Algorithms", "System Design"]
"Data Scientist" => ["Python", "Statistics", "Machine Learning", "Data Visualization"]
"Graphic Designer" => ["Adobe Illustrator", "UX Design", "Portfolio"]