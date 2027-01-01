---
title: "susetags2solv(1)"
name: "susetags2solv"
section: "1"
letter: "s"
url: "/docs/linux/man/1-susetags2solv/"
description: "susetags2solv – convert the susetags repository format into a solv file"
---

<p>susetags2solv – convert the susetags repository format into a solv file</p> <h2>SYNOPSIS</h2>
<pre><code>susetags2solv [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The susetags format is most as repository format on most products created by SUSE. The susetags2solv reads data from standard input, converts the format into a solv file, and writes it to standard output.</p>
<p><b>-c</b> <i>CONTENTFILE</i></p>
<p>Also parse the specified content file containing meta information about the repository.</p>
<p><b>-q</b> <i>WHAT</i></p>
<p>Data query mode: instead of writing a solv file, select the <i>WHAT</i> element in the input data and write it to standard output. An example for <i>WHAT</i> is <b>defaultvendor</b> to get a default vendor for the repository.</p>
<p><b>-M</b> <i>MERGEFILE.solv</i></p>
<p>Merge the content of the specified solv file into the output.</p>
<p><b>-X</b></p>
<p>Autoexpand SUSE pattern and product provides into packages.</p> <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
