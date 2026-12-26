---
title: "rscript(1)"
name: "rscript"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rscript/"
description: "Rscript – front end for scripting with R"
---

<p>Rscript – front end for scripting with R</p> <h2>SYNOPSIS</h2>
<pre><code>Rscript [options] file [args]
Rscript [options] -e expr [-e expr2 ...] [args]</code></pre><h2>DESCRIPTION</h2>
<p>A binary front-end to R, for use in scripting applications.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print usage and exit</dd> 
<dt><b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print information on progress</dd> 
<dt><b>--default-packages</b>=<i>LIST</i></dt> 
<dd>Attach these packages on startup; a comma-separated LIST of package names, or 'NULL'</dd>
</dl> <h3>and options to R (in addition to --no-echo --no-restore), for example:</h3>
<dl> 
<dt><b>--save</b></dt> 
<dd>Do save workspace at the end of the session</dd> 
<dt><b>--no-environ</b></dt> 
<dd>Don't read the site and user environment files</dd> 
<dt><b>--no-site-file</b></dt> 
<dd>Don't read the site-wide Rprofile</dd> 
<dt><b>--no-init-file</b></dt> 
<dd>Don't read the user R profile</dd> 
<dt><b>--restore</b></dt> 
<dd>Do restore previously saved objects at startup</dd> 
<dt><b>--vanilla</b></dt> 
<dd>Combine <b>--no-save</b>, <b>--no-restore</b>, <b>--no-site-file</b>, <b>--no-init-file</b> and <b>--no-environ</b></dd>
</dl>
<p>Expressions (one or more '-e &lt;expr&gt;') may be used *instead* of 'file'. Any additional 'args' can be accessed from R via 'commandArgs(TRUE)'. See also ?Rscript from within R.</p>
