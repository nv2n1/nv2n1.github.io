---
title: "ktClassifyBLAST(1)"
name: "ktclassifyblast"
section: "1"
letter: "k"
url: "/docs/linux/man/1-ktclassifyblast/"
description: "ktClassifyBLAST – explore hierarchical metagenomic data with zoomable pie charts"
---

<p>ktClassifyBLAST – explore hierarchical metagenomic data with zoomable pie charts</p> <h2>DESCRIPTION</h2>
<p>Assigns each query in tabular BLAST results to an NCBI taxonomy ID. If the results contain comment lines, queries with no hits will be included in the output (with taxonomy IDs of <b>-1</b> for consistency with MEGAN).</p>
<p>ktClassifyBLAST \</p>
<dl> 
 
<dd>[options] \ blast_output_1 \ [blast_output_2] \ ...</dd>
</dl>
<dl> 
<dt>blast_output</dt> 
<dd>File containing BLAST results in tabular format (&quot;Hit table (text)&quot; when downloading from NCBI). If running BLAST locally, subject IDs in the local database must contain accession numbers, either bare or in the fourth field of the pipe-separated (&quot;gi|12345|xx|ABC123.1|&quot;) format.</dd>
</dl>
<p>[-o &lt;string&gt;] Output file name. [Default: 'blast.taxonomy.tab']</p>
<dl> 
<dt>[-t &lt;number&gt;]</dt> 
<dd>Threshold for bit score differences when determining &quot;best&quot; hits. Hits with scores that are within this distance of the highest score will be included when computing the lowest common ancestor (or picking randomly if <b>-r</b> is specified). [Default: '3']</dd> 
<dt>[-f]</dt> 
<dd>If any best hits have unknown accessions, force classification to root instead of ignoring them.</dd> 
<dt>[-r]</dt> 
<dd>Pick from the best hits randomly instead of finding the lowest common ancestor.</dd> 
<dt>[-p]</dt> 
<dd>Use percent identity for average scores instead of log[10] e-value.</dd> 
<dt>[-b]</dt> 
<dd>Use bit score for average scores instead of log[10] e-value.</dd> 
<dt>[-s]</dt> 
<dd>Summarize counts and average scores by taxonomy ID.</dd> 
<dt>[-e &lt;number&gt;]</dt> 
<dd>E-value factor for determining &quot;best&quot; hits. A bit score difference threshold (<b>-t</b>) is recommended instead to avoid comparing e-values that BLAST reports as 0 due to floating point underflow. However, an e-value factor should be used if the input is a concatination of BLASTs against different databases.</dd>
</dl>
<p>Default: &lt;queryID&gt; &lt;taxID&gt; &lt;score&gt;</p>
<p>Summarized (<b>-s</b>): &lt;count&gt; &lt;taxID&gt; &lt;score&gt;</p>
<dl> 
<dt>queryID</dt> 
<dd>The query ID as it appears in the BLAST results.</dd> 
<dt>taxID</dt> 
<dd>The NCBI taxonomy ID the query was assigned to (or <b>-1</b> if it has no hits).</dd> 
<dt>score</dt> 
<dd>The score of the assignment(s); by default, the average E-value of &quot;best&quot; hits (see <b>-p</b>, <b>-b</b>).</dd> 
<dt>count</dt> 
<dd>The number of assignments.</dd>
</dl>
