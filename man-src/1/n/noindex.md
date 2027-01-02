---
title: "noindex(1)"
name: "noindex"
section: "1"
letter: "n"
url: "/docs/linux/man/1-noindex/"
description: "noindex – build external index for noweb document"
---

<p>noindex – build external index for noweb document</p> <h2>SYNOPSIS</h2>
<pre><code>noindex basename[.tex]</code></pre><h2>DESCRIPTION</h2>
<p><i>noindex</i> looks through <i>LaTeX</i> <b>.aux</b> files for identifiers that should go in a <i>noweb</i> external index. It sorts all identifiers and writes the results on <i>basename<b>.nwi</b>.</i></p> <h2>NOWEB INDEXING STRATEGIES</h2>
<p>A <i>noweb</i> program consists of one or more files. In the simple case, these files are run through <i>noweave</i> together, to produce a single <i>LaTeX</i> file. <i>noweave -index</i> suffices to produce an index and cross-referencing information; neither <i>nodefs</i> nor <i>noindex</i> is required.</p>
<p>When a <i>noweb</i> program consists of several source files, it is often better to run each source file through <i>noweave</i> to produce its own <i>LaTeX</i> file, then use <i>noindex</i> to produce an external index. This technique has several advantages:</p>
<dl> 
 
<dd>The line numbers in the <i>LaTeX</i> files correspond to the line numbers in the source files, so it is easier to diagnose <i>LaTeX</i> errors.</dd> 
 
<dd>The <i>LaTeX</i> <b>\includeonly</b> feature can be used, making it possible to format parts of large programs while retaining complete cross-reference information.</dd> 
 
<dd>When used with <i><a href="/docs/linux/man/1-make/">make</a></i>(1), the technique avoids running <i>noweave</i> over source files that have not changed.</dd> 
 
<dd>Using the external index places fewer demands on <i>LaTeX</i>'s memory, making it read its <b>.aux</b> files much more quickly.</dd>
</dl>
<p>The disadvantages are that <i>nodefs</i> and <i>noindex</i> are needed for full cross-referencing and a properly sorted index.</p> <h2>EXAMPLE</h2>
<p>This example assumes a <i>noweb</i> program of three source files: <b>a.nw ,</b> <b>b.nw ,</b> and <b>c.nw</b>. The file <b>doc.tex</b> is assumed to contain <i>LaTeX</i> boilerplate, including the commands</p>
<dl> 
 
<dd>\noweboptions{externalindex} <pre>\include{a}
\include{b}
\include{c}</pre> </dd>
</dl>
<p>The first sequence of steps is to create a file listing all the identifiers defined anywhere in <b>a</b>, <b>b</b>, or <b>c</b>.</p>
<dl> 
 
<dd>nodefs a.nw &gt; a.defs <pre>nodefs b.nw &gt; b.defs
nodefs c.nw &gt; c.defs
sort -u a.defs b.defs c.defs | cpif all.defs</pre> </dd>
</dl>
<p>Using <i>sort -u</i> and <i>cpif</i>(1) avoids changing <b>all.defs</b> unless the set of identifiers changes. This technique, used in a Makefile, avoids unnecessary rebuilding.</p>
<p>The next series of steps is to create <i>LaTeX</i> files with full cross-reference information for all identifiers.</p>
<dl> 
 
<dd>noweave -n -indexfrom all.defs a.nw &gt; a.tex <pre>noweave -n -indexfrom all.defs b.nw &gt; b.tex
noweave -n -indexfrom all.defs c.nw &gt; c.tex</pre> </dd>
</dl>
<p>The final steps run <i>LaTeX</i> once to create <b>.aux</b> files, then <i>noindex</i> to create the index, then <i>LaTeX</i> again to format the complete document.</p>
<dl> 
 
<dd>latex doc <pre>noindex doc
latex doc</pre> </dd>
</dl>
<p>In a Makefile, <i>noindex</i> can be run before every invocation of <i>LaTeX.</i></p> <h2>BUGS</h2>
<p><i>noindex</i> is distributed in awk and Icon versions. The awk version is slow and does a poorer job sorting.</p>
<p>There is no comparable machinery to make it possible to use multiple files with the HTML back end.</p> <h2>SEE ALSO</h2>
<p><i>noweave</i>(1), <i>nodefs</i>(1), <i>cpif</i>(1)</p> <h2>VERSION</h2>
<p>This man page is from <i>noweb</i> version 2.12.</p> <h2>AUTHOR</h2>
<p>Norman Ramsey, Tufts University. Internet address <b>Norman.Ramsey@tufts.edu</b>. <br/> Noweb home page at <b>http://www.cs.tufts.edu/~nr/noweb</b>.</p>
