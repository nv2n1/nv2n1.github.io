---
title: "reapr-break(1)"
name: "reapr-break"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reapr-break/"
description: "reapr-break – make broken assembly via REAPR"
---

<p>reapr-break – make broken assembly via REAPR</p> <h2>SYNOPSIS</h2>
<pre><code>reapr break [options] &lt;assembly.fa&gt; &lt;errors.gff.gz&gt; &lt;outfileprefix&gt;</code></pre><h2>DESCRIPTION</h2>
<p>&lt;errors.gff.gz&gt; is the errors GFF file made when running <b>score</b>.</p> <h2>OPTIONS</h2>
<p><b>-a</b></p>
<p>Aggressive breaking: break contigs at any FCD or low_frag error, as opposed to the default of replacing with Ns. Contigs are broken at the midpoint of each error. Also see option <b>-t</b>. Incompatible with <b>-b</b>.</p>
<p><b>-b</b></p>
<p>Ignore FCD and low fragment coverage errors that do not contain a gap (the default is to replace these with Ns). Incompatible with <b>-a</b>.</p>
<p><b>-e</b> &lt;float&gt;</p>
<p>Minimum FCD error [0]</p>
<p><b>-l</b> &lt;int&gt;</p>
<p>Minimum sequence length to output [100]</p>
<p><b>-m</b> &lt;int&gt;</p>
<p>Max sequence length to write to the bin. Sequences longer than this are written to the main assembly output. This is to stop long stretches of sequence being lost [999]</p>
<p><b>-t</b> &lt;int&gt;</p>
<p>When <b>-a</b> is used, use this option to specify how many bases are trimmed off the end of each new contig around a break. <b>-t</b> N means that, at an FCD error, a contig is broken at the middle coordinate of the error, then N bases are trimmed off each new contig end [0]</p> <h2>SEE ALSO</h2>
<p>reapr(1)</p>
