---
title: "tthrfcat(1)"
name: "tthrfcat"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tthrfcat/"
description: "tthsplit – TtH gold HTML file splitting utilities"
---

<p>tthsplit – TtH gold HTML file splitting utilities</p> <h2>SYNOPSIS</h2>
<pre><code>tthprep filename.tex
tthsplit &lt;filename{.html,.xml}
ttmsplit &lt;filename{.html,.xml}
tthrfcat</code></pre><h2>DESCRIPTION</h2>
<p>The script <b>tthprep</b> runs LaTeX to generate the auxiliary files that <b>tth</b> or <b>ttm</b> need to properly link respectively an HTML or XML web document.</p>
<p>The programs <b>tth</b> or <b>ttm</b> for converting TeX or LaTeX documents to HTML or XML respectively have a <b>-s</b> option which cause them to generate a single output file split into sections or chapters with fixed names. The program <b>tthsplit</b> splits the single file into files with fixed names depending on the LaTeX source. Each document should have its own directory to avoid overwriting each others files.</p>
<p>Program <b>ttmsplit</b> is just a symlink to <b>tthsplit</b>.</p>
<p>For complex documents with multiple bibliographies the <b>tth</b> and <b>ttm</b> programs generate references to a single file refs.html or refs.xml respectively. The <b>tthrfcat</b> program concatenates multiple bibliography files into such a single file and then deletes the multiple files.</p>
 <h2>EXAMPLE</h2>
<p>	$ tthprep sample2e.tex <br/> $ tth -s sample2e.tex <br/> $ tthsplit &lt;sample2e.html <br/> index.html <br/> sec1.html <br/> sec2.html <br/> footnote.html <br/> $</p>
<p>produces the four cross linked HTML files listed from a copy of the example file sample2e.tex distributed with LaTeX 2e and present on Debian systems with LaTeX installed.</p>
 <h2>SEE ALSO</h2>
<p><b>tth</b>(1), <b>ttm</b>(1). <br/> The programs are documented fully in <br/> <i> /usr/share/doc/tth-common/html/gold_man.html</i>.</p>
 <h2>AUTHOR</h2>
<p>TtHgold was written by Ian Hutchinson &lt;tth@hutchinson.belmont.ma.us&gt;.</p>
<p>This manual page was written by Ian Maclaine-cross &lt;iml@debian.org&gt;, for the Debian project (and may be used by others).</p>
