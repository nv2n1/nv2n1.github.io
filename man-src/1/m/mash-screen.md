---
title: "mash-screen(1)"
name: "mash-screen"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mash-screen/"
description: "mash-screen – determine whether query sequences are within a larger pool of sequences"
---

<p>mash-screen – determine whether query sequences are within a larger pool of sequences</p> <h2>SYNOPSIS</h2>
<pre><code>mash screen [options] &lt;queries&gt;.msh &lt;pool&gt; [&lt;pool&gt;] ...</code></pre><h2>DESCRIPTION</h2>
<p>Determine how well query sequences are contained within a pool of sequences. The queries must be formatted as a single Mash sketch file (.msh), created with the mash sketch command. The &lt;pool&gt; files can be contigs or reads, in fasta or fastq, gzipped or not, and &quot;-&quot; can be given for &lt;pool&gt; to read from standard input. The &lt;pool&gt; sequences are assumed to be nucleotides, and will be 6-frame translated if the &lt;queries&gt; are amino acids. The output fields are [identity, shared-hashes, median-multiplicity, p-value, query-ID, query-comment], where median-multiplicity is computed for shared hashes, based on the number of observations of those hashes within the pool.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Help</p>
<p><b>-p</b> &lt;int&gt;</p>
<p>Parallelism. This many threads will be spawned for processing.</p>
<p><b>-w</b></p>
<p>Winner-takes-all strategy for identity estimates. After counting hashes for each query, hashes that appear in multiple queries will be removed from all except the one with the best identity (ties broken by larger query), and other identities will be reduced. This removes output redundancy, providing a rough compositional outline.</p> <h3>Output</h3>
<p><b>-i</b> &lt;num&gt;</p>
<p>Minimum identity to report. Inclusive unless set to zero, in which case only identities greater than zero (i.e. with at least one shared hash) will be reported. Set to -1 to output everything.</p>
<p><b>-v</b> &lt;num&gt;</p>
<p>Maximum p-value to report.</p> <h2>SEE ALSO</h2>
<p>mash(1)</p>
