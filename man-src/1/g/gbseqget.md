---
title: "gbseqget(1)"
name: "gbseqget"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbseqget/"
description: "gbseqget – format sequences from GenBank as an XML GBSet"
---

<p>gbseqget – format sequences from GenBank as an XML GBSet</p> <h2>SYNOPSIS</h2>
<pre><code>gbseqget [-] [-d filename] [-i filename] [-m n/p/b] [-n] [-o filename] [-v]</code></pre><h2>DESCRIPTION</h2>
<p><b>gbseqget</b> retrieves biological sequence data from GenBank (according to an input list of GI accession numbers) and prints it out as an XML GBSet document.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-d</b> <i>filename</i></dt> 
<dd>Input file name for date list (desired accessions, one per line, followed by a blank line and a list of allowed dates, also one per line)</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Input file name for GI list (default = stdin)</dd> 
<dt><b>-m</b> <i>n/p/b</i></dt> 
<dd>Molecule type:</dd>
</dl> <dl> 
<dt>n</dt> 
<dd>Nucleotide (default)</dd> 
<dt>p</dt> 
<dd>Protein</dd> 
<dt>b</dt> 
<dd>Both</dd>
</dl> <dl> 
<dt><b>-n</b></dt> 
<dd>Return only new records (for which the given GI refers to an old version)</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Output file name for the XML GBSet (default = stdout)</dd> 
<dt><b>-v</b></dt> 
<dd>Fetch SNP Variations</dd>
</dl> <h2>NOTES</h2>
<p>The GBSet format is deprecated in favor of INSDSet, which you can produce by running <b>insdseqget</b> in place of <b>gbseqget</b>.</p> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>asn2gb</b>(1), <b>insdseqget</b>(1).</p>
