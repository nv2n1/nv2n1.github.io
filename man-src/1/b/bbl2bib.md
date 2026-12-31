---

title: "bbl2bib(1)"
name: "bbl2bib"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bbl2bib/"
description: "bbl2bib.pl – convert thebibliography environment to a bib file"
---

<p>bbl2bib.pl – convert thebibliography environment to a bib file</p> <h2>SYNOPSIS</h2>
<pre><code>bbl2bib.pl [-d] [-u] [-o output] file</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>[-d]</dt> 
<dd>Send debugging output to stdout</dd> 
<dt><b>-o</b> <i>output</i></dt> 
<dd>Output file. If this option is not used, the name for the output file is formed by changing the extension to &quot;.bib&quot;</dd> 
<dt><b>-u</b></dt> 
<dd>Do not clean URL fields. <p>Normally &quot;bbl2bib&quot; recognizes URL fields of the kind &quot;http://dx.doi.org&quot; and their variants and converts them to DOI fields (see also <b><a href="/docs/linux/man/1-biburl2doi/">biburl2doi</a></b>(1) script). The switch <b>-u</b> suppresses this cleanup.</p> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The script tries to reconstruct a &quot;bib&quot; file from the corresponding &quot;thebibliography&quot; environment. One can argue that this operation is akin to reconstructing a cow from the steak. The way the script does it is searching for the entry in the MR database, and creating the corresponding BibTeX fields.</p>
<p>The script reads a TeX or Bbl file and extracts from it the &quot;thebibliography&quot; environment. For each bibitem it creates a plain text bibliography entry, and then tries to match it in the database.</p> <h2>INPUT FILE</h2>
<p>We assume some structure of the input file:</p>
<dl> 
<dt>1.</dt> 
<dd>The bibliography is contained between the lines  <pre>   \begin{thebibliography}...
    </pre> <p>and</p>  <pre>   \end{thebibliography}
    </pre> </dd> 
<dt>2.</dt> 
<dd>Each bibliography item starts from the line  <pre>   \bibitem[...]{....}
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<pre>   bbl2bib  -o - file.tex &gt; result.bib
   bbl2bib  -o result.bib file.bbl
   bbl2bib  file.tex
</pre> <h2>AUTHOR</h2>
<p>Boris Veytsman</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2014-2026 Boris Veytsman</p>
<p>This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;http://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p>
