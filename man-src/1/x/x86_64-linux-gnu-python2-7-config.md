---
title: "x86_64-linux-gnu-python2-7-config(1)"
name: "x86_64-linux-gnu-python2-7-config"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x86_64-linux-gnu-python2-7-config/"
description: "python-config – output build options for python C/C++ extensions or embedding"
---

<p>python-config &#8211; output build options for python C/C++ extensions or embedding </p>
<h2>Synopsis</h2>
<p><code>python-config</code> [ <code>--prefix</code> ] [ <code>--exec-prefix</code> ] [ <code>--includes</code> ] [ <code>--libs</code> ] [ <code>--cflags</code> ] [ <code>--ldflags</code> ] [ <code>--extension-suffix</code> ] [ <code>--configdir</code> ] [ <code>--help</code> ]</p>
<h2>Description</h2>
<p><code>python-config</code> helps compiling and linking programs, which embed the Python interpreter, or extension modules that can be loaded dynamically (at run time) into the interpreter.</p>
<h2>Options</h2>
<dl COMPACT>
<dt><code>--cflags</code></dt>
<dd>print the C compiler flags.</dd>
<dt><code>--ldflags</code></dt>
<dd>print the flags that should be passed to the linker.</dd>
<dt><code>--includes</code></dt>
<dd>similar to <i>&#8211;cflags</i> but only with -I options (path to python header files).</dd>
<dt><code>--libs</code></dt>
<dd>similar to <i>&#8211;ldflags</i> but only with -l options (used libraries).</dd>
<dt><code>--prefix</code></dt>
<dd>prints the prefix (base directory) under which python can be found.</dd>
<dt><code>--exec-prefix</code></dt>
<dd>print the prefix used for executable program directories (such as bin, sbin, etc).</dd>
<dt><code>--extension-suffix</code></dt>
<dd>print suffix used for extension modules (including the _d modified for debug builds).</dd>
<dt><code>--configdir</code></dt>
<dd>prints the path to the configuration directory under which the Makefile, etc. can be found).</dd>
<dt><code>--help</code></dt>
<dd>print the usage message.</dd></dl>
<h2>Examples</h2>
<p>To build the singe-file c program <i>prog</i> against the python library, use </p>
<dl COMPACT>
<dd>gcc $(python-config &#8211;cflags &#8211;ldflags) progr.cpp -o progr.cpp</dd></dl>
<p> The same in a makefile: </p>
<dl COMPACT>
<dd>CFLAGS+=$(shell python-config &#8211;cflags)</dd></dl>
<dl COMPACT>
<dd>LDFLAGS+=$(shell python-config &#8211;ldflags)</dd></dl>
<dl COMPACT>
<dd>all: progr</dd></dl>
<p> To build a dynamically loadable python module, use </p>
<dl COMPACT>
<dd>gcc $(python-config &#8211;cflags &#8211;ldflags) -shared -fPIC progr.cpp -o progr.so</dd></dl>
<h2>See Also</h2>
<p>python (1)<br/>
 <a rel="nofollow" href="http://docs.python.org/extending/extending.html">http://docs.python.org/extending/extending.html</a><br/>
 /usr/share/doc/python/faq/extending.html </p>
<h2>Authors</h2>
<p>This manual page was written by Johann Felix Soden &lt;johfel [at] gmx.de&gt; for the Debian project (and may be used by others).</p>
