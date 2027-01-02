---
title: "make_s1a_tops(1)"
name: "make_s1a_tops"
section: "1"
letter: "m"
url: "/docs/linux/man/1-make_s1a_tops/"
description: "make_s1a_tops – make_s1a_tops"
---

<p>make_s1a_tops – make_s1a_tops</p> <h2>SYNOPSIS</h2>
<pre><code>make_slc_s1a_tops xml_file tiff_file output mode dr.grd da.grd</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<dl> 
<dt>xml_file</dt> 
<dd>- name of xml file</dd> 
<dt>tiff_file</dt> 
<dd>- name of tiff file</dd> 
<dt>output</dt> 
<dd>- stem name of output files .PRM, .LED, .SLC</dd> 
<dt>mode</dt> 
<dd>- (0) no SLC; (1) center SLC; (2) high SLCH and lowSLCL; (3) output ramp phase</dd> 
<dt>dr.grd</dt> 
<dd>- range shift table to be read in</dd> 
<dt>da.grd</dt> 
<dd>- azimuth shift table to be read in</dd>
</dl>
<p>Example: make_slc_s1a_tops s1a-s1-slc-vv-20140807.xml s1a-s1-slc-vv-20140807.tiff S1A20140807 1 dr.grd da.grd</p>
<dl> 
 
<dd>make_slc_s1a_tops s1a-s1-slc-vv-20140807.xml s1a-s1-slc-vv-20140807.tiff S1A20140807 1</dd>
</dl>
<p>Output: mode 1: S1A20140807.PRM S1A20140807.LED S1A20140807.SLC</p>
<dl> 
 
<dd>mode 2: S1A20140807.PRM S1A20140807.LED S1A20140807.SLCH S1A20140807.SLCL S1A20140807.BB</dd>
</dl>
<p>Note: if dr and da are not given, SLCs will be written with no shifts.</p>
<dl> 
 
<dd>s1a-aux.xml and manifest.safe(exclude the first line) should be concatenated to the xml_file for</dd> 
 
<dd>acquisitions acquired before Mar 2015 (IPF version change). If not concatenated or IPF version is 2.43+,</dd> 
 
<dd>elevation antenna pattern correction(EAP) will not be applied</dd>
</dl>
<p>Usage: make_slc_s1a_tops xml_file tiff_file output mode dr.grd da.grd</p>
<dl> 
<dt>xml_file</dt> 
<dd>- name of xml file</dd> 
<dt>tiff_file</dt> 
<dd>- name of tiff file</dd> 
<dt>output</dt> 
<dd>- stem name of output files .PRM, .LED, .SLC</dd> 
<dt>mode</dt> 
<dd>- (0) no SLC; (1) center SLC; (2) high SLCH and lowSLCL; (3) output ramp phase</dd> 
<dt>dr.grd</dt> 
<dd>- range shift table to be read in</dd> 
<dt>da.grd</dt> 
<dd>- azimuth shift table to be read in</dd>
</dl>
<p>Example: make_slc_s1a_tops s1a-s1-slc-vv-20140807.xml s1a-s1-slc-vv-20140807.tiff S1A20140807 1 dr.grd da.grd</p>
<dl> 
 
<dd>make_slc_s1a_tops s1a-s1-slc-vv-20140807.xml s1a-s1-slc-vv-20140807.tiff S1A20140807 1</dd>
</dl>
<p>Output: mode 1: S1A20140807.PRM S1A20140807.LED S1A20140807.SLC</p>
<dl> 
 
<dd>mode 2: S1A20140807.PRM S1A20140807.LED S1A20140807.SLCH S1A20140807.SLCL S1A20140807.BB</dd>
</dl>
<p>Note: if dr and da are not given, SLCs will be written with no shifts.</p>
<dl> 
 
<dd>s1a-aux.xml and manifest.safe(exclude the first line) should be concatenated to the xml_file for</dd> 
 
<dd>acquisitions acquired before Mar 2015 (IPF version change). If not concatenated or IPF version is 2.43+,</dd> 
 
<dd>elevation antenna pattern correction(EAP) will not be applied</dd>
</dl>
