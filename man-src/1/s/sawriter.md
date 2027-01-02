---
title: "sawriter(1)"
name: "sawriter"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sawriter/"
description: "sawriter – generate suffix arrays for nucleotide sequences"
---

<p>sawriter – generate suffix arrays for nucleotide sequences</p> <h2>SYNOPSIS</h2>
<p>sawriter saOut fastaIn [fastaIn2 fastaIn3 ...] [-blt p] [-larsson] [-4bit] [-manmy] [-kar]</p><p>sawriter fastaIn (writes to fastIn.sa).</p><h2>OPTIONS</h2>
<p><b>-blt</b> p Build a lookup table on prefixes of length 'p'. This speeds</p>
<dl> 
 
<dd>up lookups considerably (more than the LCP table), but misses matches less than p when searching.</dd>
</dl>
<dl> 
<dt><b>-4bit</b></dt> 
<dd>Read in (one) fasta file as a compressed sequence file.</dd> 
<dt><b>-larsson</b></dt> 
<dd>(default) Uses the method of Larsson and Sadakane to build the array.</dd> 
<dt><b>-mamy</b></dt> 
<dd>Uses the method of MAnber and MYers to build the array (slower than larsson,</dd>
<dd>and produces the same result. This is mainly for double checking the correctness of larsson).</dd></dl>
<dl> 
<dt><b>-kark</b></dt> 
<dd>Use Karkkainen DS3 method for building the suffix array. This will probably be more slow than larsson, but takes only an extra N/(sqrt 3) extra space.</dd> 
<dt><b>-mafe</b></dt> 
<dd>(disabled for now!) Use the lightweight construction algorithm from Manzini and Ferragina</dd> 
<dt><b>-welter</b></dt> 
<dd>Use lightweight (sort of light) suffix array construction. This is a bit more slow than normal larsson.</dd> 
<dt><b>-welterweight</b> N use a difference cover of size N for building the suffix array.</dt> 
<dd>Valid values are 7,32,64,111, and 2281.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
