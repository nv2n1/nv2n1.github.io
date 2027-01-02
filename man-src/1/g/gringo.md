---
title: "gringo(1)"
name: "gringo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gringo/"
description: "gringo – a grounder for non-ground logic programs"
---

<p>gringo – a grounder for non-ground logic programs</p> <h2>SYNOPSIS</h2>
<pre><code>gringo [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gringo</b> command.</p>
<p><b>gringo</b> is a grounder that, given an input program with first-order variables, computes an equivalent ground (variable-free) program in aspif format. Its output can be processed further with answer set solver clasp. Starting with gringo series 5, its output is no longer directly compatible with solvers like smodels or cmodels reading smodels format. Use the <b>lpconvert</b> converter for translating aspif format to smodels format.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below. For a complete description, see the potassco-guide at https://sourceforge.net/projects/potassco/files/guide/.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>clasp</b>(1), <b>clingo</b>(1), <b>lpconvert</b>(1), <b>reify</b>(1)</p> <h2>AUTHOR</h2>
<p>gringo was written by Roland Kaminski &lt;kaminski@cs.uni-potsdam.de&gt;</p>
<p>This manual page was written by Thomas Krennwallner &lt;tkren@kr.tuwien.ac.at&gt;, for the Debian project (and may be used by others).</p>
