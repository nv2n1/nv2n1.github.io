---
title: "shp_sanitize(1)"
name: "shp_sanitize"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shp_sanitize/"
description: "shp_sanitize – analysis/sanitizing tool for broken SHAPEFILES"
---

<p>shp_sanitize – analysis/sanitizing tool for broken SHAPEFILES</p> <h2>SYNOPSIS</h2>
<pre><code>shp_sanitize
[OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>shp_sanitize</b> is an analysis/sanitizing tool for SHAPEFILES.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print help message</dd> 
<dt><b>-idir</b> <i>pathname</i>, <b>--in-dir</b> <i>pathname</i></dt> 
<dd>directory expected to contain all SHPs to be checked</dd> 
<dt><b>-odir</b> <i>pathname</i>, <b>--out-dir</b> <i>pathname</i></dt> 
<dd>directory where to store all repaired SHPs</dd> 
<dt><b>-geom</b>, <b>--invalid-geoms</b></dt> 
<dd>checks for invalid Geometries</dd> 
<dt><b>-esri</b>, <b>--esri-flag</b></dt> 
<dd>tolerates ESRI-like inner holes</dd> 
<dt><b>-force</b>, <b>--force-repair</b></dt> 
<dd>unconditionally repair</dd>
</dl>
