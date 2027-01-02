---
title: "exif_loader(1)"
name: "exif_loader"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exif_loader/"
description: "exif_loader – upload JPEG/EXIF photos into a DB"
---

<p>exif_loader – upload JPEG/EXIF photos into a DB</p> <h2>SYNOPSIS</h2>
<pre><code>exif_loader
[-h] [-d pathname] [-D dir_path | -f file_name] [--any-exif | --gps-exif-only] [--metadata | --no-metadata]</code></pre><h2>DESCRIPTION</h2>
<p><b>exif_loader</b> is a tool for uploading JPEG/EXIF photos into a DB, preserving full Exif metadata and building Geometry from GPS tags (if present).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print help message</dd> 
<dt><b>-d</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>the SpatiaLite db path</dd> 
<dt><b>-D</b> <i>dir_path</i>, <b>--dir</b> <i>dir_path</i></dt> 
<dd>the DIR path containing EXIF files</dd> 
<dt><b>-f</b> <i>file_name</i>, <b>--file-path</b> <i>file_name</i></dt> 
<dd>a single EXIF file</dd> 
<dt><b>--any-exif</b></dt> 
<dd>don't limit to GPS only EXIF tags (default)</dd> 
<dt><b>--gps-exif-only</b></dt> 
<dd>only load GPS EXIF tags</dd> 
<dt><b>--metadata</b></dt> 
<dd>also load EXIF meta data (default)</dd> 
<dt><b>--no-metadata</b></dt> 
<dd>don't load any EXIF meta data</dd>
</dl>
