---
title: "gene2xml(1)"
name: "gene2xml"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gene2xml/"
description: "gene2xml – convert NCBI Entrez Gene ASN.1 into XML"
---

<p>gene2xml – convert NCBI Entrez Gene ASN.1 into XML</p> <h2>SYNOPSIS</h2>
<pre><code>gene2xml [-] [-b] [-c] [-i filename] [-l] [-o filename] [-p path] [-r path] [-t N] [-x] [-y] [-z]</code></pre><h2>DESCRIPTION</h2>
<p><b>gene2xml</b> is a stand-alone program that converts Entrez Gene ASN.1 into XML. Entrez Gene data are stored as compressed binary Entrezgene-Set ASN.1 files on the NCBI ftp site, and have the suffix <b>.ags.gz</b>. These are several-fold smaller than compressed XML files, resulting in a significant savings of disk storage and network bandwidth. Normal processing by gene2xml produces text XML files with the same name but with <b>.xgs</b> as the suffix.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-b</b></dt> 
<dd>File is Binary</dd> 
<dt><b>-c</b></dt> 
<dd>File is Compressed</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Single Input file (standard input by default) when not using <b>-p</b></dd> 
<dt><b>-l</b></dt> 
<dd>Log processing (list files processed when using <b>-p</b>)</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Single Output file (standard output by default) when not using <b>-p</b></dd> 
<dt><b>-p</b> <i>path</i></dt> 
<dd>Path to Files (if processing an entire directory)</dd> 
<dt><b>-r</b> <i>path</i></dt> 
<dd>Path for Results when using <b>-p</b>; defaults to the input directory</dd> 
<dt><b>-t</b> <i>N</i></dt> 
<dd>Limit to the given Taxon ID (per <b>http://www.ncbi.nlm.nih.gov/Taxonomy/</b>)</dd> 
<dt><b>-x</b></dt> 
<dd>Extract .ags to text .agc (format previously distributed)</dd> 
<dt><b>-y</b></dt> 
<dd>Combine .agc to text .ags (for testing)</dd> 
<dt><b>-z</b></dt> 
<dd>Combine .agc to binary .ags, then gzip</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>asn2all</b>(1), <b>asn2asn</b>(1), <b>asn2xml</b>(1), <b>asndhuff</b>(1), /usr/share/doc/ncbi-tools-bin/gene2xml.txt.gz, /usr/share/doc/libncbi6t64/ncbixml.txt.gz</p>
