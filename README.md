<a href="https://jatinacharya421ai.github.io">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/chat-dark.svg" />
    <img src="assets/chat-light.svg" width="600" alt="A chat. Who is Jatin? A third-year Cyber Physical Systems student at Manipal Institute of Technology. What has he built? SENTINEL, a motor controller that knows when to doubt its sensors, and IrriGo, a robot that waters only the dry parts of a field. What is he learning now? Data structures and algorithms in Python, and generative AI." />
  </picture>
</a>

**[Portfolio](https://jatinacharya421ai.github.io)** · [LinkedIn](https://www.linkedin.com/in/jatin-acharya-36479628a/) · [Email](mailto:jatinacharya421@gmail.com) · [Resume](https://jatinacharya421ai.github.io/resume.pdf) · [NeetCode submissions](https://github.com/jatinacharya421ai/neetcode-submissions)

### 🚀 Featured projects

<table>
<tr>
<td width="40%" valign="top">

<a href="https://github.com/jatinacharya421ai/benchmate"><img src="assets/benchmate-answer.webp" width="100%" alt="BenchMate answering a question about a lost heartbeat at 80%, with the run it simulated, the fault code and a chart" /></a>

</td>
<td width="60%" valign="top">

#### 🤖 [BenchMate](https://github.com/jatinacharya421ai/benchmate)
Ask a motor testbench what would happen, and get an answer backed by a test it just ran.

One chat box sends each question to one of three **agents**, each limited to its own tools: run a simulated test on SENTINEL's C controller, query stored runs in **SQLite**, or search notes with **BM25**. Answers cite the run and time they came from. Uses **Gemini function calling**, with fixed rules as a fallback.

`Python` `FastAPI` `SQLite` `Gemini` `C` `Docker`

</td>
</tr>
<tr>
<td width="40%" valign="top">

<a href="https://jatinacharya421ai.github.io/sentinel/"><img src="assets/testbench.webp" width="100%" alt="The SENTINEL testbench: controller boards, motor and wheel, relay and emergency stop" /></a>

</td>
<td width="60%" valign="top">

#### 🛡️ [SENTINEL](https://github.com/jatinacharya421ai/sentinel) · [simulator](https://jatinacharya421ai.github.io/sentinel/)
A motor controller that scores how far it can trust its sensors, then limits its own power in steps.

An **STM32** drives the motor, two **Arduinos** carry data over **CAN**, and an **ESP32** publishes it over MQTT to a 3D interface and a Python diagnostic workstation. Across 57,670 recorded rows, no command broke the degraded or fail-safe limits.

Built with Aymaan Tihami at Manipal Institute of Technology.

`C` `STM32` `CAN` `ESP32` `MQTT` `Python` `scikit-learn`

</td>
</tr>
<tr>
<td width="40%" valign="top">

<a href="https://jatinacharya421ai.github.io/work/irrigo"><img src="assets/irrigo-poster.webp" width="100%" alt="IrriGo project poster: the robot, the base station, sensors and mobile robot architecture, and how it works" /></a>

</td>
<td width="60%" valign="top">

#### 🌾 [IrriGo](https://jatinacharya421ai.github.io/work/irrigo)
An agricultural robot that waters only the parts of a field that need it.

A stationary **base station** reads soil moisture across zones. When one dries out, it sends the **robot** a mission over Wi-Fi. The robot follows its path, avoids obstacles, runs its pump for a set time and goes back to patrol.

I wrote the robot's software in C and set up its Wi-Fi link. Presented at **Synchron'25**, the Sensors & Tech event at Manipal Institute of Technology. Built with Aymaan Tihami, Tarosh Singh and Aryan Patil.

`C` `Robotics` `IoT` `Sensor networks` `Wi-Fi` `Precision agriculture`

</td>
</tr>
</table>

### 📚 Learning

- **DSA, SQL, Python and OOP:** [150+ exercises solved in public](https://github.com/jatinacharya421ai/neetcode-submissions), most recently linked lists and stacks
- **IBM certificates (2026):** Python for Data Science, AI & Development · Generative AI: Prompt Engineering Basics · Generative AI: Introduction and Applications · Introduction to AI

### 🏅 Achievements

- 3rd, State English Debate Competition · 5th, State Badminton Championship

### Practice

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/jatinacharya421ai/jatinacharya421ai/output/github-snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/jatinacharya421ai/jatinacharya421ai/output/github-snake.svg" width="100%" alt="A snake eating my GitHub contributions, which grow back" />
</picture>
