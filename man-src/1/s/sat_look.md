---
title: "SAT_look(1)"
name: "sat_look"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sat_look/"
description: "couldn't – SAT_look"
---

<p>couldn't – SAT_look</p> <h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<p>couldn't open master.PRM</p>
<dl> 
 
<dd>Usage: SAT_look master.PRM [-bo[s|d]] &lt; inputfile &gt; outputfile</dd>
</dl>
<dl> 
<dt>master.PRM</dt> 
<dd>- parameter file for master image and points to LED orbit file</dd> 
<dt>inputfile</dt> 
<dd>- lon, lat, elevation [ASCII]</dd> 
<dt>outputfile</dt> 
<dd>- lon, lat, elevation look_E look_N look_U [ASCII default]</dd> 
<dt><b>-bos</b> or <b>-bod</b> -</dt> 
<dd>binary single or double precision output</dd>
<dd>example: SAT_look master.PRM &lt; topo.llt &gt; topo.lltn</dd> 
 
<dd>Note that the output elevation is the one above reference radius specified in the PRM file</dd> 
 
<dd>Usage: SAT_look master.PRM [-bo[s|d]] &lt; inputfile &gt; outputfile</dd></dl>
<dl> 
<dt>master.PRM</dt> 
<dd>- parameter file for master image and points to LED orbit file</dd> 
<dt>inputfile</dt> 
<dd>- lon, lat, elevation [ASCII]</dd> 
<dt>outputfile</dt> 
<dd>- lon, lat, elevation look_E look_N look_U [ASCII default]</dd> 
<dt><b>-bos</b> or <b>-bod</b> -</dt> 
<dd>binary single or double precision output</dd>
<dd>example: SAT_look master.PRM &lt; topo.llt &gt; topo.lltn</dd> 
 
<dd>Note that the output elevation is the one above reference radius specified in the PRM file</dd></dl>
