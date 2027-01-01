---
title: "icehelp(1)"
name: "icehelp"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icehelp/"
description: "icehelp [OPTIONS] FILENAME"
---

<h3>NAME</h3>
<pre> icehelp - a very simple HTML browser
</pre> <h3>SYNOPSIS</h3>
<p><b>icehelp</b> [<i>OPTIONS</i>] <i>FILENAME</i></p> <h3>DESCRIPTION</h3>
<p><b>icehelp</b> is a very simple HTML browser, which is used by <b><a href="/docs/linux/man/1-icewm/">icewm</a></b>(1) to display the IceWM Manual and the manpages.</p>
<p>The document can be navigated by cursor keys, navigation keys and a scrollbar. To find text, hit &quot;Ctrl+F&quot; for a search window. Hit the &quot;F3&quot; function key to repeat a search.</p>
<p>The top right corner shows a button, which opens a menu. This menu can also be opened by a right mouse button click.</p> <h3>ARGUMENTS</h3>
<dl> 
<dt><i>FILENAME</i></dt> 
<dd>Specifies the file to browse. It can also be the URL of a website.</dd>
</dl> <h3>OPTIONS</h3> <h3>SPECIFIC OPTIONS</h3>
<dl> 
<dt><b>-B</b></dt> 
<dd>Display the IceWM icewmbg manpage.</dd> 
<dt><b>-b</b>, <b>--bugs</b></dt> 
<dd>Display the IceWM bug reports (primitively).</dd> 
<dt><b>-f</b>, <b>--faq</b></dt> 
<dd>Display the IceWM FAQ and Howto.</dd> 
<dt><b>-g</b></dt> 
<dd>Display the IceWM Github website.</dd> 
<dt><b>-i</b>, <b>--icewm</b></dt> 
<dd>Display the IceWM icewm manpage.</dd> 
<dt><b>-m</b>, <b>--manual</b></dt> 
<dd>Display the IceWM Manual (default).</dd> 
<dt><b>-s</b></dt> 
<dd>Display the IceWM icesound manpage.</dd> 
<dt><b>-t</b>, <b>--theme</b></dt> 
<dd>Display the IceWM themes Howto.</dd> 
<dt><b>-w</b>, <b>--website</b></dt> 
<dd>Display the IceWM website.</dd>
</dl> <h3>GENERAL OPTIONS</h3>
<dl> 
<dt><b>-d</b>, <b>--display</b>=<i>DISPLAY</i></dt> 
<dd>Use <i>DISPLAY</i> to connect to the X server. If this option is missing then <i>DISPLAY</i> is read from the environment variable &quot;DISPLAY&quot;.</dd> 
<dt><b>--sync</b></dt> 
<dd>Use a slower synchronous mode communication with <i>X11</i> server.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a brief usage statement to <i>stdout</i> and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version to <i>stdout</i> and exit.</dd> 
<dt><b>-C</b>, <b>--copying</b></dt> 
<dd>Print copying permissions to <i>stdout</i> for the program and exit.</dd>
</dl> <h3>BUGS</h3>
<p>Please report bugs at &lt;https://github.com/ice-wm/icewm/issues&gt;.</p> <h3>AUTHOR</h3>
<p>Brian Bidulock &lt;mailto:bidulock@openss7.org&gt;.</p>
<p>See <b>--copying</b> for full copyright notice and copying permissions.</p> <h3>LICENSE</h3>
<p><b>IceWM</b> is licensed under the GNU Library General Public License. See the <i>COPYING</i> file in the distribution or use the <b>--copying</b> flag to display copying permissions.</p>
