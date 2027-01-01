---
title: "jake(1)"
name: "jake"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jake/"
description: "jake – JavaScript build tool for Node.js"
---

<p>jake – JavaScript build tool for Node.js</p> <h2>DESCRIPTION</h2>
<p>Jake JavaScript build tool</p>
<p>If no flags are given, Jake looks for a Jakefile or Jakefile.js in the current directory.</p>
<p>{Usage}: jake [options ...] [env variables ...] target</p> <h3>{Options}:</h3>
<dl> 
<dt><b>-f</b>, <b>--jakefile</b> FILE</dt> 
<dd>Use FILE as the Jakefile.</dd> 
<dt><b>-C</b>, <b>--directory</b> DIRECTORY</dt> 
<dd>Change to DIRECTORY before running tasks.</dd> 
<dt><b>-B</b>, <b>--always-make</b></dt> 
<dd>Unconditionally make all targets.</dd> 
<dt><b>-T</b>/-ls, <b>--tasks</b></dt> 
<dd>Display the tasks (matching optional PATTERN) with descriptions, then exit.</dd> 
<dt><b>-J</b>, <b>--jakelibdir</b> JAKELIBDIR</dt> 
<dd>Auto-import any .jake files in JAKELIBDIR. (default is \'jakelib\')</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this help message.</dd> 
<dt><b>-V</b>/-v, <b>--version</b></dt> 
<dd>Display the Jake version.</dd> 
<dt><b>-ar</b>, <b>--allow-rejection</b></dt> 
<dd>Keep running even after unhandled promise rejection</dd>
</dl>
