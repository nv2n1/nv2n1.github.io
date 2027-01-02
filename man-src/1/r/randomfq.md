---
title: "randomFQ(1)"
name: "randomfq"
section: "1"
letter: "r"
url: "/docs/linux/man/1-randomfq/"
description: "randomFQ – ea-utils: return random entries from the input fastq"
---

<p>randomFQ – ea-utils: return random entries from the input fastq</p> <h2>DESCRIPTION</h2>
<p>Unknown option: h usage: ./randomFQ (<b>-c</b> &lt;count&gt; | <b>-p</b> &lt;pct&gt;) [-fasta] [-out &lt;prefix&gt;] [-seed &lt;int&gt;] &lt;input-fastq&gt; [&lt;input-2&gt; [&lt;index-3&gt;] ]</p>
<p>Returns &lt;count&gt; number of random entries from the input fastq.</p>
<p>Output is fastq, unless you specify <b>-fasta</b></p>
<p>If the <b>-out</b> parameter ends in .gz, the result is gzipped in-place.</p>
<p><b>-p</b> returns a % of total reads, <b>-c</b> returns a fixed count.</p>
<p>SINGLE END:</p>
<p>Outputs to standard output, unless <b>-out</b> &lt;file&gt; is specified.</p>
<p>PAIRED END:</p>
<p>Pass 2 (or 3) files as input, <b>-out</b> is required.</p>
<p>If the paired-end output contains a &quot;%&quot; sign, it is replaced with the 1 &amp; 2 for paired-end.</p>
<p>IE: <b>-o</b> output_%.fastq.gz</p>
<p>Otherwise it's jsut output_1 and output_2</p>
<p>*** If one file is an indexed read, it has to be the 3rd file (for now).</p>
