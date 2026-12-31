---

title: "card(1)"
name: "card"
section: "1"
letter: "c"
url: "/docs/linux/man/1-card/"
description: "card – print reference card of program options"
---

<p>card – print reference card of program options</p> <h2>SYNOPSIS</h2>
<pre><code>card [OPTION]... PROGRAM...</code></pre><h2>DESCRIPTION</h2>
<p>Print a reference card of the PROGRAMs thanks to their inline help.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>display version information and exit</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>FILE</i></dt> 
<dd>save the output in FILE</dd> 
<dt><b>-l</b>, <b>--language</b>=<i>LL</i></dt> 
<dd>print the help in the language LL (default: English)</dd> 
<dt><b>--command</b>=<i>CMD</i></dt> 
<dd>perform pretty-printing on the output of CMD (e.g. <b>--command=</b>'a2ps <b>--help</b>')</dd>
</dl>
<p>Options for a2ps are given after `--', for instance</p>
<dl> 
 
<dd>$ card -lfr a2ps -- -Pdisplay -4</dd>
</dl>
<p>News, updates and documentation: https://www.gnu.org/software/a2ps/</p> <h2>AUTHOR</h2>
<p>Written by Akim Demaille.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-a2ps@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1997-99 Akim Demaille, Miguel Santana <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-a2ps/">a2ps</a></b>(1), <b><a href="/docs/linux/man/1-card/">card</a></b>(1), <b><a href="/docs/linux/man/1-fixps/">fixps</a></b>(1), <b><a href="/docs/linux/man/1-pdiff/">pdiff</a></b>(1).</p>
<p>The full documentation for <b>card</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>card</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info card</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
