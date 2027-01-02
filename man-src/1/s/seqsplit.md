---
title: "seqsplit(1)"
name: "seqsplit"
section: "1"
letter: "s"
url: "/docs/linux/man/1-seqsplit/"
description: "seqsplit – split seqs into chunks of defined size and overlap"
---

<p>seqsplit – split seqs into chunks of defined size and overlap</p> <h2>SYNOPSIS</h2>
<pre><code>seqsplit [-options] &lt;seqfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>seqsplit</b> command.</p>
<p><b>seqsplit</b> is a program that splits sequences into smaller chunks of defined size and overlap; output a FASTA file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; display usage and version.</dd> 
<dt><b>-o &lt;file&gt;</b></dt> 
<dd>Output the new FASTA file to &lt;file&gt;.</dd> 
<dt><b>--fragfile &lt;f&gt;</b></dt> 
<dd>Save one-line-per-frag coord summary file to &lt;f&gt;.</dd> 
<dt><b>--informat &lt;s&gt;</b></dt> 
<dd>Specify sequence file format &lt;s&gt;.</dd> 
<dt><b>--length &lt;n&gt;</b></dt> 
<dd>Set max length of each unique seq frag to &lt;n&gt;.</dd> 
<dt><b>--overlap &lt;n&gt;</b></dt> 
<dd>Set overlap length to &lt;n&gt; (total frag size = length+overlap).</dd> 
<dt><b>--shortnames</b></dt> 
<dd>Use short &quot;frag1&quot; names, not &quot;&lt;src&gt;/&lt;from&gt;-&lt;to&gt;&quot;.</dd>
</dl> <h2>LIMITATIONS</h2>
<p>Still working in 32 bits -- no sequence can be more than 2 GB in size.</p> <h2>SEE ALSO</h2>
<p><b>afetch</b>(1), <b>alistat</b>(1), <b>compalign</b>(1), <b>compstruct</b>(1), <b>revcomp</b>(1), <b>seqstat</b>(1), <b>sfetch</b>(1), <b>shuffle</b>(1), <b>sindex</b>(1), <b>sreformat</b>(1), <b>stranslate</b>(1), <b>weight</b>(1).</p> <h2>AUTHOR</h2>
<pre>Sean Eddy
HHMI/Department of Genetics
Washington University School of Medicine
4444 Forest Park Blvd., Box 8510
St Louis, MO 63108 USA
Phone: 1-314-362-7666
FAX  : 1-314-362-2157
Email: eddy@genetics.wustl.edu</pre>
<pre>This manual page was written by Nelson A. de Oliveira &lt;naoliv@gmail.com&gt;,
for the Debian project (but may be used by others).</pre>
