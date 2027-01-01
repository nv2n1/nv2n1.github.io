---

title: "mm-config(1)"
name: "mm-config"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mm-config/"
description: "mm-config – OSSP mm library configuration/build utility"
---

<p><b>mm-config</b> - OSSP mm library configuration/build utility</p> <h2>VERSION</h2>
<p>OSSP mm 1.4.1 (10-Aug-2006)</p> <h2>SYNOPSIS</h2>
<pre><code>mm-config [--help] [--version] [--cflags] [--ldflags] [--libs]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mm-config</b> program is a little helper utility for easy configuring and building applications based on the <i><a href="/docs/linux/man/3-mm/">mm</a></i>(3) library. It can be used to query the C compiler and linker flags which are required to correctly compile and link the application against the <i><a href="/docs/linux/man/3-mm/">mm</a></i>(3) library.</p> <h2>OPTIONS</h2>
<p><b>mm-config</b> accepts the following options:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Prints the short usage information.</dd> 
<dt><b>--version</b></dt> 
<dd>Prints the version number and date of the installed <i><a href="/docs/linux/man/3-mm/">mm</a></i>(3) library.</dd> 
<dt><b>--cflags</b></dt> 
<dd>Prints the C compiler flags which are needed to compile the <i><a href="/docs/linux/man/3-mm/">mm</a></i>(3)-based application. The output is usually added to the &quot;CFLAGS&quot; variable of the applications &quot;Makefile&quot;.</dd> 
<dt><b>--ldflags</b></dt> 
<dd>Prints the linker flags (&quot;-L&quot;) which are needed to link the application with the <i><a href="/docs/linux/man/3-mm/">mm</a></i>(3) library. The output is usually added to the &quot;LDFLAGS&quot; variable of the applications &quot;Makefile&quot;.</dd> 
<dt><b>--libs</b></dt> 
<dd>Prints the library flags (&quot;-l&quot;) which are needed to link the application with the <i><a href="/docs/linux/man/3-mm/">mm</a></i>(3) library. The output is usually added to the &quot;LIBS&quot; variable of the applications &quot;Makefile&quot;.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> CC=cc
 CFLAGS=-O `mm-config --cflags`
 LDFLAGS=`mm-config --ldflags`
 LIBS=-lm `mm-config --libs`
</pre>

<pre> all: foo
 foo: foo.o
     $(CC) $(LDFLAGS) -o foo foo.o $(LIBS)
 foo.o: foo.c
     $(CC) $(CFLAGS) -c foo.c
</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-mm/">mm</a></i>(3).</p> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre>
