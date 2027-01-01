---
title: "dnie-tool(1)"
name: "dnie-tool"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnie-tool/"
description: "dnie-tool – displays information about DNIe based security tokens"
---

<p>dnie-tool – displays information about DNIe based security tokens</p> <h2>SYNOPSIS</h2>
<pre><code>dnie-tool [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>dnie-tool</b> utility is used to display additional information about DNIe, the Spanish National eID card.</p> <h2>OPTIONS</h2>
<p><b>--idesp</b>, <b>-i</b></p>
<p>Show the DNIe IDESP value.</p>
<p><b>--data</b>, <b>-d</b></p>
<p>Show DNIe personal information. Reads and print DNIe number and User Name and SurName</p>
<p><b>--all</b>, <b>-a</b></p>
<p>Displays every available information. This command is equivalent to -d -i -V -s</p>
<p><b>--serial</b>, <b>-s</b></p>
<p>Displays DNIe Serial Number</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Show DNIe sw version. Displays software version for in-card DNIe OS</p>
<p><b>--pin</b> <i>pin</i>, <b>-p</b> <i>pin</i></p>
<p>These options can be used to specify the PIN value on the command line. If the value is set to env:<i>VARIABLE</i>, the value of the specified environment variable is used. By default, the code is prompted on the command line if needed.</p><p>Note that on most operation systems, any user can display the command line of any process on the system using utilities such as <b><a href="/docs/linux/man/1-ps/">ps</a>(1)</b>. Therefore, you should prefer passing the codes via an environment variable on an unsecured system.</p> <p><b>--reader</b> <i>arg</i>, <b>-r</b> <i>arg</i></p>
<p>Number of the reader to use. By default, the first reader with a present card is used. If <i>arg</i> is an ATR, the reader with a matching card will be chosen.</p>
<p><b>--wait</b>, <b>-w</b></p>
<p>Causes <b>dnie-tool</b> to wait for the token to be inserted into reader.</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>Causes <b>dnie-tool</b> to be more verbose. Specify this flag several times to enable debug output in the opensc library.</p> <h2>AUTHORS</h2>
<p><b>dnie-tool</b> was written by Juan Antonio Martinez &lt;jonsito@terra.es&gt;.</p>
