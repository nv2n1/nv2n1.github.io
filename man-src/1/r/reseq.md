---

title: "reseq(1)"
name: "reseq"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reseq/"
description: "reseq – Reverse the translations made by teseq."
---

<p>reseq – Reverse the translations made by teseq.</p> <h2>SYNOPSIS</h2>
<pre><code>reseq [-t FILE] INPUT OUTPUT
reseq --replay [--halts] INPUT [OUTPUT]
reseq -h | --help
reseq -V | --version</code></pre><h2>DESCRIPTION</h2>
<p>Reverse the translations made by teseq.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage information (this message).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version and warrantee</dd> 
<dt><b>--replay</b></dt> 
<dd>Obey delay lines for video-style playback.</dd> 
<dt><b>--halts</b></dt> 
<dd>In addition to obeying delay lines, also obey &quot;halt&quot; lines (starting with &quot;@@@&quot;), pausing further processing until the user hits a key.</dd> 
<dt><b>-d</b> DIVISOR</dt> 
<dd>Play back at DIVISOR times the normal speed.</dd> 
<dt><b>-t</b>, <b>--timings</b>=<i>FILE</i></dt> 
<dd>Output timing data to FILE, in the format used by script <b>-t</b> and scriptreplay.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to bug-teseq@gnu.org</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008,2013 Micah Cowan &lt;micah@cowan.name&gt;. Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. There is NO WARANTEE, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>reseq</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>reseq</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info reseq</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
