---

title: "setmetamode(1)"
name: "setmetamode"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setmetamode/"
description: "setmetamode – define the keyboard meta key handling"
---

<p>setmetamode – define the keyboard meta key handling</p> <h2>SYNOPSIS</h2>
<pre><code>setmetamode [ options ] [ argument ]</code></pre><h2>DESCRIPTION</h2>
<p>Without argument, <b>setmetamode</b> prints the current Meta key mode. With argument, it sets the Meta key mode as indicated. The setting before and after the change are reported.</p>
<p>The Meta key mode is specific for each VT (and the VT corresponding to stdin is used). One might use <b>setmetamode</b> in /etc/rc to define the initial state of the Meta key mode, e.g. by</p>
<p> <br/> INITTY=/dev/tty[1-8] <br/> for tty in $INITTY; do <br/> <br/> setmetamode escprefix &lt; $tty <br/> <br/> done <br/>
</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>esc</b>, <b>prefix</b>, <b>escprefix</b></dt> 
<dd>The Meta key sends an Escape prefix.</dd> 
<dt><b>meta</b>, <b>bit</b>, <b>metabit</b></dt> 
<dd>The Meta key sets the high order bit of the character.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b>, <b>--console</b>=<i>DEV</i></dt> 
<dd>the console device to be used.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this usage message.</dd>
</dl> <h2>AUTHORS</h2>
<p>Andries Brouwer &lt;aeb@cwi.nl&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1), <b><a href="/docs/linux/man/1-kbdinfo/">kbdinfo</a></b>(1)</p>
