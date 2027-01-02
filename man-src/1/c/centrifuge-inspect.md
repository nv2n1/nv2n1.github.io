---
title: "centrifuge-inspect(1)"
name: "centrifuge-inspect"
section: "1"
letter: "c"
url: "/docs/linux/man/1-centrifuge-inspect/"
description: "centrifuge-inspect – inspecting the centrifuge index"
---

<p>centrifuge-inspect – inspecting the centrifuge index</p> <h2>SYNOPSIS</h2>
<pre><code>centrifuge-inspect [options]* &lt;cf_base&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Centrifuge version 1.0.3-beta by Daehwan Kim (infphilo@gmail.com, http://www.ccb.jhu.edu/people/infphilo)</p>
<dl> 
<dt>&lt;cf_base&gt;</dt> 
<dd>cf filename minus trailing .1.cf/.2.cf/.3.cf</dd>
<dd>By default, prints FASTA records of the indexed nucleotide sequences to standard out. With <b>-n</b>, just prints names. With <b>-s</b>, just prints a summary of the index parameters and sequences. With <b>-e</b>, preserves colors if applicable.</dd></dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--large-index</b></dt> 
<dd>force inspection of the 'large' index, even if a 'small' one is present.</dd> 
<dt><b>-a</b>/--across &lt;int&gt;</dt> 
<dd>Number of characters across in FASTA output (default: 60)</dd> 
<dt><b>-n</b>/--names</dt> 
<dd>Print reference sequence names only</dd> 
<dt><b>-s</b>/--summary</dt> 
<dd>Print summary incl. ref names, lengths, index properties</dd> 
<dt><b>-e</b>/--bt2-ref</dt> 
<dd>Reconstruct reference from .cf (slow, preserves colors)</dd>
</dl>
<p><b>--conversion-table</b> Print conversion table</p>
<dl> 
<dt><b>--taxonomy-tree</b></dt> 
<dd>Print taxonomy tree</dd> 
<dt><b>--name-table</b></dt> 
<dd>Print names corresponding to taxonomic IDs</dd> 
<dt><b>--size-table</b></dt> 
<dd>Print the lengths of the sequences belonging to the same taxonomic ID</dd> 
<dt><b>-v</b>/--verbose</dt> 
<dd>Verbose output (for debugging)</dd> 
<dt><b>-h</b>/--help</dt> 
<dd>print detailed description of tool and its options</dd> 
<dt><b>--help</b></dt> 
<dd>print this usage message</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
