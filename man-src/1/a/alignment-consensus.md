---
title: "alignment-consensus(1)"
name: "alignment-consensus"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alignment-consensus/"
description: "alignment-consensus – Construct a consensus alignment to summarize an alignment sample."
---

<p><b>alignment-consensus</b> - Construct a consensus alignment to summarize an alignment sample.</p> <h2>SYNOPSIS</h2>
<pre><code>alignment-consensus alignments-file [alignments-file ...] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Construct a consensus alignment to summarize an alignment sample.</p> <h2>ALLOWED OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>produce help message</dd> 
<dt><b>–alphabet</b> <i>arg</i></dt> 
<dd>Specify the alphabet: DNA, RNA, Amino-Acids, Amino-Acids+stop, Triplets, Codons, or Codons+stop.</dd> 
<dt><b>-s</b> <i>arg</i> (=0), <b>–skip</b> <i>arg</i> (=0)</dt> 
<dd>number of alignment samples to skip</dd> 
<dt><b>-m</b> <i>arg</i> (=1000), <b>–max</b> <i>arg</i> (=1000)</dt> 
<dd>maximum number of alignments to analyze</dd> 
<dt><b>–strict</b> <i>arg</i></dt> 
<dd>ignore events below this probability</dd> 
<dt><b>–cutoff</b> <i>arg</i></dt> 
<dd>ignore events below this probability</dd> 
<dt><b>–uncertainty</b> <i>arg</i></dt> 
<dd>file-name for AU uncertainty vs level</dd> 
<dt><b>–chop-to</b> <i>arg</i></dt> 
<dd>keep only the first arg taxa</dd> 
<dt><b>-V</b>, <b>–verbose</b></dt> 
<dd>Output more log messages on stderr.</dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
