---
title: "gmer_caller(1)"
name: "gmer_caller"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmer_caller/"
description: "gmer_caller – call the genotypes from a file with counted k-mers"
---

<p>gmer_caller – call the genotypes from a file with counted k-mers</p> <h2>SYNOPSIS</h2>
<pre><code>gmer_caller [OPTIONS] &lt;COUNTS_FILE&gt;</code></pre><h2>OPTIONS</h2>
<p><b>--training_size</b> NUM - Use NUM markers for training (default 100000)</p>
<p><b>--runs</b> NUMBER - Perform NUMBER runs of model training (use 0 for no training)</p>
<p><b>--num_threads</b> NUM - Use NUM threads (min 1, max 32, default 16)</p>
<p><b>--header</b> - Print table header</p>
<p><b>--non_canonical</b> - Output non-canonical genotypes</p>
<p><b>--prob_cutoff</b> - probability cutoff for calling genotype (default 0)</p>
<p><b>--alternatives</b> - Print probabilities of all alternative genotypes</p>
<p><b>--info</b> - Print information about individual</p>
<p><b>--no_genotypes</b> - Print only summary information, not actual genotypes</p>
<p><b>--model</b> TYPE - Model type (full, diploid, haploid)</p>
<p><b>--params</b> PARAMS - Model parameters (error, p0, p1, p2, coverage, size, size2)</p>
<p><b>--coverage</b> NUM - Average coverage of reads</p>
<p><b>-D</b> - increase debug level</p> <h2>EXAMPLES</h2><p> You could find some usage examples in /usr/share/doc/genometester/README.FastGT.md</p> <h2>SEE ALSO</h2><p> <b>glistquery</b>(1), <b>glistmaker</b>(1), <b>glistcompare</b>(1), <b>gmer_counter</b>(1)</p>
