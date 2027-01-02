---
title: "make_s1a_tops_6par(1)"
name: "make_s1a_tops_6par"
section: "1"
letter: "m"
url: "/docs/linux/man/1-make_s1a_tops_6par/"
description: "make_s1a_tops_6par – make_s1a_tops_6par"
---

<p>make_s1a_tops_6par – make_s1a_tops_6par</p> <h2>SYNOPSIS</h2>
<pre><code>make_s1a_tops_6par xml_file tiff_file output mode rng_shift azi_shift stretch_a a_stretch_a stretch_r a_stretch_r</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<dl> 
<dt>xml_file</dt> 
<dd>- name of xml file</dd> 
<dt>tiff_file</dt> 
<dd>- name of tiff file</dd> 
<dt>output</dt> 
<dd>- stem name of output files .PRM, .LED, .SLC</dd> 
<dt>mode</dt> 
<dd>- (0) no SLC; (1) center SLC; (2) high SLCH and low SLCL</dd> 
<dt>rng_shift</dt> 
<dd>- fractional part of desired range shift</dd> 
<dt>azi_shift</dt> 
<dd>- fractional part of desired azimuth shift</dd> 
<dt>stretch_a</dt> 
<dd>- additional azimuth shift in range dir</dd>
<dd>a_stretch_a - additional azimuth shift in azimuth dir stretch_r - additional range shift in range dir a_stretch_r - additional range shift in azimuth dir</dd></dl>
<p>Example: make_s1a_tops_6par s1a-s1-slc-vv-20140807.xml s1a-s1-slc-vv-20140807.tiff S1A20140807 1 0.4596 .9109 2.18065e-06 <b>-3</b>.63255e-06 1.37343e-05 <b>-3</b>.13352e-05</p>
<p>Output: S1A20140807.PRM S1A20140807.LED S1A20140807.SLC</p>
<p>Usage: make_s1a_tops_6par xml_file tiff_file output mode rng_shift azi_shift stretch_a a_stretch_a stretch_r a_stretch_r</p>
<dl> 
<dt>xml_file</dt> 
<dd>- name of xml file</dd> 
<dt>tiff_file</dt> 
<dd>- name of tiff file</dd> 
<dt>output</dt> 
<dd>- stem name of output files .PRM, .LED, .SLC</dd> 
<dt>mode</dt> 
<dd>- (0) no SLC; (1) center SLC; (2) high SLCH and low SLCL</dd> 
<dt>rng_shift</dt> 
<dd>- fractional part of desired range shift</dd> 
<dt>azi_shift</dt> 
<dd>- fractional part of desired azimuth shift</dd> 
<dt>stretch_a</dt> 
<dd>- additional azimuth shift in range dir</dd>
<dd>a_stretch_a - additional azimuth shift in azimuth dir stretch_r - additional range shift in range dir a_stretch_r - additional range shift in azimuth dir</dd></dl>
<p>Example: make_s1a_tops_6par s1a-s1-slc-vv-20140807.xml s1a-s1-slc-vv-20140807.tiff S1A20140807 1 0.4596 .9109 2.18065e-06 <b>-3</b>.63255e-06 1.37343e-05 <b>-3</b>.13352e-05</p>
<p>Output: S1A20140807.PRM S1A20140807.LED S1A20140807.SLC</p>
