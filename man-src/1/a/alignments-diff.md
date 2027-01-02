---
title: "alignments-diff(1)"
name: "alignments-diff"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alignments-diff/"
description: "alignments-diff – Align two alignments for comparison."
---

<p><b>alignments-diff</b> - Align two alignments for comparison.</p> <h2>SYNOPSIS</h2>
<pre><code>alignments-diff alignment-file1 alignment-file2 [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Align two alignments for comparison.</p> <h2>GENERAL OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>produce help message</dd>
</dl> <h2>INPUT OPTIONS:</h2>
<dl> 
<dt><b>–alphabet</b> <i>arg</i></dt> 
<dd>set to `Codons' to prefer codon alphabets</dd>
</dl> <h2>OUTPUT OPTIONS:</h2>
<dl> 
<dt><b>–merge</b></dt> 
<dd>Stack the two alignments into one alignment with duplicate names</dd> 
<dt><b>–dual</b></dt> 
<dd>Write out the two aligned alignments separately</dd> 
<dt><b>–fill</b> <i>arg</i> (=gap)</dt> 
<dd>blank columns filled with: gap or unknown</dd> 
<dt><b>-d</b> <i>arg</i>, <b>–differences-file</b> <i>arg</i></dt> 
<dd>Filename to store differences in AU format</dd> 
<dt><b>–blocksize</b> <i>arg</i> (=20)</dt> 
<dd>Width of blocks of same color</dd> 
<dt><b>–classes</b> <i>arg</i> (=1)</dt> 
<dd>Number of groups for non-matching characters</dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
