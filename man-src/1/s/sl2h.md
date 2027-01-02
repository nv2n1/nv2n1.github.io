---
title: "sl2h(1)"
name: "sl2h"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sl2h/"
description: "sl2h – simple latex to HTML converter"
---

<p>sl2h – simple latex to HTML converter</p> <h2>SYNOPSIS</h2>
<pre><code>sl2h [-show-unknowns] [-html-quotes] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><i>sl2h</i> is a simple converter from <i><a href="/docs/linux/man/1-latex/">latex</a></i>(1) format to HTML (which can be used with, e.g., <i>netscape</i>(1) or <i>Mosaic</i>(1)). If the <b>-show-unknowns</b> options is given, unrecognized <i>LaTeX</i> control sequences appear in bold in the output. If the <b>-html-quotes</b> option is given, <b>sl2h</b> converts LaTeX double-quote ligatures into HTML 4 double-quote entities. <i>sl2h</i> uses the LaTeX-generated .toc and .bbl files to help create table of contents and bibliography.</p> <h2>BUGS</h2>
<p>It is possible to tell <b>sl2h</b> about new control sequences by putting special TeX comments in one's documentation chunks, but there's no documentation. Use the source, Luke.</p> <h2>SEE ALSO</h2>
<p><i>nowebfilters</i>(7), <i>htmltoc</i>(1)</p> <h2>VERSION</h2>
<p>This man page is from <i>noweb</i> version 2.12.</p> <h2>AUTHOR</h2>
<p>Norman Ramsey, Tufts University. Internet address <b>Norman.Ramsey@tufts.edu</b>. <br/> Noweb home page at <b>http://www.cs.tufts.edu/~nr/noweb</b>.</p>
