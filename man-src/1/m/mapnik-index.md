---
title: "mapnik-index(1)"
name: "mapnik-index"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mapnik-index/"
description: "mapnik-index – Mapnik CSV/GeoJSON index utility"
---

<p>mapnik-index – Mapnik CSV/GeoJSON index utility</p> <h2>SYNOPSIS</h2>
<pre><code>mapnik-index
[options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mapnik-index</b> is a utilty to create index files for CSV and GeoJSON data files. The index files will have .index appended to the input filenames.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>produce usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version string</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbose output</dd> 
<dt><b>-d</b>, <b>--depth</b> <i>number</i></dt> 
<dd>max tree depth (default 8)</dd> 
<dt><b>-r</b>, <b>--ratio</b> <i>number</i></dt> 
<dd>split ratio (default 0.55)</dd> 
<dt><b>-s</b>, <b>--separator</b> <i>character</i></dt> 
<dd>CSV columns separator</dd> 
<dt><b>-q</b>, <b>--quote</b> <i>character</i></dt> 
<dd>CSV columns quote</dd> 
<dt><b>--files</b> <i>path...</i></dt> 
<dd>Files to index: file1 file2 ...fileN</dd>
</dl>
