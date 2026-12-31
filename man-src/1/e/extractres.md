---

title: "extractres(1)"
name: "extractres"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extractres/"
description: "extractres"
---

<p>extractres</p> <h2>SYNOPSIS</h2>
<pre><code>extractres [OPTION...] [INFILE [OUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p><b>extractres</b> extracts resources (fonts, procsets, patterns, files, etc) appearing in a PostScript document, and puts appropriate <b>%%IncludeResource</b> comments in the document prologue. The extracted resources are written to files with the same name as the resource, and an appropriate extension. The pipeline</p>

<p>extractres file.ps | includeres &gt;out.ps</p>
<p>will move all resources appearing in a document to the document prologue, removing redundant copies. The output file can then be put through page re-arrangement filters such as <b>psnup</b> or <b>pstops</b> safely. Extract resources from a PostScript document.</p>

<dl> 
<dt><b>INFILE</b></dt> 
<dd>`-' or no INFILE argument means standard input  </dd> 
<dt><b>OUTFILE</b></dt> 
<dd>`-' or no OUTFILE argument means standard output  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b>, <b>--merge</b></dt> 
<dd>merge resources of the same name into one file (needed e.g. for fonts output in multiple blocks)  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show program's version number and exit  </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>don't show progress  </dd>
</dl>  <h2>BUGS</h2>
<p><b>extractres</b> does not alter the <b>%%DocumentSuppliedResources</b> comments. <br/>
</p>
