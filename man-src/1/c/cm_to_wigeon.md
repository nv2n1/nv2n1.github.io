---
title: "cm_to_wigeon(1)"
name: "cm_to_wigeon"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cm_to_wigeon/"
description: "cm_to_wigeon – helper for wigeon (Pintail 16S DNA anomaly detection)"
---

<p>cm_to_wigeon – helper for wigeon (Pintail 16S DNA anomaly detection)</p> <h2>DESCRIPTION</h2>
<p><b>Unfortunately this tools that comes in connection with wigeon(1)</b> <b>is not documented but it regards the options below. If you know</b> <b>better about its purpose please drop us a note using reportbug on</b> <b>your Debian system.</b></p> <h2>OPTIONS</h2> <h3>Required:</h3>
<dl> 
<dt><b>--query_NAST</b></dt> 
<dd>multi-fasta file containing query sequences in alignment format</dd> 
<dt><b>--db_NAST</b></dt> 
<dd>db in NAST format</dd> 
<dt><b>--db_FASTA</b></dt> 
<dd>db in fasta format (megablast formatted)</dd>
</dl> <h3>Common options</h3>
<dl> 
<dt><b>-n</b></dt> 
<dd>number of top matching database sequences to compare to (default 15)</dd> 
<dt><b>-R</b></dt> 
<dd>min divergence ratio default: 1.007</dd> 
<dt><b>-P</b></dt> 
<dd>min percent identity among matching sequences (default 90)</dd>
</dl> <h3>Parameters to tune ChimeraMaligner:</h3>
<p>Scoring parameters:</p>
<dl> 
<dt><b>-M</b></dt> 
<dd>match score (default: +5)</dd> 
<dt><b>-N</b></dt> 
<dd>mismatch penalty (default: <b>-4</b>)</dd> 
<dt><b>-Q</b></dt> 
<dd>min query coverage by matching database sequence (default: 70)</dd> 
<dt><b>-T</b></dt> 
<dd>maximum traverses of the multiple alignment (default: 1)</dd>
</dl> <h3>Flags:</h3>
<dl> 
<dt><b>--printAlignments</b></dt> 
<dd>(default off)</dd> 
<dt><b>-v</b></dt> 
<dd>verbose</dd> 
<dt><b>--exec_dir</b></dt> 
<dd>cd here before running</dd>
</dl> <h2>SEE ALSO</h2>
<p>http://microbiomeutil.sourceforge.net/</p> <h2>AUTHOR</h2>
<p>This manual page was written by Andreas Tille &lt;tille@debian.org&gt; but can be freely used for any other distribution.</p>
