---
title: "cygdb3(1)"
name: "cygdb3"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cygdb3/"
description: "cygdb – run compiled Cython code under the GNU debugger"
---

<p>cygdb – run compiled Cython code under the GNU debugger</p> <h2>DESCRIPTION</h2>
<p>usage: cygdb [-h] [--build-dir BUILD_DIR] [--gdb-executable GDB] [--verbose]</p>
<dl> 
 
<dd>[--skip-interpreter] [gdb_argv ...]</dd>
</dl>
<p>Cython debugger</p> <h3>positional arguments:</h3>
<dl> 
<dt>gdb_argv</dt> 
<dd>Arguments to forward to gdb; specified after <b>--</b></dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--build-dir</b> BUILD_DIR</dt> 
<dd>Directory containing cython_build/ files</dd> 
<dt><b>--gdb-executable</b> GDB</dt> 
<dd>gdb executable to use [default: gdb]</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>Verbose mode. Multiple <b>-v</b> options increase the verbosity</dd> 
<dt><b>--skip-interpreter</b></dt> 
<dd>Do not automatically point GDB to the same interpreter used to generate debugging information</dd>
</dl>
