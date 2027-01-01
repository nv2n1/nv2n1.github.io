---

title: "teseq(1)"
name: "teseq"
section: "1"
letter: "t"
url: "/docs/linux/man/1-teseq/"
description: "teseq – Format text with terminal escapes and control sequences for human consumption."
---

<p>teseq – Format text with terminal escapes and control sequences for human consumption.</p> <h2>SYNOPSIS</h2>
<pre><code>teseq [-CLDEx] [in [out]]
teseq -h | --help
teseq -V | --version</code></pre><h2>DESCRIPTION</h2>
<p>Format text with terminal escapes and control sequences for human consumption.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information (this message).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version and warrantee.</dd> 
<dt><b>-C</b></dt> 
<dd>Don't print ^X for C0 controls.</dd> 
<dt><b>-D</b></dt> 
<dd>Don't print descriptions.</dd> 
<dt><b>-E</b></dt> 
<dd>Don't print escape sequences.</dd> 
<dt><b>-L</b></dt> 
<dd>Don't print labels.</dd>
</dl>
<p><b>--color</b>=<i>[WHEN]</i>, <b>--colour</b>=<i>[WHEN]</i></p>
<dl> 
 
<dd>Colorize the output. WHEN defaults to 'always' or can be 'never' or 'auto'. See the full documentation.</dd>
</dl>
<p><b>-I</b>, <b>--no-interactive</b></p>
<dl> 
 
<dd>Don't put the terminal into non-canonical or no-echo mode, and don't try to ensure output lines are finished when a signal is received.</dd>
</dl>
<dl> 
<dt><b>-b</b>, <b>--buffered</b></dt> 
<dd>Force teseq to buffer I/O.</dd>
</dl>
<p><b>-t</b>, <b>--timings</b>=<i>TIMINGS</i></p>
<dl> 
 
<dd>Read timing info from TIMINGS and emit delay lines.</dd>
</dl>
<dl> 
<dt><b>-x</b></dt> 
<dd>(No effect; accepted for backwards compatibility.)</dd>
</dl>
<p>The GNU Teseq home page is at http://www.gnu.org/software/teseq/.</p> <h2>REPORTING BUGS</h2>
<p>Report all bugs to bug-teseq@gnu.org</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008,2013 Micah Cowan &lt;micah@addictivecode.org&gt;. License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>teseq</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>teseq</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info teseq</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
