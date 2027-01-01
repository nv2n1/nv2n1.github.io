---
title: "apr-1-config(1)"
name: "apr-1-config"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apr-1-config/"
description: "apr-1-config – Return metainformation about apr library"
---

<p>apr-1-config – Return metainformation about apr library</p> <h2>SYNOPSIS</h2>
<pre><code>apr-1-config [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>apr-1-config</i> program is used to retrieve information about the <i>apr</i> library in the system. It is typically used to compile and link against the library.</p>
<p>When linking with libtool, an application should do something like:</p>
<dl> 
 
<dd>APR_LIBS=&quot;`apr-1-config <b>--link-libtool</b> <b>--libs</b>`&quot;</dd>
</dl>
<p>or when linking directly:</p>
<dl> 
 
<dd>APR_LIBS=&quot;`apr-1-config <b>--link-ld</b> <b>--libs</b>`&quot;</dd>
</dl>
<p>An application should use the results of <b>--cflags</b>, <b>--cppflags</b>, <b>--includes</b>, and <b>--ldflags</b> in their build process.</p> <h2>OPTIONS</h2>
<p>Known values for OPTION are:</p>
<dl> 
<dt><b>--prefix</b>[=<i>DIR</i>]</dt> 
<dd>change prefix to DIR</dd> 
<dt><b>--bindir</b></dt> 
<dd>print location where binaries are installed</dd> 
<dt><b>--includedir</b></dt> 
<dd>print location where headers are installed</dd> 
<dt><b>--cc</b></dt> 
<dd>print C compiler name</dd> 
<dt><b>--cpp</b></dt> 
<dd>print C preprocessor name and any required options</dd> 
<dt><b>--cflags</b></dt> 
<dd>print C compiler flags</dd> 
<dt><b>--cppflags</b></dt> 
<dd>print C preprocessor flags</dd> 
<dt><b>--includes</b></dt> 
<dd>print include information</dd> 
<dt><b>--ldflags</b></dt> 
<dd>print linker flags</dd> 
<dt><b>--libs</b></dt> 
<dd>print additional libraries to link against</dd> 
<dt><b>--srcdir</b></dt> 
<dd>print APR source directory</dd>
</dl>
<p><b>--installbuilddir</b> print APR build helper directory</p>
<dl> 
<dt><b>--link-ld</b></dt> 
<dd>print link switch(es) for linking to APR</dd> 
<dt><b>--link-libtool</b></dt> 
<dd>print the libtool inputs for linking to APR</dd> 
<dt><b>--shlib-path-var</b></dt> 
<dd>print the name of the shared library path env var</dd> 
<dt><b>--apr-la-file</b></dt> 
<dd>print the path to the .la file, if available</dd> 
<dt><b>--apr-so-ext</b></dt> 
<dd>print the extensions of shared objects on this platform</dd> 
<dt><b>--apr-lib-target</b></dt> 
<dd>print the libtool target information</dd> 
<dt><b>--apr-libtool</b></dt> 
<dd>print the path to APR's libtool</dd> 
<dt><b>--version</b></dt> 
<dd>print the APR's version as a dotted triple</dd> 
<dt><b>--help</b></dt> 
<dd>print the help</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Vincent Danjean &lt;Vincent.Danjean@ens-lyon.org&gt; for the Debian project (but may be used by others).</p>
