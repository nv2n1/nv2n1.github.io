---

title: "mdoc-export-msxdoc(1)"
name: "mdoc-export-msxdoc"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdoc-export-msxdoc/"
description: "mdoc export-msxdoc – Convert mdoc(5) XML to Microsoft XML Documentation"
---

<p>mdoc export-msxdoc – Convert <b><a href="/docs/linux/man/5-mdoc/">mdoc</a></b>(5) XML to Microsoft XML Documentation</p> <h2>SYNOPSIS</h2>
<pre><code>mdoc export-msxdoc [OPTION]* DIRECTORIES</code></pre><h2>DESCRIPTION</h2>
<p><b>mdoc export-msxdoc</b> creates <i>Microsoft XML Documentation</i> (as produced by <i>csc /doc</i>) from the <b><a href="/docs/linux/man/5-mdoc/">mdoc</a></b>(5)-formatted documentation XML files within <i>DIRECTORIES</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b>, <b>--out</b>=<i>FILE</i></dt> 
<dd>The XML file to generate. <p>If not specified, a set of files matching the <i>//AssemblyInfo/AssemblyName</i> values within the documentation will be used.</p> <p>Use <b>-</b> to write to standard output.</p> </dd> 
<dt><b>-h</b>, <b>-?</b>, <b>--help</b></dt> 
<dd>Display a help message and exit.</dd>
</dl> <h2>MAILING LISTS</h2>
<dl> 
<dt>Visit http://lists.ximian.com/mailman/listinfo/mono-docs-list for details.</dt> 

</dl> <h2>WEB SITE</h2>
<p>Visit http://www.mono-project.com/docs/tools+libraries/tools/mdoc/ for details</p>
