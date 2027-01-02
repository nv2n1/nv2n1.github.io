---
title: "ktGetTaxInfo(1)"
name: "ktgettaxinfo"
section: "1"
letter: "k"
url: "/docs/linux/man/1-ktgettaxinfo/"
description: "ktGetTaxInfo – explore hierarchical metagenomic data with zoomable pie charts"
---

<p>ktGetTaxInfo – explore hierarchical metagenomic data with zoomable pie charts</p> <h2>DESCRIPTION</h2>
<p>Description:</p>
<dl> 
 
<dd>Retrieves taxonomy information for accessions or taxonomy IDs (as arguments or the first field of &lt;stdin&gt;, separated by whitespace). If the input is a number, it is assumed to be a taxonomy ID; otherwise it will be considered an accession or sequence ID containing an accession in the fourth field of pipe notation (e.g. &quot;gi|12345|xx|ABC123.1|&quot;, ignoring fasta/fastq tag markers [&gt;,@]). If taxonomy information was not found for a given input line, the output line will be only the taxonomy ID, which will be 0 if it was looked up from an accession but not found.</dd> 
 
<dd>Output fields are: taxID depth parent rank name</dd>
</dl>
<p>Usage:</p>
<dl> 
 
<dd>ktGetTaxInfo [IDs ...] [&lt; ID_list] &gt; tax_info</dd> 
 
<dd>Command line example:</dd> 
 
<dd>ktGetTaxInfo A00001.1 &quot;gi|2|emb|A00002.1|&quot; 9606</dd> 
 
<dd>Fasta tag example:</dd> 
 
<dd>grep &quot;&gt;&quot; sequence.fasta | ktGetTaxInfo</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>[-p]</dt> 
<dd>Prepend tax info to the original lines (separated by tabs).</dd> 
<dt>[-a]</dt> 
<dd>Append tax info to the original lines (separated by tabs).</dd> 
<dt>[-f] &lt;integer&gt;</dt> 
<dd>Field of accessions. [Default: '1']</dd> 
<dt>[-tax &lt;string&gt;</dt> 
<dd>Path to directory containing a taxonomy database to use.</dd>
</dl>
