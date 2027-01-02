---
title: "resamp(1)"
name: "resamp"
section: "1"
letter: "r"
url: "/docs/linux/man/1-resamp/"
description: "resamp – resamp"
---

<p>resamp – resamp</p> <h2>SYNOPSIS</h2>
<pre><code>resamp master.PRM aligned.PRM new_aligned.PRM new_aligned.SLC intrp</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<dl> 
<dt>master.PRM</dt> 
<dd>- PRM for master imagea</dd> 
<dt>aligned.PRM</dt> 
<dd>- PRM for aligned image</dd> 
<dt>new_aligned.PRM</dt> 
<dd>- PRM for aligned aligned image</dd> 
<dt>new_aligned.SLC</dt> 
<dd>- SLC for aligned aligned image</dd> 
<dt>intrp</dt> 
<dd>- interpolation method: 1-nearest; 2-bilinear; 3-biquadratic; 4-bisinc</dd>
</dl>
<p>Usage: resamp master.PRM aligned.PRM new_aligned.PRM new_aligned.SLC intrp</p>
<dl> 
<dt>master.PRM</dt> 
<dd>- PRM for master imagea</dd> 
<dt>aligned.PRM</dt> 
<dd>- PRM for aligned image</dd> 
<dt>new_aligned.PRM</dt> 
<dd>- PRM for aligned aligned image</dd> 
<dt>new_aligned.SLC</dt> 
<dd>- SLC for aligned aligned image</dd> 
<dt>intrp</dt> 
<dd>- interpolation method: 1-nearest; 2-bilinear; 3-biquadratic; 4-bisinc</dd>
</dl>
