---
title: "determine-phred(1)"
name: "determine-phred"
section: "1"
letter: "d"
url: "/docs/linux/man/1-determine-phred/"
description: "determine-phred – ea-utils: read sam, fastq or pileup and return the phred-scale"
---

<p>determine-phred – ea-utils: read sam, fastq or pileup and return the phred-scale</p> <h2>SYNOPSIS</h2>
<pre><code>determine-phred FILE</code></pre><h2>DESCRIPTION</h2>
<p>Reads a sam, fastq or pileup, possibly gzipped and returns the phred-scale,</p>
<dl> 
 
<dd>either 64 or 33, based on a quick scan of the data in the file.</dd>
</dl>
