---
title: "eufindtRNA(1)"
name: "eufindtrna"
section: "1"
letter: "e"
url: "/docs/linux/man/1-eufindtrna/"
description: "eufindtRNA – detection of transfer RNA genes in genomic sequence"
---

<p>eufindtRNA – detection of transfer RNA genes in genomic sequence</p> <h2>SYNOPSIS</h2>
<pre><code>eufindtRNA [-options] &lt;sequence file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>eufindtRNA 1.1, Aug 2000</p>
<p>Find tRNAs in eukaryotic sequences</p>
<p>Available options: <b>-h</b> : help - print version and usage info <b>-o</b> &lt;outfile&gt; : save tRNAs in &lt;outfile&gt; <b>-r</b> : relaxed mode (no terminators searched for) <b>-s</b> : strict mode (discard tRNAs with missing terminators) <b>-l</b> &lt;length&gt; : set max intron+variable loop length (default=140) <b>-X</b> &lt;Score&gt; : manually set final score cutoff to &lt;Score&gt; (def=-31.8) <b>-I</b> &lt;Score&gt; : set cutoff for intermediate score (def=-31.25) <b>-D</b> : save tRNA score components (for Debugging) <b>-F</b> : don't check for uppercase or DNA alphabet <b>-i</b> &lt;integer&gt; : start nucleotide numbering at &lt;integer&gt; (def=1)</p> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>
