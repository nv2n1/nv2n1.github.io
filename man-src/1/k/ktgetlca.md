---
title: "ktGetLCA(1)"
name: "ktgetlca"
section: "1"
letter: "k"
url: "/docs/linux/man/1-ktgetlca/"
description: "ktGetLCA – explore hierarchical metagenomic data with zoomable pie charts"
---

<p>ktGetLCA – explore hierarchical metagenomic data with zoomable pie charts</p> <h2>DESCRIPTION</h2>
<p>Description:</p>
<dl> 
 
<dd>Computes the lowest common ancestor for accessions or taxonomy IDs (as arguments or from &lt;stdin&gt;). If an input is a number, it is assumed to be a taxonomy ID; otherwise it will be considered an accession or sequence ID containing an accession in the fourth field of pipe notation (e.g. &quot;gi|12345|xx|ABC123.1|&quot;, ignoring fasta/fastq tag markers [&gt;,@]). If using &lt;stdin&gt;, the LCA can be computed for the first fields of all input lines (default), or per input line, separated by whitespace (see <b>-s</b>).</dd>
</dl>
<p>Usage:</p>
<dl> 
 
<dd>ktGetLCA [options] [acc/tax_ID ...] [&lt; acc/taxID_list] &gt; LCA</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b></dt> 
<dd>Streaming mode. Each line is expected to be a whitespace-separated list of inputs for a single lowest common ancestor computation. Taxonomy will be preloaded, allowing for faster computation after a small upfront time.</dd>
</dl>
