---
title: "hugin_executor(1)"
name: "hugin_executor"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hugin_executor/"
description: "hugin_executor – stitch a hugin project"
---

<p>hugin_executor – stitch a hugin project</p> <h2>SYNOPSIS</h2>
<pre><code>hugin_executor [-h] [-a] [-s] [-t &lt;num&gt;] [-p &lt;str&gt;] [-d] input.pto</code></pre><h2>DESCRIPTION</h2>
<p><b>hugin_executor</b> is a command line tool, useful for stitching projects in shell scripts</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Shows help message</dd> 
<dt><b>-a, --assistant</b></dt> 
<dd>Execute assistant</dd> 
<dt><b>-s, --stitching</b></dt> 
<dd>Execute stitching with given project</dd> 
<dt><b>-t, --threads=num</b></dt> 
<dd>Number of used threads</dd> 
<dt><b>-p, --prefix=str</b></dt> 
<dd>Prefix used for stitching. When no prefix is specified it will use the output prefix found in the Hugin Preferences dialog. The default value for the output prefix is the filename (inclusive path) of the project file.</dd> 
<dt><b>-u, --user-defined-output=str</b></dt> 
<dd>Use user defined commands in given file</dd> 
<dt><b>-d, --dry-run</b></dt> 
<dd>Only print commands</dd>
</dl> <h2>AUTHORS</h2>
<p>Thomas Modes</p>
