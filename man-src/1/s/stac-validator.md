---
title: "stac-validator(1)"
name: "stac-validator"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stac-validator/"
description: "stac-validator – Validate STAC files"
---

<p>stac-validator – Validate STAC files</p> <h2>SYNOPSIS</h2>
<pre><code>stac-validator [OPTIONS] STAC_FILE</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--core</b></dt> 
<dd>Validate core stac object only without extensions.</dd> 
<dt><b>--extensions</b></dt> 
<dd>Validate extensions only.</dd> 
<dt><b>--links</b></dt> 
<dd>Additionally validate links. Only works with default mode.</dd> 
<dt><b>--assets</b></dt> 
<dd>Additionally validate assets. Only works with default mode.</dd> 
<dt><b>-c</b>, <b>--custom</b> TEXT</dt> 
<dd>Validate against a custom schema (local filepath or remote schema).</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>Recursively validate all related stac objects.</dd> 
<dt><b>-m</b>, <b>--max-depth</b> INTEGER</dt> 
<dd>Maximum depth to traverse when recursing. Omit this argument to get full recursion. Ignored if `recursive == False`.</dd> 
<dt><b>--item-collection</b></dt> 
<dd>Validate item collection response. Can be combined with <b>--pages</b>. Defaults to one page.</dd> 
<dt><b>-p</b>, <b>--pages</b> INTEGER</dt> 
<dd>Maximum number of pages to validate via <b>--itemcollection</b>. Defaults to one page.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enables verbose output for recursive mode.</dd> 
<dt><b>--no_output</b></dt> 
<dd>Do not print output to console.</dd> 
<dt><b>--log_file</b> TEXT</dt> 
<dd>Save full recursive output to log file (local filepath).</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Show this message and exit.</dd>
</dl>
