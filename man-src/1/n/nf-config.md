---
title: "nf-config(1)"
name: "nf-config"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nf-config/"
description: "nf-config – query netCDF Fortran build options"
---

<p>nf-config – query netCDF Fortran build options</p> <h2>SYNOPSIS</h2>
<pre><code>nf-config
[--libs] [--cflags] [--cxxflags] [--defines] [--includes] [--version]</code></pre><h2>DESCRIPTION</h2>
<p><b>nf-config</b> allows querying the options used to build the netCDF Fortran library.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--all</b></dt> 
<dd>Display all options</dd> 
<dt><b>--cc</b></dt> 
<dd>C compiler</dd> 
<dt><b>--fc</b></dt> 
<dd>Fortran compiler</dd> 
<dt><b>--cflags</b></dt> 
<dd>Pre-processor and compiler flags</dd> 
<dt><b>--fflags</b></dt> 
<dd>Flags needed to compile a Fortran program</dd> 
<dt><b>--has-dap</b></dt> 
<dd>Whether OPeNDAP is enabled in this build</dd> 
<dt><b>--has-nc2</b></dt> 
<dd>Whether NetCDF-2 API is enabled</dd> 
<dt><b>--has-nc4</b></dt> 
<dd>Whether NetCDF-4/HDF-5 is enabled in this build</dd> 
<dt><b>--has-f90</b></dt> 
<dd>Whether Fortran 90 API is enabled in this build</dd> 
<dt><b>--has-f03</b></dt> 
<dd>Whether Fortran 2003 API is enabled in this build</dd> 
<dt><b>--flibs</b></dt> 
<dd>Libraries needed to link a Fortran program</dd> 
<dt><b>--prefix</b></dt> 
<dd>Install prefix</dd> 
<dt><b>--includedir</b></dt> 
<dd>Include directory</dd> 
<dt><b>--version</b></dt> 
<dd>Library version</dd>
</dl>
