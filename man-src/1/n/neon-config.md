---

title: "neon-config(1)"
name: "neon-config"
section: "1"
letter: "n"
url: "/docs/linux/man/1-neon-config/"
description: "neon-config – script providing information about installed copy of neon library"
---

<p>neon-config – script providing information about installed copy of neon library</p> <h2>SYNOPSIS</h2>
<pre><code>neon-config [--prefix] [[--cflags] | [--libs] | [--la-file] | [--support feature] | [--help] | [--version]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>neon-config</b> script provides information about an installed copy of the neon library. The <b>--cflags</b> and <b>--libs</b> options instruct how to compile and link an application against the library; the <b>--version</b> and <b>--support</b> options can help determine whether the library meets the applications requirements.</p> <h2>OPTIONS</h2>
<p><b>--cflags</b></p>
<p>Print the flags which should be passed to the C compiler when compiling object files, when the object files use neon header files.</p>
<p><b>--libs</b></p>
<p>Print the flags which should be passed to the linker when linking an application which uses the neon library</p>
<p><b>--la-file</b></p>
<p>Print the location of the libtool library script, libneon.la, which can be used to link against neon by applications using libtool.</p>
<p><b>--version</b></p>
<p>Print the version of the library</p>
<p><b>--prefix</b> <i>dir</i></p>
<p>If <i>dir</i> is given; relocate output of <b>--cflags</b> and <b>--libs</b> as if neon was installed in given prefix directory. Otherwise, print the installation prefix of the library.</p>
<p><b>--support</b> <i>feature</i></p>
<p>The script exits with success if <i>feature</i> is supported by the library.</p>
<p><b>--help</b></p>
<p>Print help message; includes list of known features and whether they are supported or not.</p> <h2>EXAMPLE</h2>
<p>Below is a Makefile fragment which could be used to build an application against an installed neon library, when the <b>neon-config</b> script can be found in <b>$PATH</b>.</p>
 <pre>CFLAGS = `neon-config --cflags`
LIBS = `neon-config --libs`
OBJECTS = myapp.o
TARGET = myapp
$(TARGET): $(OBJECTS)
	$(CC) $(LDFLAGS) -o $(TARGET) $(OBJECTS) $(LIBS)
myapp.o: myapp.c
	$(CC) $(CFLAGS) -c myapp.c -o myapp.o</pre>
