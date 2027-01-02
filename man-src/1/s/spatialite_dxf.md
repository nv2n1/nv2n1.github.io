---
title: "spatialite_dxf(1)"
name: "spatialite_dxf"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spatialite_dxf/"
description: "spatialite_dxf – an utility for DXF import"
---

<p>spatialite_dxf – an utility for DXF import</p> <h2>SYNOPSIS</h2>
<pre><code>spatialite_dxf
[-h] [-d pathname] [-x pathname] [-s num] [-p layer_prefix] [-l layer_name] [-all] [-distinct | -mixed] [-auto | -2d | -3d] [-linked | -unlinked] [-a] [-m] [-jo]</code></pre><h2>DESCRIPTION</h2>
<p><b>spatialite_dxf</b> is an utility CLI tool for DXF import.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print help message</dd> 
<dt><b>-d</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>the SpatiaLite DB path</dd> 
<dt><b>-x</b> <i>pathname</i>, <b>--dxf-path</b> <i>pathname</i></dt> 
<dd>the input DXF path</dd> 
<dt><b>-s</b> <i>num</i>, <b>--srid</b> <i>num</i></dt> 
<dd>an explicit SRID value</dd> 
<dt><b>-p</b> <i>layer_prefix</i>, <b>--prefix</b> <i>layer_prefix</i></dt> 
<dd>prefix for DB layer names</dd> 
<dt><b>-l</b> <i>layer_name</i>, <b>--layer</b> <i>layer_name</i></dt> 
<dd>will import a single DXF layer</dd> 
<dt><b>-all</b>, <b>--all-layers</b></dt> 
<dd>will import all layers (default)</dd> 
<dt><b>-distinct</b>, <b>--distinct-layers</b></dt> 
<dd>respecting individual DXF layers</dd> 
<dt><b>-mixed</b>, <b>--mixed-layers</b></dt> 
<dd>merging layers altogether by type <p>distinct|mixed are mutually exclusive; by default: distinct</p> </dd> 
<dt><b>-auto</b>, <b>--auto_2d_3d</b></dt> 
<dd>2D/3D based on input geometries</dd> 
<dt><b>-2d</b>, <b>--force_2d</b></dt> 
<dd>unconditionally force 2D</dd> 
<dt><b>-3d</b>, <b>--force_3d</b></dt> 
<dd>unconditionally force 3D <p>auto|2d|3d are mutually exclusive; by default: auto</p> </dd> 
<dt><b>-linked</b>, <b>--linked-rings</b></dt> 
<dd>support linked polygon rings</dd> 
<dt><b>-unlinked</b>, <b>--unlinked-rings</b></dt> 
<dd>support unlinked polygon rings <p>linked|unlinked are mutually exclusive; by default: none</p> </dd> 
<dt><b>-a</b>, <b>--append</b></dt> 
<dd>appends to already exixting tables</dd> 
<dt><b>-m</b>, <b>--in-memory</b></dt> 
<dd>using IN-MEMORY database</dd> 
<dt><b>-jo</b>, <b>--journal-off</b></dt> 
<dd>unsafe (but faster) mode</dd>
</dl>
