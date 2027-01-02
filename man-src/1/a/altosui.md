---
title: "altosui(1)"
name: "altosui"
section: "1"
letter: "a"
url: "/docs/linux/man/1-altosui/"
description: "altosui – Rocket flight monitor"
---

<p>altosui – Rocket flight monitor</p> <h2>SYNOPSIS</h2>
<pre><code>altosui</code></pre><h2>DESCRIPTION</h2>
<p><i>altosui</i> connects to a TeleDongle or TeleMetrum device through a USB serial device. It provides a menu-oriented user interface to monitor, record and review rocket flight data.</p> <h2>USAGE</h2>
<p>When connected to a TeleDongle device, altosui turns on the radio receiver and listens for telemetry packets. It displays the received telemetry data, and reports flight status via voice synthesis. All received telemetry information is recorded to a file.</p>
<p>When connected to a TeleMetrum device, altosui can be used to configure the TeleMetrum, and to downloads the eeprom data and store it in a file.</p>
<p>A number of other menu options exist, including the ability to export flight data in different formats.</p> <h2>FILES</h2>
<p>All data log files are recorded into a user-specified directory (default ~/TeleMetrum). Files are named using the current date, the serial number of the reporting device, the flight number recorded in the data and either '.telem' for telemetry data or '.eeprom' for eeprom data.</p> <h2>AUTHOR</h2>
<p>Keith Packard</p>
