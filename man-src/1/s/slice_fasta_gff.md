---
title: "slice_fasta_gff(1)"
name: "slice_fasta_gff"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slice_fasta_gff/"
description: "slice_fasta_gff – Slice subsequences from an input FASTA file"
---

<p>slice_fasta_gff – Slice subsequences from an input FASTA file</p> <h2>SYNOPSIS</h2>
<pre><code>slice_fasta [options] &lt;FASTA file&gt; &lt;GFF file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>slice_fasta from FSA 1.15.9</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--type</b> &lt;string&gt;</dt> 
<dd>only look at features of particular type</dd>
</dl>
<p>Slice subsequences from an input FASTA file. Assumes 1-based, fully-closed coordinates. If no strand information is available, then the + strand is assumed. If the - strand is requested, then the subsequence is pulled out and then reverse-complemented.</p>
<p>Assumes a DNA alphabet.</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
