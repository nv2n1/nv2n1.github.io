---
title: "fp2preview(1)"
name: "fp2preview"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fp2preview/"
description: "fp2preview – generate a preview for a library footprint"
---

<p>fp2preview – generate a preview for a library footprint</p> <h2>SYNPOSIS</h2>
<pre><b>fp2preview [</b><i>options</i><b>] [</b><i>inputfile</i><b>]</b></pre> <h2>DECSRIPTION</h2>
<p><b>fp2preview</b> invokes pcb-rnd to generate a preview image of a library footprint. Its main use is to have a automated, light-weight footprint preview generator using a static linked pcb-rnd (e.g. on web servers).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--photo</b></dt> 
<dd>draw the footprint in &quot;photo realistic mode&quot;</dd> 
<dt><b>-p</b></dt> 
<dd>same as --photo</dd> 
<dt><b>--grid unit</b></dt> 
<dd>set grid unit e.g. to mm or mil</dd> 
<dt><b>-g unit</b></dt> 
<dd>same as --grid</dd> 
<dt><b>--mm</b></dt> 
<dd>use an mm grid instead of a mil grid; shorthand for -g mm</dd> 
<dt><b>--annotation types</b></dt> 
<dd>turn on annotation types; types is a string that may consist &quot;pins&quot; for pin/pad numbers, &quot;dimname&quot; and &quot;dimvalue&quot; for dimension names and values and &quot;background&quot; for drawing a background under annotation text</dd>
</dl>
