---
title: "ali2gff(1)"
name: "ali2gff"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ali2gff/"
description: "ali2gff – Module to translate a MUMmer output files into gff formatted output."
---

<p>ali2gff – Module to translate a MUMmer output files into gff formatted output.</p> <h2>SYNOPSIS</h2>
<pre><code>ali2gff [-r] [-t &lt;.|0|1|2&gt;] [-x &lt;name&gt;] [-y &lt;name&gt;] [-H] [-f] [-h] &lt;MUMmer_output_file&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-r</b></dt> 
<dd>Interchange the order of sequences (sequence 1 on y-axis, sequence 2 on x-axis).</dd> 
<dt><b>-t &lt;.|0|1|2&gt;</b></dt> 
<dd>Put label 'frame' in gff output.</dd> 
<dt><b>-x &lt;name&gt;</b></dt> 
<dd>Specify the species name for species1 (default: &quot;Seq1&quot;).</dd> 
<dt><b>-y &lt;name&gt;</b></dt> 
<dd>Specify the species name for species2 (default: &quot;Seq2&quot;).</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore full sequence identities.</dd> 
<dt><b>-f</b></dt> 
<dd>Write output to file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>blat2gff</b>(1), <b>gff2aplot</b>(1), <b>parseblast</b>(1), <b>sim2gff</b>(1).</p> <h2>AUTHOR</h2>
<p>ali2gff was written by Steffi Gebauer-Jung.</p>
<p>This manual page was written by Nelson A. de Oliveira &lt;naoliv@gmail.com&gt;, for the Debian project (but may be used by others).</p>
