---
title: "sgb(1)"
name: "sgb"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sgb/"
description: "sgb – The Stanford GraphBase: combinatorial data and algorithms"
---

<p>sgb – The Stanford GraphBase: combinatorial data and algorithms</p> <h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>Stanford GraphBase</b> system. This manual page was written for the Debian GNU/Linux distribution (but may be used by others), because the original program does not have a manual page.</p>
<p><b>The Stanford GraphBase,</b> created by Prof. Donald Knuth of Stanford University, is a highly portable collection of programs and data for researchers who study combinatorial algorithms and data structures.</p>
<p>The programs are intended to be interesting in themselves as examples of literate programming. Thus, the Stanford GraphBase can also be regarded as a collection of approximately 30 essays for programmers to enjoy reading, whether or not they are doing algorithmic research. The programs are written in CWEB, a combination of TeX and C that is easy to use by anyone who knows those languages and easy to read by anyone familiar with the rudiments of C.</p>
<p>More details about the Stanford GraphBase can be found in the file <i>/usr/share/doc/sgb/abstract.dvi.gz</i>. It can be viewed using xdvi. It can also be converted from DVI to some other format: a PostScript version can be created by using the command:</p>
<p><i>dvips -o abstract.ps abstract.dvi</i></p><p>If you prefer less readable ASCII version instead of Postscript, you can create it by the non-free <i>dvi2tty</i> program:</p><p><i>dvi2tty -w132 -e-40 abstract.dvi &gt;abstract.txt</i></p>
<p>Complete instructions to the Stanford Graphbase appear in the book by D. E. Knuth entitled <i>The Stanford GraphBase: A Platform for Combinatorial Computing</i> published jointly by ACM Press and Addison-Wesley (1993), ISBN 0-201-54275-7.</p>
<p>All of the source code may be found in the directory <i>/usr/sgb/doc/src</i>. The code may be read directly, or can be turned into a pretty-printable TeX form by using the <b>cweave</b> program. See the <i><a href="/docs/linux/man/1-cweb/">cweb</a></i>(1) manpage for more details. The source code forms the main documentation of the <i>libgb</i> library.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/sgb</i></dt> 
<dd>Data files for the GraphBase programs.</dd> 
<dt><i>/usr/share/doc/sgb</i></dt> 
<dd>The source code for the GraphBase programs.</dd> 
<dt><i>/usr/lib/libgb.{a,so}</i></dt> 
<dd>The GraphBase libraries.</dd> 
<dt><i>/usr/include/gb_*.h</i></dt> 
<dd>Header files for the GraphBase library programs.</dd> 
<dt><i>/usr/share/cweb</i></dt> 
<dd>Directory for files included in the GraphBase programs via the CWEB <i>@i</i> command.  </dd>
</dl> <h2>BUGS</h2>
<p>Genuine bugs may be reported to Donald Knuth via email to <i>sgb@cs.stanford.edu.</i> <b>PLEASE DO NOT USE THIS EMAIL ADDRESS FOR ANY PURPOSE OTHER THAN TO</b> <b>REPORT BUGS IN THE STANFORD GRAPHBASE. PROF. KNUTH DOES NOT ACCEPT</b> <b>UNSOLICITED EMAIL.</b></p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><i><a href="/docs/linux/man/1-cweb/">cweb</a></i>(1)</dt> 

</dl> <h2>AUTHOR</h2>
<p>The Stanford Graphbase is copyrighted by Stanford University. This manual page was written by Julian Gilbey &lt;jdg@debian.org&gt; for the Debian GNU/Linux system.</p>
