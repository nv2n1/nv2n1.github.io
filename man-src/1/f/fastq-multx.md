---
title: "fastq-multx(1)"
name: "fastq-multx"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastq-multx/"
description: "fastq-multx – ea-utils: replace % with the barcode id in the barcodes file"
---

<p>fastq-multx – ea-utils: replace % with the barcode id in the barcodes file</p> <h2>SYNOPSIS</h2>
<pre><code>fastq-multx [-g|-l|-B] &lt;barcodes.fil&gt; &lt;read1.fq&gt; -o r1.%.fq [mate.fq -o r2.%.fq] ...</code></pre><h2>DESCRIPTION</h2>
<p>fastq-multx: invalid option <b>--</b> 'h' Unknown option `-h'.</p>
<p>Version: 1.02.684</p>
<p>Output files must contain a '%' sign which is replaced with the barcode id in the barcodes file. Output file can be n/a to discard the corresponding data (use this for the barcode read)</p>
<p>Barcodes file (<b>-B</b>) looks like this:</p>
<p>&lt;id1&gt; &lt;sequence1&gt; &lt;id2&gt; &lt;sequence2&gt; ...</p>
<p>Default is to guess the <b>-bol</b> or <b>-eol</b> based on clear stats.</p>
<p>If <b>-g</b> is used, then it's parameter is an index lane, and frequently occuring sequences are used.</p>
<p>If <b>-l</b> is used then all barcodes in the file are tried, and the *group* with the *most* matches is chosen.</p>
<p>Grouped barcodes file (<b>-l</b> or <b>-L</b>) looks like this:</p>
<p>&lt;id1&gt; &lt;sequence1&gt; &lt;group1&gt; &lt;id1&gt; &lt;sequence1&gt; &lt;group1&gt; &lt;id2&gt; &lt;sequence2&gt; &lt;group2&gt;...</p>
<p>Mated reads, if supplied, are kept in-sync</p> <h2>OPTIONS</h2>
<p><b>-o</b> FIL1 Output files (one per input, required) <b>-g</b> SEQFIL Determine barcodes from indexed read SEQFIL <b>-l</b> BCFIL Determine barcodes from any read, using BCFIL as a master list <b>-L</b> BCFIL Determine barcodes from &lt;read1.fq&gt;, using BCFIL as a master list <b>-B</b> BCFIL Use barcodes from the specified file, don't run a determination step <b>-b</b> Force beginning of line (5') for barcode matching <b>-e</b> Force end of line (3') for batcode matching <b>-t</b> NUM Divide threshold for auto-determine by factor NUM (1), &gt; 1 = more sensitive <b>-G</b> NAME Use group(s) matching NAME only <b>-x</b> Don't trim barcodes off before writing out destination <b>-n</b> Don't execute, just print likely barcode list <b>-v</b> C Verify that mated id's match up to character C (Use ' ' for illumina) <b>-m</b> N Allow up to N mismatches, as long as they are unique (1) <b>-d</b> N Require a minimum distance of N between the best and next best (2) <b>-q</b> N Require a minimum phred quality of N to accept a barcode base (0)</p>
