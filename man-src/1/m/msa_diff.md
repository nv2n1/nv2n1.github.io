---
title: "msa_diff(1)"
name: "msa_diff"
section: "1"
letter: "m"
url: "/docs/linux/man/1-msa_diff/"
description: "msa_diff – Compare two multiple alignments and report differences."
---

<p>msa_diff – Compare two multiple alignments and report differences.</p> <h2>DESCRIPTION</h2>
<p>Compare two multiple alignments and report differences.</p> <h2>OPTIONS</h2>
<p><b>--format1</b>, <b>-i</b> FASTA|SS|PHYLIP|MPM|MAF</p>
<dl> 
 
<dd>Format of first alignment (default is to guess format from file contents).</dd>
</dl>
<p><b>--format2</b>, <b>-j</b> FASTA|SS|PHYLIP|MPM|MAF Format of second alignment (default is to guess format from file contents).</p>
<p><b>--alphabet</b>, <b>-a</b> &lt;alphabet_string&gt; Use given string for alphabet. Can be used to accommodate</p>
<dl> 
 
<dd>nonstandard characters (e.g., 'b' for any base or '^' for insertion gaps, '.' for deletion gaps).</dd>
</dl>
<p><b>--ignore-base-id</b>, <b>-b</b> Ignore identity of bases; consider all alphabetical characters equivalent (e.g., A, C, G, T, N, X, b).</p>
<p><b>--ignore-gap-type</b>, <b>-g</b></p>
<dl> 
 
<dd>Ignore type of gap; consider '-', '^', and '.' all equivalent.</dd>
</dl>
<p><b>--help</b>, <b>-h</b> Display this help message and exit.</p>
