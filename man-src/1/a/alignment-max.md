---
title: "alignment-max(1)"
name: "alignment-max"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alignment-max/"
description: "alignment-max – Construct a posterior decoding alignment to summarize an alignment sample."
---

<p><b>alignment-max</b> - Construct a posterior decoding alignment to summarize an alignment sample.</p> <h2>SYNOPSIS</h2>
<pre><code>alignment-max [OPTIONS] &lt; alignments-file</code></pre><h2>DESCRIPTION</h2>
<p>Construct a posterior decoding alignment to summarize an alignment sample.</p> <h2>ALLOWED OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>Produce help message</dd> 
<dt><b>–alphabet</b> <i>arg</i></dt> 
<dd>Specify the alphabet: DNA, RNA, Amino-Acids, Amino-Acids+stop, Triplets, Codons, or Codons+stop.</dd> 
<dt><b>-s</b> <i>arg</i> (=0), <b>–skip</b> <i>arg</i> (=0)</dt> 
<dd>Number of alignment samples to skip</dd> 
<dt><b>-m</b> <i>arg</i> (=1000), <b>–max-alignments</b> <i>arg</i> (=1000)</dt> 
<dd>Maximum number of alignments to analyze</dd> 
<dt><b>–analysis</b> <i>arg</i> (=multiply)</dt> 
<dd>sum, wsum, wsum2, multiply</dd> 
<dt><b>–column-pr</b> <i>arg</i> (=homology)</dt> 
<dd>homology, alignment</dd> 
<dt><b>-S</b> <i>arg</i> (=1), <b>–sort</b> <i>arg</i> (=1)</dt> 
<dd>Sort partially ordered columns to group similar gaps</dd> 
<dt><b>-o</b> <i>arg</i> (=-), <b>–out</b> <i>arg</i> (=-)</dt> 
<dd>Output file (defaults to stdout)</dd> 
<dt><b>-p</b> <i>arg</i>, <b>–out-probabilities</b> <i>arg</i></dt> 
<dd>Output file for column probabilities, if specified</dd> 
<dt><b>–debug-graph</b> <i>arg</i></dt> 
<dd>Filename for debug graph</dd> 
<dt><b>-V</b>, <b>–verbose</b></dt> 
<dd>Output more log messages on stderr.</dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
