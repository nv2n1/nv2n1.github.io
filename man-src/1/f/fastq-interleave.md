---
title: "fastq-interleave(1)"
name: "fastq-interleave"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastq-interleave/"
description: "fastq-interleave – Read 2 fastq files, and write them interleaved"
---

<p>fastq-interleave – Read 2 fastq files, and write them interleaved</p> <h2>SYNOPSIS</h2>
<pre><code>fastq-interleave x.fastq y.fastq
fastq-interleave x.fastq.gz y.fastq.gz</code></pre><h2>DESCRIPTION</h2>
<p>Read 2 fastq files, and write them interleaved. Keep just the first word of header lines, and append &quot;/1&quot; and &quot;/2&quot; if they are otherwise identical. Assumes 1 fastq per 4 lines, i.e. no line wrapping.</p>
