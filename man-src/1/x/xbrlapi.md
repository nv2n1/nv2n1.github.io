---

title: "xbrlapi(1)"
name: "xbrlapi"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xbrlapi/"
description: "xbrlapi – X11 BrlAPI helper for Linux/Unix"
---

<p>xbrlapi – X11 BrlAPI helper for Linux/Unix</p> <h2>SYNOPSIS</h2>
<pre><code>xbrlapi [option ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>xbrlapi</b> connects to a <b>BrlAPI</b> server in order to provide it with the ID of the <b>X11</b> window which currently has focus. It also simulates <b>X</b> keysyms from braille key presses (else brltty would simulate them using a qwerty keyboard). By default, it puts itself in the background, unless option <b>-n</b> is given.</p> <h2>OPTIONS</h2>
<p>Options are processed sequentially from left to right. If an option is specified more than once, or in case of a conflict, the rightmost specification takes precedence.</p>
<p>The following options are supported:</p>
<dl> 
<dt><b>-b</b> [<i>host</i>][:<i>port</i>] (<b>--brlapi=</b>)</dt> 
<dd>The <b>BrlAPI</b> server to connect to.</dd> 
<dt><b>-a</b> <i>string</i> (<b>--auth=</b>)</dt> 
<dd>The <b>BrlAPI</b> authorization/authentication string.</dd> 
<dt><b>-d</b> <i>display</i> (<b>--display=</b>)</dt> 
<dd>The <b>X</b> display to connect to. If not specified, the content of the <b>DISPLAY</b> environment variable is used.</dd> 
<dt><b>-n</b> (<b>--no-daemon</b>)</dt> 
<dd>Keep xbrlapi in the foreground.</dd> 
<dt><b>-q</b> (<b>--quiet</b>)</dt> 
<dd>Do not write any text to the braille device.</dd> 
<dt><b>-h</b> (<b>--help</b>)</dt> 
<dd>Print a command line usage summary and then exit.</dd> 
<dt><b>-H</b> (<b>--full-help</b>)</dt> 
<dd>Print a thorough command line usage summary and then exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p>For more details on the purpose of <b>xbrlapi</b>, see <b>BrlAPI</b>'s on-line manual at [<b>http://brltty.app/doc/Manual-BrlAPI/English/BrlAPI-3.html</b>].</p>
