---

title: "includeres(1)"
name: "includeres"
section: "1"
letter: "i"
url: "/docs/linux/man/1-includeres/"
description: "includeres – filter to include resources in a PostScript document"
---

<p>includeres</p> <h2>SYNOPSIS</h2>
<pre><code>includeres [OPTION...] [INFILE [OUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p><b>includeres</b> includes resources (fonts, procsets, patterns, files, etc.) in place of <b>%%IncludeResource</b> comments in a PostScript document. The resources are searched for under the resource name, and with an appropriate extension. The pipeline</p>

<p>extractres file.ps | includeres &gt;out.ps</p>
<p>will move all resources appearing in a document to the document prologue, removing redundant copies. The output file can then be put through page re-arrangement filters such as <b>psnup</b> or <b>pstops</b> safely. Include resources in a PostScript document.</p>

<dl> 
<dt><b>INFILE</b></dt> 
<dd>`-' or no INFILE argument means standard input  </dd> 
<dt><b>OUTFILE</b></dt> 
<dd>`-' or no OUTFILE argument means standard output  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show program's version number and exit  </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>don't show progress  </dd>
</dl>  <h2>BUGS</h2>
<p><b>includeres</b> does not alter the <b>%%DocumentNeededResources</b> comments. <br/>
</p>
