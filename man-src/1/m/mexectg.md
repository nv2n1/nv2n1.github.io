---
title: "mExecTG(1)"
name: "mexectg"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mexectg/"
description: "mExecTG – Mosaicking executive for 2MASS, SDSS, DSS."
---

<p>mExecTG – Mosaicking executive for 2MASS, SDSS, DSS.</p>
 <h2>SYNOPSIS</h2>
<pre><code>mExecTG [-l][-k][-c][-o output.fits][-d level][-f region.hdr | -h header] survey band [workspace-dir]</code></pre><h2>DESCRIPTION</h2>
<p>Mosaicking executive for 2MASS, SDSS, DSS. Includes remote data and metadata access.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-l</dt> 
<dd>Level only</dd> 
<dt>-k</dt> 
<dd>Keep all</dd> 
<dt>-c</dt> 
<dd>Clean</dd> 
<dt>-d <i>level</i></dt> 
<dd>Debug level  </dd>
</dl> <h2>BUGS</h2>
<p>This module have been used extensively but have not been subject to the same rigorous testing to which the core modules have been subjected. We advise users to contact Montage (montage@ipac.caltech.edu) before employing them to verify limitations in their use and changes in the interfaces.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2014 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
