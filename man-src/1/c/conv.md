---
title: "conv(1)"
name: "conv"
section: "1"
letter: "c"
url: "/docs/linux/man/1-conv/"
description: "conv – conv"
---

<p>conv – conv</p> <h2>SYNOPSIS</h2>
<pre><code>conv idec jdec filter_file input output</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<dl> 
 
<dd>conv [GMTSAR] - 2-D image convolution</dd>
</dl>
<dl> 
<dt>idec</dt> 
<dd>- row decimation factor</dd> 
<dt>jdec</dt> 
<dd>- column decimation factor</dd> 
<dt>filter_file</dt> 
<dd>- eg. filters/gauss17x5</dd> 
<dt>input</dt> 
<dd>- name of file to be filtered (I*2 or R*4)</dd> 
<dt>output</dt> 
<dd>- name of filtered output file (R*4 only)</dd>
<dd>examples: conv 4 2 filters/gauss9x5 IMG-HH-ALPSRP109430660-H1.0__A.PRM test.grd (makes and filters amplitude file from an SLC-file)</dd> 
 
<dd>conv 4 2 filters/gauss5x5 infile.grd outfile.grd (filters a float file)</dd> 
 
<dd>conv [GMTSAR] - 2-D image convolution</dd></dl>
<p>Usage: conv idec jdec filter_file input output</p>
<dl> 
<dt>idec</dt> 
<dd>- row decimation factor</dd> 
<dt>jdec</dt> 
<dd>- column decimation factor</dd> 
<dt>filter_file</dt> 
<dd>- eg. filters/gauss17x5</dd> 
<dt>input</dt> 
<dd>- name of file to be filtered (I*2 or R*4)</dd> 
<dt>output</dt> 
<dd>- name of filtered output file (R*4 only)</dd>
<dd>examples: conv 4 2 filters/gauss9x5 IMG-HH-ALPSRP109430660-H1.0__A.PRM test.grd (makes and filters amplitude file from an SLC-file)</dd> 
 
<dd>conv 4 2 filters/gauss5x5 infile.grd outfile.grd (filters a float file)</dd></dl>
