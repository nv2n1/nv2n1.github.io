---
title: "asn2xml(1)"
name: "asn2xml"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asn2xml/"
description: "asn2xml – translate biological data from ASN.1 to XML"
---

<p>asn2xml – translate biological data from ASN.1 to XML</p> <h2>SYNOPSIS</h2>
<pre><code>asn2xml [-] [-b F] [-e] [-i filename] [-l filename] [-o filename] [-s]</code></pre><h2>DESCRIPTION</h2>
<p><b>asn2xml</b> converts an NCBI Seq-entry or Bioseq-set from ASN.1 format to an isomorphic XML representation. It differs from <b>asn2asn -x</b> in that it converts packed sequence data back into human-readable ASCII text.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>-</b></dt> 
<dd>Print usage message</dd> 
<dt><b>-b F</b></dt> 
<dd>Input asnfile in text mode</dd> 
<dt><b>-e</b></dt> 
<dd>Input is a Seq-entry</dd> 
<dt><b>-i</b> <i>filename</i></dt> 
<dd>Read ASN.1 from <i>filename</i> (default is stdin)</dd> 
<dt><b>-l</b> <i>filename</i></dt> 
<dd>Log errors to <i>filename</i> (default is stderr)</dd> 
<dt><b>-o</b> <i>filename</i></dt> 
<dd>Write XML to <i>filename</i> (default is stdout)</dd> 
<dt><b>-s</b></dt> 
<dd>Input is a Seq-submit</dd>
</dl> <h2>AUTHOR</h2>
<p>The National Center for Biotechnology Information.</p> <h2>SEE ALSO</h2>
<p><b>asn2all</b>(1), <b>asn2asn</b>(1), <b>asn2ff</b>(1), <b>asn2fsa</b>(1), <b>asn2gb</b>(1), <b>asndhuff</b>(1), <b>gene2xml</b>(1), /usr/share/doc/ncbi-tools-bin/README.asn2xml, /usr/share/doc/libncbi6t64/ncbixml.txt.gz</p>
