---
title: "fastaq-deinterleave(1)"
name: "fastaq-deinterleave"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastaq-deinterleave/"
description: "fastaq_deinterleave – Splits interleaved paired file into two separate files"
---

<p>fastaq_deinterleave – Splits interleaved paired file into two separate files</p> <h2>DESCRIPTION</h2>
<p>usage: fastaq_deinterleave [options] &lt;infile&gt; &lt;out_fwd&gt; &lt;out_rev&gt;</p>
<p>Deinterleaves sequence file, so that reads are written alternately between two output files</p> <h3>positional arguments:</h3>
<dl> 
<dt>infile</dt> 
<dd>Name of fasta/q file to be deinterleaved</dd> 
<dt>out_fwd</dt> 
<dd>Name of output fasta/q file of forwards reads</dd> 
<dt>out_rev</dt> 
<dd>Name of output fasta/q file of reverse reads</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--fasta_out</b></dt> 
<dd>Use this to write output as fasta (default is same as input)</dd>
</dl>
