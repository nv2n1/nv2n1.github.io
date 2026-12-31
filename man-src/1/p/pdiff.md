---

title: "pdiff(1)"
name: "pdiff"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdiff/"
description: "pdiff – produce a pretty comparison between files"
---

<p>pdiff – produce a pretty comparison between files</p> <h2>SYNOPSIS</h2>
<pre><code>pdiff FILE1 FILE2 [-- A2PS-OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>Pretty print the differences between FILE1 and FILE2.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>display version information and exit</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>don't print informational messages</dd> 
<dt><b>-l</b>, <b>--lines</b></dt> 
<dd>search for line differences (`diff')</dd> 
<dt><b>-w</b>, <b>--words</b></dt> 
<dd>search for word differences (`wdiff')</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>save the output in FILE</dd>
</dl>
<p>Options for a2ps are given after `--', for instance</p>
<dl> 
 
<dd>$ pdiff COPYING COPYING.LIB -- -Pdisplay</dd>
</dl>
<p>News, updates and documentation: https://www.gnu.org/software/a2ps/</p> <h2>AUTHOR</h2>
<p>Written by Akim Demaille.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-a2ps@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1997-1999 Akim Demaille, Miguel Santana <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-a2ps/">a2ps</a></b>(1), <b><a href="/docs/linux/man/1-card/">card</a></b>(1), <b><a href="/docs/linux/man/1-fixps/">fixps</a></b>(1), <b><a href="/docs/linux/man/1-pdiff/">pdiff</a></b>(1).</p>
<p>The full documentation for <b>pdiff</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>pdiff</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info pdiff</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
