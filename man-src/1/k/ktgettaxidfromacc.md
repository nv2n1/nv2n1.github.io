---
title: "ktGetTaxIDFromAcc(1)"
name: "ktgettaxidfromacc"
section: "1"
letter: "k"
url: "/docs/linux/man/1-ktgettaxidfromacc/"
description: "ktGetTaxIDFromAcc – explore hierarchical metagenomic data with zoomable pie charts"
---

<p>ktGetTaxIDFromAcc – explore hierarchical metagenomic data with zoomable pie charts</p> <h2>DESCRIPTION</h2>
<p>Description:</p>
<dl> 
 
<dd>Translates accessions (from arguments or &lt;stdin&gt;) to NCBI taxonomy IDs. The accession can be bare or in the fourth field of pipe notation (e.g. &quot;gi|12345|xx|ABC123.1|&quot;, ignoring fasta tag markers [&quot;&gt;&quot;]). Inputs that are bare numbers will be assumed to be taxonomy IDs already and preserved. Accessions with no taxonomy IDs in the database will return 0.</dd>
</dl>
<p>Usage:</p>
<dl> 
 
<dd>ktGetTaxIDFromAcc [options] [acc1 acc2 ...] [&lt; acc_list] &gt; tax_ID_list</dd> 
 
<dd>Command line example:</dd> 
 
<dd>ktGetTaxIDFromAcc A00001.1 A00002.1</dd> 
 
<dd>Fasta tag example:</dd> 
 
<dd>grep &quot;&gt;&quot; sequence | ktGetTaxIDFromAcc &gt; sequence.tax</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>[-p]</dt> 
<dd>Prepend tax IDs to the original lines (separated by tabs).</dd> 
<dt>[-a]</dt> 
<dd>Append tax IDs to the original lines (separated by tabs).</dd> 
<dt>[-f] &lt;integer&gt;</dt> 
<dd>Field of accessions. [Default: '1']</dd> 
<dt>[-tax &lt;string&gt;</dt> 
<dd>Path to directory containing a taxonomy database to use.</dd>
</dl>
