---
title: "alignment-gild(1)"
name: "alignment-gild"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alignment-gild/"
description: "alignment-gild – Annotate each residue in the alignment according to the probability that it should align to the hypothetical root character in its column."
---

<p><b>alignment-gild</b> - Annotate each residue in the alignment according to the probability that it should align to the hypothetical root character in its column.</p> <h2>SYNOPSIS</h2>
<pre><code>alignment-gild alignment-file tree-file alignments-file [alignments-file] [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Annotate each residue in the alignment according to the probability that it should align to the hypothetical root character in its column.</p> <h2>ALLOWED OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>produce help message</dd> 
<dt><b>–align</b> <i>arg</i></dt> 
<dd>file with alignment to annotate</dd> 
<dt><b>–tree</b> <i>arg</i></dt> 
<dd>file with tree</dd> 
<dt><b>–find-root</b></dt> 
<dd>estimate the root position from branch lengths</dd> 
<dt><b>–alphabet</b> <i>arg</i></dt> 
<dd>set to `Codons' to prefer codon alphabets</dd> 
<dt><b>–skip</b> <i>arg</i> (=0)</dt> 
<dd>number of alignment samples to skip</dd> 
<dt><b>–max-alignments</b> <i>arg</i> (=1000)</dt> 
<dd>maximum number of alignments to analyze</dd> 
<dt><b>-V</b>, <b>–verbose</b></dt> 
<dd>Output more log messages on stderr.</dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
