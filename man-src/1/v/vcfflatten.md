---
title: "vcfflatten(1)"
name: "vcfflatten"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcfflatten/"
description: "vcfflatten"
---

<p><b>vcfflatten</b></p> <h2>SYNOPSIS</h2>
<p>vcfflatten [options][file] -h –help display this help message and exit. -i –ignore-errors do not flatten locus if `AF' is not specified.</p><h2>DESCRIPTION</h2>
<p>Removes multi-allelic sites by picking the most common alternate. Requires allele frequency specification `AF' and use of `G' and `A' to specify the fields which vary according to the Allele or Genotype. VCF file may be specified on the command line or piped as stdin.</p> <h2>OPTIONS</h2>
<dl> 
 
<dd> <pre>Type: transformation
    </pre> </dd>
</dl> <h2>EXIT VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>not 0</b></dt> 
<dd>Failure</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>vcflib</b>(1)</p>  <h2>LICENSE</h2>
<p>Copyright 2011-2024 (C) Erik Garrison and vcflib contributors. MIT licensed. Copyright 2020-2024 (C) Pjotr Prins.</p> <h2>AUTHORS</h2>
<p>Erik Garrison and vcflib contributors.</p>
