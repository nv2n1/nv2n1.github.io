---
title: "pmx485-test(1)"
name: "pmx485-test"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmx485-test/"
description: "pmx485-test – Modbus communications testing with a Powermax Plasma Cutter"
---

<p><b>pmx485-test</b> - Modbus communications testing with a Powermax Plasma Cutter</p> <h2>SYNOPSIS</h2>
<pre><code>pmx485-test</code></pre><h2>DESCRIPTION</h2>
<p>pmx485 is a python script for testing communications with a Hypertherm Powermax plasma cutter using the Modbus ASCII protocol over RS485.</p> <h2>USAGE</h2>
<p>Select the correct port from the list of available ports.</p>
<p>Check RS485 to establish communications.</p>
<p>Changing MODE, CURRENT, or PRESSURE will change the corresponding value on the <br/> Powermax and the new value will be reported back to the test panel.</p>
<p>Check PANEL to end communication.</p> <h2>AUTHOR</h2>
<p>Phillip Carter</p> <h2>LICENSE</h2>
<p>GPL</p>
