---
title: "SAT_llt2rat(1)"
name: "sat_llt2rat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sat_llt2rat/"
description: "SAT_llt2rat – SAT_llt2rat"
---

<p>SAT_llt2rat – SAT_llt2rat</p> <h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<dl> 
 
<dd>Usage: SAT_llt2rat master.PRM prec [-bo[s|d]] &lt; inputfile &gt; outputfile</dd>
</dl>
<dl> 
<dt>master.PRM</dt> 
<dd>- parameter file for master image and points to LED orbit file</dd> 
<dt>precise</dt> 
<dd>- (0) standard back geocoding, (1) - polynomial refinenent (slower)</dd> 
<dt>inputfile</dt> 
<dd>- lon, lat, elevation [ASCII]</dd> 
<dt>outputfile</dt> 
<dd>- range, azimuth, elevation(ref to radius in PRM), lon, lat [ASCII default]</dd> 
<dt><b>-bos</b> or <b>-bod</b> -</dt> 
<dd>binary single or double precision output (only output results within data coverage, PRM num_lines, num_rng_bins )</dd>
<dd>example: SAT_llt2rat master.PRM 0 &lt; topo.llt &gt; topo.ratll</dd> 
 
<dd>Usage: SAT_llt2rat master.PRM prec [-bo[s|d]] &lt; inputfile &gt; outputfile</dd></dl>
<dl> 
<dt>master.PRM</dt> 
<dd>- parameter file for master image and points to LED orbit file</dd> 
<dt>precise</dt> 
<dd>- (0) standard back geocoding, (1) - polynomial refinenent (slower)</dd> 
<dt>inputfile</dt> 
<dd>- lon, lat, elevation [ASCII]</dd> 
<dt>outputfile</dt> 
<dd>- range, azimuth, elevation(ref to radius in PRM), lon, lat [ASCII default]</dd> 
<dt><b>-bos</b> or <b>-bod</b> -</dt> 
<dd>binary single or double precision output (only output results within data coverage, PRM num_lines, num_rng_bins )</dd>
<dd>example: SAT_llt2rat master.PRM 0 &lt; topo.llt &gt; topo.ratll</dd></dl>
