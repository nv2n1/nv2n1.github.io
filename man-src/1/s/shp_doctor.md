---
title: "shp_doctor(1)"
name: "shp_doctor"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shp_doctor/"
description: "shp_doctor – analysis/sanitizing tool for SHAPEFILES"
---

<p>shp_doctor – analysis/sanitizing tool for SHAPEFILES</p> <h2>SYNOPSIS</h2>
<pre><code>shp_doctor
[-h] [-i pathname] [--analyze] [--ignore-shape-type] [--ignore-extent] [--ignore-shx] [-dbf]</code></pre><h2>DESCRIPTION</h2>
<p><b>shp_doctor</b> is an analysis/sanitizing tool for SHAPEFILES.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print help message</dd> 
<dt><b>-i</b> <i>pathname</i>, <b>--in-path</b> <i>pathname</i></dt> 
<dd>the SHP path (no suffix) or the full DBF path (-dbf)</dd> 
<dt><b>--analyze</b></dt> 
<dd>perform analysis (default)</dd> 
<dt><b>--ignore-shape-type</b></dt> 
<dd>ignore entities' shape-type</dd> 
<dt><b>--ignore-extent</b></dt> 
<dd>ignore coord consistency</dd> 
<dt><b>--ignore-shx</b></dt> 
<dd>ignore the SHX file</dd> 
<dt><b>-dbf</b>, <b>--bare-dbf</b></dt> 
<dd>bare DBF check</dd>
</dl>
