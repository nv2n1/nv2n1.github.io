---
title: "debugedit(1)"
name: "debugedit"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debugedit/"
description: "debugedit – debug source path manipulation tool"
---

<p>debugedit – debug source path manipulation tool</p> <h2>SYNOPSIS</h2>
<pre><code>debugedit [OPTION...] FILE</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-b</b>, <b>--base-dir</b>=<i>STRING</i></dt> 
<dd>base build directory of objects</dd> 
<dt><b>-d</b>, <b>--dest-dir</b>=<i>STRING</i></dt> 
<dd>directory to rewrite base-dir into</dd> 
<dt><b>-l</b>, <b>--list-file</b>=<i>STRING</i></dt> 
<dd>file where to put list of source and header file names</dd> 
<dt><b>-i</b>, <b>--build-id</b></dt> 
<dd>recompute build ID note and print ID on stdout</dd> 
<dt><b>-s</b>, <b>--build-id-seed</b>=<i>STRING</i></dt> 
<dd>if recomputing the build ID note use this string as hash seed</dd> 
<dt><b>-n</b>, <b>--no-recompute-build-id</b></dt> 
<dd>do not recompute build ID note even when <b>-i</b> or <b>-s</b> are given</dd> 
<dt><b>-p</b>, <b>--preserve-dates</b></dt> 
<dd>Preserve modified/access timestamps</dd>
</dl> <h3>Help options:</h3>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Show this help message</dd> 
<dt><b>-u</b>, <b>--usage</b></dt> 
<dd>Display brief usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show debugedit version</dd>
</dl>
