---
title: "compileSpliceCands(1)"
name: "compilesplicecands"
section: "1"
letter: "c"
url: "/docs/linux/man/1-compilesplicecands/"
description: "compileSpliceCands – Find introns parsing a set of exon candidates in GFF format"
---

<p>compileSpliceCands – Find introns parsing a set of exon candidates in GFF format</p> <h2>SYNOPSIS</h2>
<pre><code>compileSpliceCands -f &lt;splice candidates filename&gt; -g &lt;genome filename&gt;</code></pre><h2>OPTIONS</h2> <h3>Parameters:</h3>
<p><b>-f</b> &lt;filename&gt;</p>
<p>potential splice sites in gff format</p>
<p><b>-g</b> &lt;filename&gt;</p>
<p>genome file in fasta format</p>
<p><b>-c</b> &lt;integer&gt;</p>
<p>defines the number of potential splice site every potential splice site itself is compared with</p>
<p><b>-t</b> &lt;float&gt;</p>
<p>has to be between 0 and 1 and defines how much the average coverage may differ</p>
<p><b>-m</b> &lt;integer&gt;</p>
<p>defines how many bases around the splice site should be checked</p>
<p><b>-d</b></p>
<p>enables debugging output</p>
<p><b>-i</b> &lt;integer&gt;</p>
<p>maximum length an Intron can be, default 500000 (human genome)</p> <h2>AUTHORS</h2>
<p>AUGUSTUS was written by M. Stanke, O. Keller, S. König, L. Gerischer and L. Romoth.</p> <h2>ADDITIONAL DOCUMENTATION</h2>
<p>An exhaustive documentation can be found in the file /usr/share/doc/augustus/README.md.gz.</p>
