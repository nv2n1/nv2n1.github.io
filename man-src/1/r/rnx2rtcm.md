---
title: "rnx2rtcm(1)"
name: "rnx2rtcm"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rnx2rtcm/"
description: "rnx2rtcm – rinex to rtcm converter"
---

<p>rnx2rtcm – rinex to rtcm converter</p> <h2>SYNOPSIS</h2>
<pre><code>rnx2rtcm [options] [infile ...]</code></pre><h2>DESCRIPTION</h2>
<p>Convert rinex to rtcm.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-ts y/m/d h:m:s</dt> 
<dd>start time (gpst)</dd> 
<dt>-te y/m/d h:m:s</dt> 
<dd>end time (gpst)</dd> 
<dt>-ti tint</dt> 
<dd>time interval (s)</dd> 
<dt>-sta staid</dt> 
<dd>station id</dd> 
<dt>-out outfile</dt> 
<dd>output rtcm file</dd> 
<dt>-typ type[,type...]</dt> 
<dd>rtcm message types</dd> 
<dt>-x level</dt> 
<dd>debug trace level</dd>
</dl>
