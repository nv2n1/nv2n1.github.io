---
title: "sim2gff(1)"
name: "sim2gff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sim2gff/"
description: "sim2gff – Converts SIM file into GFF formatted records"
---

<p>sim2gff – Converts SIM file into GFF formatted records</p> <h2>SYNOPSIS</h2>
<pre><code>sim2gff [-frxyHh] sim_file &gt; gff_file</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>sim2gff</b> command.</p>
<p><b>sim2gff</b> is a program written in Perl that converts SIM file into GFF formatted records (for use with gff2aplot and gff2javaplot).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-f</b></dt> 
<dd>Output is written to a file named &lt;sim_file&gt;.gff.</dd> 
<dt><b>-r</b></dt> 
<dd>Interchange the order of sequences (Seq1 on y-axis, Seq2 on x-axis).</dd> 
<dt><b>-x &lt;name&gt;</b></dt> 
<dd>Specify the species name for species1 (default: &quot;Seq1&quot;).</dd> 
<dt><b>-y &lt;name&gt;</b></dt> 
<dd>Specify the species name for species2 (default: &quot;Seq2&quot;).</dd> 
<dt><b>-H</b></dt> 
<dd>Use the fasta file headers for species labels.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The following perl-like exit status are returned:</p>
<p><b>0</b> Error</p>
<p><b>1</b> Successful completion</p> <h2>SEE ALSO</h2>
<p><b>ali2gff</b>(1), <b>blat2gff</b>(1), <b>gff2aplot</b>(1), <b>parseblast</b>(1).</p> <h2>AUTHOR</h2>
<p>sim2gff was written by Thomas Wiehe &lt;twiehe@imb-jena.de&gt;.</p>
<p>This manual page was written by Nelson A. de Oliveira &lt;naoliv@gmail.com&gt;, for the Debian project (but may be used by others).</p>
