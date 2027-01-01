---

title: "uuid-config(1)"
name: "uuid-config"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uuid-config/"
description: "uuid-config – OSSP uuid API build utility"
---

<p><code>uuid-config</code> – OSSP uuid API build utility</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>uuid-config</code></td> <td>[<code>--help</code>] [<code>--version</code>] [<code>--prefix</code>] [<code>--exec-prefix</code>] [<code>--bindir</code>] [<code>--libdir</code>] [<code>--includedir</code>] [<code>--mandir</code>] [<code>--datadir</code>] [<code>--acdir</code>] [<code>--cflags</code>] [<code>--ldflags</code>] [<code>--libs</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>uuid-config</code> program is a little helper utility for easy configuring and building of applications based on the <a href="/docs/linux/man/3-uuid/">uuid</a>(3) library. It can be used to query the C compiler and linker flags which are required to correctly compile and link the application against the <a href="/docs/linux/man/3-uuid/">uuid</a>(3) library.</p>
<p>OSSP uuid also ships <a href="/docs/linux/man/1-pkg-config/">pkg-config</a>(1) definition (as ossp-uuid.pc). Use that instead.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>--help</code></dt> 
<dd>Prints the short usage information.</dd> 
<dt><code>--version</code></dt> 
<dd>Prints the version number and date of the installed <a href="/docs/linux/man/3-uuid/">uuid</a>(3) library.</dd> 
<dt><code>--prefix</code></dt> 
<dd>Prints the installation prefix of architecture independent files</dd> 
<dt><code>--exec-prefix</code></dt> 
<dd>Prints the installation prefix of architecture dependent files.</dd> 
<dt><code>--bindir</code></dt> 
<dd>Prints the installation directory of binaries.</dd> 
<dt><code>--libdir</code></dt> 
<dd>Prints the installation directory of libraries.</dd> 
<dt><code>--includedir</code></dt> 
<dd>Prints the installation directory of include headers.</dd> 
<dt><code>--mandir</code></dt> 
<dd>Prints the installation directory of manual pages.</dd> 
<dt><code>--datadir</code></dt> 
<dd>Prints the installation directory of shared data.</dd> 
<dt><code>--acdir</code></dt> 
<dd>Prints the installation directory of <code>autoconf</code> data.</dd> 
<dt><code>--cflags</code></dt> 
<dd>Prints the C compiler flags which are needed to compile the <a href="/docs/linux/man/3-uuid/">uuid</a>(3)-based application. The output is usually added to the <code>CFLAGS</code> uuidiable of the applications Makefile.</dd> 
<dt><code>-ldflags</code></dt> 
<dd>Prints the linker flags (<code>-L</code>) which are needed to link the application with the <a href="/docs/linux/man/3-uuid/">uuid</a>(3) library. The output is usually added to the <code>LDFLAGS</code> uuidiable of the applications Makefile.</dd> 
<dt><code>-libs</code></dt> 
<dd>Prints the library flags (<code>-l</code>) which are needed to link the application with the C <a href="/docs/linux/man/3-uuid/">uuid</a>(3) library. The output is usually added to the <code>LIBS</code> uuidiable of the applications Makefile.</dd>
</dl> <h2>EXAMPLES</h2> <pre>CC      = cc
CFLAGS  = -O `uuid-config --cflags`
LDFLAGS = `uuid-config --ldflags`
LIBS    = -lm `uuid-config --libs`

all: foo
foo: foo.o
	$(CC) $(LDFLAGS) -o foo foo.o $(LIBS)
foo.o: foo.c
	$(CC) $(CFLAGS) -c foo.c</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-uuid/">uuid</a>(1), <a href="/docs/linux/man/3-uuid/">uuid</a>(3), OSSP::<a href="/docs/linux/man/3-uuid/">uuid</a>(3)</p>
