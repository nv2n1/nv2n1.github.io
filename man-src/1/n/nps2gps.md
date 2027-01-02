---
title: "nps2gps(1)"
name: "nps2gps"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nps2gps/"
description: "nps2gps – convert nucleotide-protein sets to ASN.1 genomic product sets"
---

<p>nps2gps – convert nucleotide-protein sets to ASN.1 genomic product sets</p> <h2>SYNOPSIS</h2>
<pre><code>nps2gps [-] [-B] [-D] [-F] [-G str] [-L] [-N] [-P] [-Q] [-R] [-S] [-T] [-U] [-f str] [-i filename] [-o filename] [-p path] [-r path] [-x str]</code></pre><h2>DESCRIPTION</h2>
<p><b>nps2gps</b> converts NCBI Bioseq-sets from simple nucleotide-protein sets to full genomic product sets complete with mRNA transcripts, which it outputs as text ASN.1.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-B</b></dt> 
<dd>NG and NR rRNA</dd> 
<dt><b>-D</b></dt> 
<dd>RefSeq mRNA Titles</dd> 
<dt><b>-F</b></dt> 
<dd>Map by Feature ID</dd> 
<dt><b>-G</b> <i>str</i></dt> 
<dd>General ID database name</dd> 
<dt><b>-L</b></dt> 
<dd>Lock components in advance</dd> 
<dt><b>-N</b></dt> 
<dd>Promote Non-coding RNAs</dd> 
<dt><b>-P</b></dt> 
<dd>mRNA ID from Protein</dd> 
<dt><b>-Q</b></dt> 
<dd>Special mRNA titles</dd> 
<dt><b>-R</b></dt> 
<dd>Enable Remote fetching from ID</dd> 
<dt><b>-S</b></dt> 
<dd>Special ncRNA on preRNA</dd> 
<dt><b>-T</b></dt> 
<dd>Map by Transcript ID</dd> 
<dt><b>-U</b></dt> 
<dd>Remove Unnecessary gene cross-references</dd> 
<dt><b>-f</b> <i>str</i></dt> 
<dd>Substring filter</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Single input file (default = stdin)</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Single output file (default = stdout)</dd> 
<dt><b>-p</b> <i>path</i></dt> 
<dd>Path to files for batch conversion</dd> 
<dt><b>-r</b> <i>path</i></dt> 
<dd>Path for results of batch conversion</dd> 
<dt><b>-x</b> <i>str</i></dt> 
<dd>File selection suffix for batch conversion (default = <b>.ent</b>)</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>asn2asn</b>(1), <b>asn2ff</b>(1), <b>asn2gb</b>(1), <b>asn2xml</b>(1), <b>asndhuff</b>(1).</p>
