---
title: "salmon-quant(1)"
name: "salmon-quant"
section: "1"
letter: "s"
url: "/docs/linux/man/1-salmon-quant/"
description: "salmon_quant – highly-accurate, transcript-level quantification estimates from RNA-seq data"
---

<p>salmon_quant – highly-accurate, transcript-level quantification estimates from RNA-seq data</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>salmon v1.10.3 ===============</dd> 
 
<dd>salmon quant has two modes <b>---</b> one quantifies expression using raw reads and the other makes use of already-aligned reads (in BAM/SAM format). Which algorithm is used depends on the arguments passed to salmon quant. If you provide salmon with alignments '-a [ <b>--alignments</b> ]' then the alignment-based algorithm will be used, otherwise the algorithm for quantifying from raw reads will be used.</dd> 
 
<dd>to view the help for salmon's selective-alignment-based mode, use the command</dd> 
 
<dd>salmon quant <b>--help-reads</b></dd> 
 
<dd>To view the help for salmon's alignment-based mode, use the command</dd> 
 
<dd>salmon quant <b>--help-alignment</b></dd>
</dl>
