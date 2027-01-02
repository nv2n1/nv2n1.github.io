---
title: "gmer_counter(1)"
name: "gmer_counter"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmer_counter/"
description: "gmer_counter – count k-mers from raw reads in FASTQ file"
---

<p>gmer_counter – count k-mers from raw reads in FASTQ file</p> <h2>SYNOPSIS</h2>
<pre><code>gmer_counter [OPTIONS] &lt;SEQUENCES...&gt;</code></pre><h2>OPTIONS</h2>
<p><b>-db</b> DATABASE - SNP/KMER database file</p>
<p><b>-dbb</b> DBBINARY - binary database file</p>
<p><b>-w</b> FILENAME - write binary database to file</p>
<p><b>-32</b> - use 32-bit integeres for counts (default 16-bit)</p>
<p><b>--max_kmers</b> NUM - maximum number of kmers per node</p>
<p><b>--header</b> - print header row</p>
<p><b>--total</b> - print the total number of kmers per node</p>
<p><b>--unique</b> - print the number of nonzero kmers per node</p>
<p><b>--kmers</b> - print individual kmer counts (default if no other output)</p>
<p><b>--compile_index</b> - Add read index to database and write it to file</p>
<p><b>--distribution</b> NUM - print kmer distribution (up to given number)</p>
<p><b>--num_threads</b> - number of worker threads (default 24)</p>
<p><b>--low_memory</b> - optimize for low memory usage</p>
<p><b>-D</b> - increase debug level</p> <h2>EXAMPLES</h2><p> You could find some usage examples in /usr/share/doc/genometester/README.FastGT.md</p> <h2>SEE ALSO</h2><p> <b>glistquery</b>(1), <b>glistmaker</b>(1), <b>glistcompare</b>(1), <b>gmer_caller</b>(1)</p>
