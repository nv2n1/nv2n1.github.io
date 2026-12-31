---

title: "cardos-tool(1)"
name: "cardos-tool"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cardos-tool/"
description: "cardos-tool – displays information about Card OS-based security tokens or format them"
---

<p>cardos-tool – displays information about Card OS-based security tokens or format them</p> <h2>SYNOPSIS</h2>
<pre><code>cardos-tool [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cardos-tool</b> utility is used to display information about smart cards and similar security tokens based on Siemens Card/OS M4.</p> <h2>OPTIONS</h2>
<p><b>--format</b>, <b>-f</b></p>
<p>Format the card or token.</p>
<p><b>--help</b>, <b>-h</b></p>
<p>Print help message on screen.</p>
<p><b>--info</b>, <b>-i</b></p>
<p>Display information about the card or token.</p>
<p><b>--reader</b> <i>arg</i>, <b>-r</b> <i>arg</i></p>
<p>Number of the reader to use. By default, the first reader with a present card is used. If <i>arg</i> is an ATR, the reader with a matching card will be chosen.</p>
<p><b>--startkey</b> <i>arg</i>, <b>-s</b> <i>arg</i></p>
<p>Specify startkey for format.</p>
<p><b>--change-startkey</b> <i>arg</i>, <b>-S</b> <i>arg</i></p>
<p>Change Startkey with given APDU command.</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>Causes <b>cardos-tool</b> to be more verbose. Specify this flag several times to enable debug output in the opensc library.</p>
<p><b>--wait</b>, <b>-w</b></p>
<p>Causes <b>cardos-tool</b> to wait for the token to be inserted into reader.</p> <h2>AUTHORS</h2>
<p><b>cardos-tool</b> was written by Andreas Jellinghaus &lt;aj@dungeon.inka.de&gt;.</p>
