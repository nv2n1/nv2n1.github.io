---
title: "alignment-cat(1)"
name: "alignment-cat"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alignment-cat/"
description: "alignment-cat – Concatenate several alignments (with the same sequence names) end-to-end."
---

<p><b>alignment-cat</b> - Concatenate several alignments (with the same sequence names) end-to-end.</p> <h2>SYNOPSIS</h2>
<pre><code>alignment-cat file1 [file2 ...]</code></pre><h2>DESCRIPTION</h2>
<p>Concatenate several alignments (with the same sequence names) end-to-end.</p> <h2>ALL OPTIONS:</h2>
<dl> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>Produce help message</dd> 
<dt><b>–output</b> <i>arg</i> (=fasta)</dt> 
<dd>Which output format: fasta or phylip?</dd> 
<dt><b>-c</b> <i>arg</i>, <b>–columns</b> <i>arg</i></dt> 
<dd>Ranges of columns to keep, like: 1-10,30-</dd> 
<dt><b>-t</b> <i>arg</i>, <b>–taxa</b> <i>arg</i></dt> 
<dd>Taxa to keep, comma-separated</dd> 
<dt><b>-p</b>, <b>–pad</b></dt> 
<dd>Add gaps to make sequence lengths identical</dd> 
<dt><b>-r</b>, <b>–reverse</b></dt> 
<dd>Reverse the sequences</dd> 
<dt><b>-e</b>, <b>–erase-empty-columns</b></dt> 
<dd>Remove columns with no characters (all gaps).</dd> 
<dt><b>–missing</b> <i>arg</i> (=-?)</dt> 
<dd>What letters are not characters (e.g. gaps)?</dd> 
<dt><b>–strip-gaps</b></dt> 
<dd>Remove all non-character letters from sequences.</dd> 
<dt><b>–reorder-by-tree</b> <i>arg</i></dt> 
<dd>Reorder the sequences given a tree</dd> 
<dt><b>–use-root</b></dt> 
<dd>use the root specified in the tree file to reorder</dd> 
<dt><b>–reorder-by-alignment</b> <i>arg</i></dt> 
<dd>Reorder the sequences following an alignment</dd> 
<dt><b>–align-by-amino</b> <i>arg</i></dt> 
<dd>Arrange nucleotides into codon alignment</dd>
</dl> <h2>EXAMPLES:</h2>
<p>To select columns from an alignment:</p>
<dl> 
 
<dd> <pre>% alignment-cat -c1-10,50-100,600- filename.fasta &gt; result.fasta
% alignment-cat -c5-250/3 filename.fasta &gt; first_codon_position.fasta
% alignment-cat -c6-250/3 filename.fasta &gt; second_codon_position.fasta
    </pre> </dd>
</dl>
<p>To concatenate two or more alignments:</p>
<dl> 
 
<dd> <pre>% alignment-cat filename1.fasta filename2.fasta &gt; all.fasta
    </pre> </dd>
</dl> <h2>REPORTING BUGS:</h2>
<p>BAli-Phy online help: <a href="http://www.bali-phy.org/docs.php">http://www.bali-phy.org/docs.php</a>.</p>
<p>Please send bug reports to <a href="mailto:bali-phy-users@googlegroups.com">bali-phy-users@googlegroups.com</a>.</p> <h2>AUTHORS</h2>
<p>Benjamin Redelings.</p>
