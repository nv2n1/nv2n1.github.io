---
title: "h4cc(1)"
name: "h4cc"
section: "1"
letter: "h"
url: "/docs/linux/man/1-h4cc/"
description: "h4cc – compiles an HDF4 C program"
---

<p>h4cc – compiles an HDF4 C program</p> <h2>SYNOPSIS</h2>
<pre><code>h4cc
[OPTIONS] &lt;compile line&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>h4cc</b> compiles an HDF4 C program.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information</dd> 
<dt><b>-echo</b></dt> 
<dd>Show all the shell commands executed</dd> 
<dt><b>-prefix</b>=<i>DIR</i></dt> 
<dd>Prefix directory to find HDF4 <i>lib/</i> and <i>include/</i> subdirectories [default: /usr]</dd> 
<dt><b>-show</b></dt> 
<dd>Show the commands without executing them</dd> 
<dt><b>-shlib</b></dt> 
<dd>Compile with shared HDF4 libraries [default for hdf4 built without static libraries]</dd> 
<dt><b>-noshlib</b></dt> 
<dd>Compile with static HDF4 libraries [default for hdf4 built with static libraries]</dd> 
<dt>&lt;<i>compile line</i>&gt;</dt> 
<dd>the normal compile line options for your compiler. <b>h4cc</b> uses the same compiler you used to compile HDF4. Check with your compiler's man pages for more information on which options are needed.</dd>
</dl>
<p>You can override the compiler, linker, and whether or not to use static or shared libraries to compile your program by setting the following environment variables accordingly:</p>
<dl> 
<dt>HDF4_CC</dt> 
<dd>use a different C compiler</dd> 
<dt>HDF4_CLINKER</dt> 
<dd>use a different linker</dd> 
<dt>HDF4_USE_SHLIB=[yes|no]</dt> 
<dd>use shared or static version of the HDF4 library [default: no]</dd>
</dl>
