---
title: "librsb-config(1)"
name: "librsb-config"
section: "1"
letter: "l"
url: "/docs/linux/man/1-librsb-config/"
description: "librsb-config – provide configuration information for librsb"
---

<p>librsb-config – provide configuration information for librsb</p> <h2>SYNOPSIS</h2>
<pre><code>librsb-config [OPTION] ...</code></pre><h2>DESCRIPTION</h2>
<p>Known values for OPTION are:</p>
<dl> 
<dt><b>--prefix</b></dt> 
<dd>print librsb prefix</dd> 
<dt><b>--libdir</b></dt> 
<dd>print path to directory containing library</dd> 
<dt><b>--libs</b></dt> 
<dd>print library linking information</dd> 
<dt><b>--extra_libs</b></dt> 
<dd>print extra linking information (e.g.: dependency libs)</dd> 
<dt><b>--ccopts</b></dt> 
<dd>print compiler options (no-op)</dd> 
<dt><b>--cc</b></dt> 
<dd>print C compiler</dd> 
<dt><b>--fc</b></dt> 
<dd>print Fortran compiler</dd> 
<dt><b>--cxx</b></dt> 
<dd>print C++ compiler</dd> 
<dt><b>--cppflags</b></dt> 
<dd>print C pre-processor flags (no-op)</dd> 
<dt><b>--cflags</b></dt> 
<dd>print preprocessor flags, I_opts, and compiler options</dd> 
<dt><b>--cxxflags</b></dt> 
<dd>print preprocessor flags, I_opts, and C++ compiler options</dd> 
<dt><b>--fcflags</b></dt> 
<dd>print Fortran compilation and preprocessor flags</dd> 
<dt><b>--I_opts</b></dt> 
<dd>print &quot;-I&quot; include options</dd> 
<dt><b>--L_opts</b></dt> 
<dd>print linker &quot;-L&quot; flags for dynamic linking</dd> 
<dt><b>--R_opts</b></dt> 
<dd>print dynamic linker &quot;-R&quot; or &quot;-rpath&quot; flags</dd> 
<dt><b>--ldopts</b></dt> 
<dd>print linker options (no-op)</dd> 
<dt><b>--link</b></dt> 
<dd>print suggested linker command</dd> 
<dt><b>--ldflags</b></dt> 
<dd>print linker flags (ldopts, L_opts, R_opts, and libs)</dd> 
<dt><b>--fclibs</b></dt> 
<dd>print build-time detected fortran libs</dd> 
<dt><b>--static</b></dt> 
<dd>revise subsequent outputs for static linking</dd> 
<dt><b>--help</b></dt> 
<dd>print this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>print version information</dd>
</dl>
