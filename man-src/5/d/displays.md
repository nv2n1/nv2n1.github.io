---
title: "displays(5)"
name: "displays"
section: "5"
letter: "d"
url: "/docs/linux/man/5-displays/"
description: "displays – Display Configuration File"
---

<p>displays – Display Configuration File</p> <h2>DESCRIPTION</h2>
<p>The interactive graphics programs Caesar, Magic, and Gremlin use two separate terminals: a text terminal from which commands are issued, and a color graphics terminal on which graphical output is displayed. These programs use a <b>displays</b> file to associate their text terminal with its corresponding display device.</p>
<p>The <b>displays</b> file is an ASCII text file with one line for each text terminal/graphics terminal pair. Each line contains 4 items separated by spaces: the name of the port attached to a text terminal, the name of the port attached to the associated graphics terminal, the phosphor type of the graphics terminal's monitor, and the type of graphics terminal.</p>
<p>An applications program may use the phosphor type to select a color map tuned to the monitor's characteristics. Only the <b>std</b> phosphor type is supported at UC Berkeley.</p>
<p>The graphics terminal type specifies the device driver a program should use when communicating with its graphics terminal. Magic supports types <b>UCB512</b>, <b>AED1024</b>, and <b>SUN120</b>. Other programs may recognize different display types. See the manual entry for your specific application for more information.</p>
<p>A sample displays file is:</p>
<p> <br/> <br/> /dev/ttyi1 /dev/ttyi0 std UCB512 <br/> /dev/ttyj0 /dev/ttyj1 std UCB512 <br/> /dev/ttyjf /dev/ttyhf std UCB512 <br/> /dev/ttyhb /dev/ttyhc std UCB512 <br/> /dev/ttyhc /dev/ttyhb std UCB512 <br/>
</p>
<p>In this example, <b>/dev/ttyi1</b> connects to a text terminal. An associated <b>UCB512</b> graphics terminal with standard phosphor is connected to <b>/dev/ttyi0</b>.</p>
 <h2>FILES</h2>
<p>Magic uses the displays file ~cad/lib/displays. Gremlin looks in /usr/local/displays.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-magic/">magic</a>(1)</p>
