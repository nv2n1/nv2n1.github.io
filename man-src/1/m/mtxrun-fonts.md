---
title: "mtxrun-fonts(1)"
name: "mtxrun-fonts"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mtxrun-fonts/"
description: "mtx-fonts – ConTeXt Font Database Management"
---

<p> mtx-fonts – ConTeXt Font Database Management</p> <h2>SYNOPSIS</h2>
<pre><code>mtxrun --script fonts [ OPTIONS ... ] [ FILENAMES ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ConTeXt Font Database Management</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--convert</b></dt> 
<dd>save open type font in raw table</dd> 
<dt><b>--unpack</b></dt> 
<dd>save a tma file in a more readable format</dd> 
<dt><b>--reload</b></dt> 
<dd>generate new font database (use --force when in doubt)</dd> 
<dt><b>--reload</b></dt> 
<dd>--simple:generate luatex-fonts-names.lua (not for context!)</dd> 
<dt><b>--list</b></dt> 
<dd>--name: list installed fonts, filter by name [--pattern]</dd> 
<dt><b>--list</b></dt> 
<dd>--spec: list installed fonts, filter by spec [--filter]</dd> 
<dt><b>--list</b></dt> 
<dd>--file: list installed fonts, filter by file [--pattern]</dd> 
<dt><b>--pattern=str</b></dt> 
<dd>filter files using pattern</dd> 
<dt><b>--filter=list</b></dt> 
<dd>key-value pairs</dd> 
<dt><b>--all</b></dt> 
<dd>show all found instances (combined with other flags)</dd> 
<dt><b>--info</b></dt> 
<dd>give more details</dd> 
<dt><b>--trackers=list</b></dt> 
<dd>enable trackers</dd> 
<dt><b>--statistics</b></dt> 
<dd>some info about the database</dd> 
<dt><b>--names</b></dt> 
<dd>use name instead of unicodes</dd> 
<dt><b>--cache=str</b></dt> 
<dd>use specific cache (otl or otf)</dd> 
<dt><b>--pattern=str</b></dt> 
<dd>filter files using pattern</dd> 
<dt><b>--coverage=str</b></dt> 
<dd>character list</dd>
</dl> <h2>AUTHOR</h2>
<p>More information about ConTeXt and the tools that come with it can be found at:</p>

<p><b>maillist:</b> ntg-context@ntg.nl / http://www.ntg.nl/mailman/listinfo/ntg-context</p>
<p><b>webpage:</b> http://www.pragma-ade.nl / http://tex.aanhet.net</p>
<p><b>wiki:</b> http://contextgarden.net</p>
