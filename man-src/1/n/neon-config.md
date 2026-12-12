---

title: "neon-config(1)"
name: "neon-config"
section: "1"
letter: "n"
url: "/docs/linux/man/1-neon-config/"
description: "neon-config – script providing information about installed copy of neon library"
---

<p> neon-config &#8211; script providing information about installed copy of neon library </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>neon-config</code> [<code>--prefix</code>] [[<code>--cflags</code>] | [<code>--libs</code>] | [<code>--la-file</code>] | [<code>--support</code>&nbsp;<i>feature</i>] | [<code>--help</code>] | [<code>--version</code>]]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>The <code>neon-config</code> script provides information about an installed copy of the neon library. The <code>--cflags</code> and <code>--libs</code> options instruct how to compile and link an application against the library; the <code>--version</code> and <code>--support</code> options can help determine whether the library meets the applications requirements.</dd>
<h2>OPTIONS</h2>
<p> <code>--cflags</code></p>
<dl>
<dd> Print the flags which should be passed to the C compiler when compiling object files, when the object files use neon header files.</dd></dl>
<p> <code>--libs</code></p>
<dl>
<dd> Print the flags which should be passed to the linker when linking an application which uses the neon library</dd></dl>
<p> <code>--la-file</code></p>
<dl>
<dd> Print the location of the libtool library script, libneon.la, which can be used to link against neon by applications using libtool.</dd></dl>
<p> <code>--version</code></p>
<dl>
<dd> Print the version of the library</dd></dl>
<p> <code>--prefix</code> <i>dir</i></p>
<dl>
<dd> If <i>dir</i> is given; relocate output of <code>--cflags</code> and <code>--libs</code> as if neon was installed in given prefix directory. Otherwise, print the installation prefix of the library.</dd></dl>
<p> <code>--support</code> <i>feature</i></p>
<dl>
<dd> The script exits with success if <i>feature</i> is supported by the library.</dd></dl>
<p> <code>--help</code></p>
<dl>
<dd> Print help message; includes list of known features and whether they are supported or not.</dd></dl>
<h2>EXAMPLE</h2>
<p> Below is a Makefile fragment which could be used to build an application against an installed neon library, when the <code>neon-config</code> script can be found in <code>$PATH</code>. </p>
<dl>
<dd>
<pre>
CFLAGS = `neon-config --cflags`
LIBS = `neon-config --libs`
OBJECTS = myapp.o
TARGET = myapp
$(TARGET): $(OBJECTS)
        $(CC) $(LDFLAGS) -o $(TARGET) $(OBJECTS) $(LIBS)
myapp.o: myapp.c
        $(CC) $(CFLAGS) -c myapp.c -o myapp.o
</pre>
</dd></dl>
<h2>AUTHOR</h2>
<p> <code>Joe Orton</code> &lt;neon [at] lists.manyfish.co.uk&gt;</p>
<dl>
<dd> Author.</dd></dl>
<h2>COPYRIGHT</h2>
