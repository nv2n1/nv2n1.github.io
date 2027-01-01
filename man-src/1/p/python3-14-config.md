---
title: "python3.14-config(1)"
name: "python3-14-config"
section: "1"
letter: "p"
url: "/docs/linux/man/1-python3-14-config/"
description: "python-config – output build options for python C/C++ extensions or embedding"
---

<p>python-config – output build options for python C/C++ extensions or embedding</p> <h2>SYNOPSIS</h2>
<pre><code>python-config [ --prefix ] [ --exec-prefix ] [ --includes ] [ --libs ] [ --cflags ] [ --ldflags ] [ --extension-suffix ] [ --abiflags ] [ --help ]</code></pre><h2>DESCRIPTION</h2>
<p><b>python-config</b> helps compiling and linking programs, which embed the Python interpreter, or extension modules that can be loaded dynamically (at run time) into the interpreter.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--abiflags</b></dt> 
<dd>print the the ABI flags as specified by PEP 3149.</dd> 
<dt><b>--cflags</b></dt> 
<dd>print the C compiler flags.</dd> 
<dt><b>--ldflags</b></dt> 
<dd>print the flags that should be passed to the linker.</dd> 
<dt><b>--includes</b></dt> 
<dd>similar to <i>--cflags</i> but only with -I options (path to python header files).</dd> 
<dt><b>--libs</b></dt> 
<dd>similar to <i>--ldflags</i> but only with -l options (used libraries).</dd> 
<dt><b>--prefix</b></dt> 
<dd>prints the prefix (base directory) under which python can be found.</dd> 
<dt><b>--exec-prefix</b></dt> 
<dd>print the prefix used for executable program directories (such as bin, sbin, etc).</dd> 
<dt><b>--extension-suffix</b></dt> 
<dd>print the extension suffix used for binary extensions.</dd> 
<dt><b>--help</b></dt> 
<dd>print the usage message.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To build the singe-file c program <i>prog</i> against the python library, use</p>

<p>gcc $(python-config --cflags --ldflags) progr.cpp -o progr.cpp</p>
<p>The same in a makefile:</p>

<p>CFLAGS+=$(shell python-config --cflags)</p>
<p>LDFLAGS+=$(shell python-config --ldflags)</p>
<p>all: progr</p>
<p>To build a dynamically loadable python module, use</p>

<p>gcc $(python-config --cflags --ldflags) -shared -fPIC progr.cpp -o progr.so</p>
 <h2>SEE ALSO</h2>
<p>python (1) <br/> http://docs.python.org/extending/extending.html <br/> /usr/share/doc/python/faq/extending.html</p>
 <h2>AUTHORS</h2>
<p>This manual page was written by Johann Felix Soden &lt;johfel@gmx.de&gt; for the Debian project (and may be used by others).</p>
