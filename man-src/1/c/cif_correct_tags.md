---
title: "cif_correct_tags(1)"
name: "cif_correct_tags"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_correct_tags/"
description: "cif_correct_tags – correct misspelt tags in a CIF file and output made changes into the standard I/O streams. By default, only tags from CIF Core and CIF COD dictionaries with extra '^_+' prefixes are corrected...."
---

<p>cif_correct_tags – correct misspelt tags in a CIF file and output made changes into the standard I/O streams. By default, only tags from CIF Core and CIF COD dictionaries with extra '^_+' prefixes are corrected. Additionally, a replacement list file can be provided for the correction of misspelt tags.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_correct_tags --options input.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Correct misspelt tags in a CIF file and output made changes into the standard I/O streams. By default, only tags from CIF Core and CIF COD dictionaries with extra '^_+' prefixes are corrected. Additionally, a replacement list file can be provided for the correction of misspelt tags.</p>
 <h2>OPTIONS</h2>
<p>--keep-tag-order <br/> Keep the original tag order in CIF file. Default.</p>
<p>--sort-tags <br/> Reorder tags in CIF file according to COD.</p>

<p>-r, --replacement-list 'replacement-file.lst' <br/> Name of the multi-line replacement list file with <br/> entries of form '_incorrect_tag _correct_tag' to be <br/> used in the correction of misspelt tags.</p>

<p>--cif-input <br/> Use CIF format for input. Default.</p>
<p>--json-input <br/> Use JSON format for input.</p>
<p>--cif-output <br/> Use CIF format for output. Default.</p>
<p>--json-output <br/> Use JSON format for output.</p>
<p>--cif <br/> Use CIF format for both input and output. Default.</p>
<p>--json <br/> Use JSON format for both input and output.</p>

<p>--use-perl-parser <br/> Use Perl parser to parse CIF files.</p>
<p>--use-c-parser <br/> Use C parser to parse CIF files. Default.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_correct_tags bugs using e-mail: cod-bugs@ibt.lt</p>
