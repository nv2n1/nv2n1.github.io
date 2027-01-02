---
title: "Psequin(1)"
name: "psequin"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psequin/"
description: "Psequin – submit sequences to Genbank, EMBL, and DDBJ"
---

<p>Psequin – submit sequences to Genbank, EMBL, and DDBJ</p> <h2>SYNOPSIS</h2>
<pre><code>Psequin [-b] [-bse] [-e] [-f filename] [-gc] [-h] [-oldaln] [-oldasn] [-oldgph] [-oldseq] [-oldsource] [-s] [-w] [-x]</code></pre><h2>DESCRIPTION</h2>
<p><b>Psequin</b> is a program designed to aid in the submission of sequences to the GenBank, EMBL, and DDBJ sequence databases. It was written at the National Center for Biotechnology Information, part of the National Library of Medicine at the National Institutes of Health.</p>
<p><b>Psequin</b> can assemble the essential elements of a GenBank record from simple FASTA-format text files. For example, the program obtains the proper genetic code from an organism name, and automatically determines coding region intervals by back-translation from the protein sequence. An on-line help window scrolls to the appropriate place as the user moves between and within data entry forms, giving relevant details on what information is expected.</p>
<p><b>Psequin</b> also contains a number of built-in validation functions for quality assurance. Features such as splice sites and coding region translations are checked for accuracy or internal consistency. Double-clicking on an error message launches an appropriate editor by which the user can correct any problems.</p>
<p><b>Psequin</b> provides live, clickable views of the data in a variety of formats, including a report form, GenBank flatfile, EMBL flatfile, and a graphical view. Double clicking on an item in any of these formats launches an editor for that item. The editor is capable of maintaining correct feature table positions as the underlying sequence is edited. It can display features on the sequence during editing, and allows feature intervals to be adjusted by direct manipulation.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Bioseq-set mode</dd> 
<dt><b>-bse</b></dt> 
<dd>binseqentry mode</dd> 
<dt><b>-e</b></dt> 
<dd>Entrez mode</dd> 
<dt><b>-f</b> <i>filename</i></dt> 
<dd>read from <i>filename</i></dd> 
<dt><b>-gc</b></dt> 
<dd>genome center mode</dd> 
<dt><b>-h</b></dt> 
<dd>turn off automatic help</dd> 
<dt><b>-oldaln</b></dt> 
<dd>use old alignment reader</dd> 
<dt><b>-oldasn</b></dt> 
<dd>leave as old ASN.1</dd> 
<dt><b>-oldgph</b></dt> 
<dd>use old graphic view</dd> 
<dt><b>-oldseq</b></dt> 
<dd>use old sequence view</dd> 
<dt><b>-oldsource</b></dt> 
<dd>use old flat-file source format</dd> 
<dt><b>-s</b></dt> 
<dd>subtool mode</dd> 
<dt><b>-w</b></dt> 
<dd>workbench mode</dd> 
<dt><b>-x</b></dt> 
<dd>read from standard input</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>asnmacro</b>(1), <b>sbtedit</b>(1), <b>tbl2asn</b>(1), /usr/share/doc/ncbi-tools-x11/sequin.htm, &lt;http://www.ncbi.nlm.nih.gov/Sequin/&gt;.</p>
