---

title: "biburl2doi(1)"
name: "biburl2doi"
section: "1"
letter: "b"
url: "/docs/linux/man/1-biburl2doi/"
description: "biburl2doi.pl – convert URLs pointing to doi.org to DOIs"
---

<p>biburl2doi.pl – convert URLs pointing to doi.org to DOIs</p> <h2>SYNOPSIS</h2>
<pre><code>biburl2doi [-D] [-o output] bib_file</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b></dt> 
<dd>Do not delete URLs converted to DOIs</dd> 
<dt><b>-o</b> <i>output</i></dt> 
<dd>Output file. If this option is not used, the name for the output file is formed by adding &quot;_cleaned&quot; to the input file</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The script recognizes URL fields of the kind &quot;http://dx.doi.org&quot; and their variants and converts them to DOI fields.</p> <h2>AUTHOR</h2>
<p>Boris Veytsman</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2021-2026 Boris Veytsman</p>
<p>This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p>
