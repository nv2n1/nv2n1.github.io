---
title: "MaskPrimers.py(1)"
name: "maskprimers-py"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maskprimers-py/"
description: "MaskPrimers.py – Removes primers and annotates sequences with primer and barcode identifiers"
---

<p>MaskPrimers.py – Removes primers and annotates sequences with primer and barcode identifiers</p> <h2>DESCRIPTION</h2>
<p>usage: MaskPrimers.py [--version] [-h] ...</p>
<p>Removes primers and annotates sequences with primer and barcode identifiers</p> <h3>help:</h3>
<dl> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd>
</dl> <h3>subcommands:</h3>
<dl> 
 
<dd>Alignment method</dd>
</dl>
<dl> 
<dt>align</dt> 
<dd>Find primer matches using pairwise local alignment.</dd> 
<dt>score</dt> 
<dd>Find primer matches by scoring primers at a fixed position.</dd> 
<dt>extract</dt> 
<dd>Remove and annotate a fixed sequence region.</dd>
</dl> <h3>output files:</h3>
<dl> 
 
<dd>mask-pass</dd> 
 
<dd>processed reads with successful primer matches.</dd> 
 
<dd>mask-fail</dd> 
 
<dd>raw reads failing primer identification.</dd>
</dl> <h3>output annotation fields:</h3>
<dl> 
 
<dd>SEQORIENT</dd> 
 
<dd>the orientation of the output sequence. Either F (input) or RC (reverse complement of input).</dd> 
 
<dd>PRIMER</dd> 
 
<dd>name of the best primer match.</dd> 
 
<dd>BARCODE</dd> 
 
<dd>the sequence preceding the primer match. Only output when the <b>--barcode</b> flag is specified.</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
