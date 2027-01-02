---
title: "ociowrite(1)"
name: "ociowrite"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ociowrite/"
description: "ociowrite – write a color transformation to a file"
---

<p>ociowrite – write a color transformation to a file</p> <h2>DESCRIPTION</h2>
<p>ociowrite <b>--</b> write a color transformation to a file</p>
<p>usage: ociowrite [options] <b>--file</b> outputfile</p>
<dl> 
<dt><b>--h</b></dt> 
<dd>Display the help and exit</dd> 
<dt><b>--v</b></dt> 
<dd>Display some general information</dd> 
<dt><b>--colorspaces</b> %s %s</dt> 
<dd>Provide the input and output color spaces</dd> 
<dt><b>--displayview</b> %s %s %s</dt> 
<dd>Provide the input and (display, view) pair</dd> 
<dt><b>--file</b> %s</dt> 
<dd>Transform file path. Format is implied by extension. Formats to write to: ColorCorrection (.cc), ColorCorrectionCollection (.ccc), ColorDecisionList (.cdl), Academy/ASC Common LUT Format (.clf), Color Transform Format (.ctf)</dd>
</dl>
