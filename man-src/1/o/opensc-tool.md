---

title: "opensc-tool(1)"
name: "opensc-tool"
section: "1"
letter: "o"
url: "/docs/linux/man/1-opensc-tool/"
description: "opensc-tool – generic smart card utility"
---

<p>opensc-tool – generic smart card utility</p> <h2>SYNOPSIS</h2>
<pre><code>opensc-tool [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>opensc-tool</b> utility can be used from the command line to perform miscellaneous smart card operations such as getting the card ATR or sending arbitrary APDU commands to a card.</p> <h2>OPTIONS</h2>
<p><b>--version</b></p>
<p>Print the OpenSC package release version.</p>
<p><b>--atr</b>, <b>-a</b></p>
<p>Print the Answer To Reset (ATR) of the card. Output is in hex byte format</p>
<p><b>--card-driver</b> <i>driver</i>, <b>-c</b> <i>driver</i></p>
<p>Use the given card driver. The default is to auto-detect the correct card driver. The literal value ? lists all available card drivers.</p>
<p><b>--list-algorithms</b>,</p>
<p>Lists algorithms supported by card</p>
<p><b>--info</b>, <b>-i</b></p>
<p>Print information about OpenSC, such as version and enabled components.</p>
<p><b>--list-drivers</b>, <b>-D</b></p>
<p>List all installed card drivers.</p>
<p><b>--list-files</b>, <b>-f</b></p>
<p>Recursively list all files stored on card.</p>
<p><b>--list-readers</b>, <b>-l</b></p>
<p>List all configured readers.</p>
<p><b>--name</b>, <b>-n</b></p>
<p>Print the name of the inserted card (driver).</p>
<p><b>--get-conf-entry</b> <i>conf</i>, <b>-G</b> <i>conf</i></p>
<p>Get configuration key, format: section:name:key</p>
<p><b>--set-conf-entry</b> <i>conf</i>, <b>-S</b> <i>conf</i></p>
<p>Set configuration key, format: section:name:key:value</p>
<p><b>--reader</b> <i>arg</i>, <b>-r</b> <i>arg</i></p>
<p>Number of the reader to use. By default, the first reader with a present card is used. If <i>arg</i> is an ATR, the reader with a matching card will be chosen.</p>
<p><b>--reset</b> [<i>type</i>],</p>
<p>Resets the card in reader. The default reset type is cold, but warm reset is also possible.</p>
<p><b>--send-apdu</b> <i>apdu</i>, <b>-s</b> <i>apdu</i></p>
<p>Sends an arbitrary APDU to the card in the format AA:BB:CC:DD:EE:FF.... Use this option multiple times to send more than one APDU.</p><p>The built-in card drivers may send additional APDUs for detection and initialization. To avoid this behavior, you may additionally specify <b>--card-driver</b> default.</p> <p><b>--serial</b></p>
<p>Print the card serial number (normally the ICCSN). Output is in hex byte format</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>Causes <b>opensc-tool</b> to be more verbose. Specify this flag several times to enable debug output in the opensc library.</p>
<p><b>--wait</b>, <b>-w</b></p>
<p>Wait for a card to be inserted.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-opensc-explorer/">opensc-explorer</a></b>(1)</p> <h2>AUTHORS</h2>
<p><b>opensc-tool</b> was written by Juha Yrjölä &lt;juha.yrjola@iki.fi&gt;.</p>
