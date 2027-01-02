---
title: "zimcheck(1)"
name: "zimcheck"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zimcheck/"
description: "zimcheck – a tool to check the quality of a ZIM file"
---

<p>zimcheck – a tool to check the quality of a ZIM file</p> <h2>SYNOPSIS</h2>
<pre><code>kiwix-compile-resources [options] zimfile</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>zimfile</dt> 
<dd>The ZIM file to check</dd> 
<dt><b>-A</b>, <b>--all</b></dt> 
<dd>run all tests. Default if no flags are given</dd> 
<dt><b>-0</b>, <b>--empty</b></dt> 
<dd>Empty content</dd> 
<dt><b>-C</b>, <b>--checksum</b></dt> 
<dd>Internal CheckSum Test</dd> 
<dt><b>-M</b>, <b>--metadata</b></dt> 
<dd>MetaData entries</dd> 
<dt><b>-F</b>, <b>--favicon</b></dt> 
<dd>Favicon</dd> 
<dt><b>-P</b>, <b>--main</b></dt> 
<dd>Main page</dd> 
<dt><b>-R</b>, <b>--redundant</b></dt> 
<dd>Redundant data check</dd> 
<dt><b>-U</b>, <b>--url_internal</b></dt> 
<dd>URL check - Internal URLs</dd> 
<dt><b>-X</b>, <b>--url_external</b></dt> 
<dd>URL check - External URLs</dd> 
<dt><b>-E</b>, <b>--mime</b></dt> 
<dd>MIME checks</dd> 
<dt><b>-D</b>, <b>--details</b></dt> 
<dd>Details of error</dd> 
<dt><b>-B</b>, <b>--progress</b></dt> 
<dd>Print progress report</dd> 
<dt><b>-H</b>, <b>--help</b></dt> 
<dd>Displays Help</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Displays software version</dd>
</dl> <h2>AUTHOR</h2>
<p>Kiran Mathew Koshy</p>
