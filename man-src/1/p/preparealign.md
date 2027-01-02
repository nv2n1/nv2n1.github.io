---
title: "prepareAlign(1)"
name: "preparealign"
section: "1"
letter: "p"
url: "/docs/linux/man/1-preparealign/"
description: "prepareAlign – prepare an alignment for block profile creation by deleting gap-rich rows"
---

<p>prepareAlign – prepare an alignment for block profile creation by deleting gap-rich rows</p> <h2>SYNOPSIS</h2>
<pre><code>prepareAlign &lt; input.fa &gt; output.fa</code></pre><h2>DESCRIPTION</h2> <pre>An input multiple alignment of proteins is read from standard input. prepareAlign removes rows from it
with the aim of producing fully conserved blocks in the remaining alignment which is then output to standard output.</pre>  <pre>When an alignment contains many sequences and too many gaps, e.g. a full PFAM alignment, trying to run msa2prfl.pl
results in the message &quot;No blocks found in MSA&quot;. Then use &quot;prepareAlign&quot; first to eliminate sequences.</pre> <h2>AUTHORS</h2>
<p>Oliver Keller</p>
