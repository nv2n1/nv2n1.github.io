---
title: "alignment-indices(1)"
name: "alignment-indices"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alignment-indices/"
description: "alignment-indices – Show the alignment in terms of the index of each character in its sequence."
---

<p><b>alignment-indices</b> - Show the alignment in terms of the index of each character in its sequence.</p> <h2>SYNOPSIS</h2>
<pre><code>alignment-indices alignment-file [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Show the alignment in terms of the index of each character in its sequence.</p> <h2>ALLOWED OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>produce help message</dd> 
<dt><b>–align</b> <i>arg</i></dt> 
<dd>file with sequences and initial alignment</dd> 
<dt><b>–alphabet</b> <i>arg</i></dt> 
<dd>set to `Codons' to prefer codon alphabets</dd> 
<dt><b>-c</b> <i>arg</i>, <b>–columns</b> <i>arg</i></dt> 
<dd>Ranges of columns to keep, like: 1-10,30-</dd> 
<dt><b>–invariant</b> <i>arg</i></dt> 
<dd>print only sites where this site and <i>arg</i> neighbors are invariant.</dd> 
<dt><b>–differences</b> <i>arg</i></dt> 
<dd>how many sequences may differ from the majority?</dd> 
<dt><b>–avoid-gaps</b> <i>arg</i> (=3)</dt> 
<dd>How far from a gap must a column be to be invariant?</dd> 
<dt><b>–min-constraints</b> <i>arg</i></dt> 
<dd>Minimum # of constraints per column for a constraint to be emitted</dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
