---
title: "h4redeploy(1)"
name: "h4redeploy"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h4redeploy/"
description: "h4redeploy – updates paths in h4cc/h4fc"
---

<p>h4redeploy – updates paths in h4cc/h4fc</p> <h2>SYNOPSIS</h2>
<pre><code>h4redeploy
[OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>h4redeploy</b> updates paths in <b>h4cc</b>/<b>h4fc</b> after the HDF4 pre-compiled binaries have been installed in a new location.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information</dd> 
<dt><b>-echo</b></dt> 
<dd>Show all the shell commands executed</dd> 
<dt><b>-force</b></dt> 
<dd>No prompt, just do it</dd> 
<dt><b>-prefix</b>=<i>DIR</i></dt> 
<dd>Prefix directory to find HDF4 <i>lib/</i> and <i>include/</i> subdirectories [default: current directory]</dd> 
<dt><b>-tool</b>=<i>TOOL</i></dt> 
<dd>Tool to update. <i>TOOL</i> must be in the current directory and writable. [default: h4cc h4fc]</dd> 
<dt><b>-show</b></dt> 
<dd>Show the commands without executing them</dd>
</dl>
