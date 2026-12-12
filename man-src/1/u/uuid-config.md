---

title: "uuid-config(1)"
name: "uuid-config"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uuid-config/"
description: "uuid-config – OSSP uuid API build utility"
---

<p> <code>uuid-config</code> &#8211; <code>OSSP</code><code> uuid </code><code>API</code><code> build utility</code> </p>
<h2>VERSION</h2>
<p> OSSP uuid 1.6.2 (04-Jul-2008)</p>
<h2>SYNOPSIS</h2>
<p> <code>uuid-config</code> [<code>--help</code>] [<code>--version</code>] [<code>--all</code>] [<code>--prefix</code>] [<code>--exec-prefix</code>] [<code>--bindir</code>] [<code>--libdir</code>] [<code>--includedir</code>] [<code>--mandir</code>] [<code>--datadir</code>] [<code>--acdir</code>] [<code>--cflags</code>] [<code>--ldflags</code>] [<code>--libs</code>]</p>
<h2>DESCRIPTION</h2>
<p> The <code>uuid-config</code> program is a little helper utility for easy configuring and building applications based on the <i><a href="/docs/linux/man/3-uuid/">uuid</a></i>(3) library. It can be used to query the C compiler and linker flags which are required to correctly compile and link the application against the <i><a href="/docs/linux/man/3-uuid/">uuid</a></i>(3) library.</p>
<h2>OPTIONS</h2>
<p> <code>uuid-config</code> accepts the following options:</p>
<dl>
<dt><code>--help</code></dt>
<dd> Prints the short usage information.</dd>
<dt><code>--version</code></dt>
<dd> Prints the version number and date of the installed <i><a href="/docs/linux/man/3-uuid/">uuid</a></i>(3) library.</dd>
<dt><code>--all</code></dt>
<dd> Forces the output of all flags, that is, including extra flags which are not <code>OSSP</code><code> uuid</code> specific.</dd>
<dt><code>--prefix</code></dt>
<dd> Prints the installation prefix of architecture independent files</dd>
<dt><code>--exec-prefix</code></dt>
<dd> Prints the installation prefix of architecture dependent files.</dd>
<dt><code>--bindir</code></dt>
<dd> Prints the installation directory of binaries.</dd>
<dt><code>--libdir</code></dt>
<dd> Prints the installation directory of libraries.</dd>
<dt><code>--includedir</code></dt>
<dd> Prints the installation directory of include headers.</dd>
<dt><code>--mandir</code></dt>
<dd> Prints the installation directory of manual pages.</dd>
<dt><code>--datadir</code></dt>
<dd> Prints the installation directory of shared data.</dd>
<dt><code>--acdir</code></dt>
<dd> Prints the installation directory of <code>autoconf</code> data.</dd>
<dt><code>--cflags</code></dt>
<dd> Prints the C compiler flags which are needed to compile the <i><a href="/docs/linux/man/3-uuid/">uuid</a></i>(3)-based application. The output is usually added to the <tt> CFLAGS<br/>
 </tt> uuidiable of the applications <tt> Makefile<br/>
 </tt>.</dd>
<dt><code>--ldflags</code></dt>
<dd> Prints the linker flags (<tt> -L<br/>
 </tt>) which are needed to link the application with the <i><a href="/docs/linux/man/3-uuid/">uuid</a></i>(3) library. The output is usually added to the <tt> LDFLAGS<br/>
 </tt> uuidiable of the applications <tt> Makefile<br/>
 </tt>.</dd>
<dt><code>--libs</code></dt>
<dd> Prints the library flags (<tt> -l<br/>
 </tt>) which are needed to link the application with the C <i><a href="/docs/linux/man/3-uuid/">uuid</a></i>(3) library. The output is usually added to the <tt> LIBS<br/>
 </tt> uuidiable of the applications <tt> Makefile<br/>
 </tt>.</dd></dl>
<h2>EXAMPLE</h2>
<pre>
 CC      = cc
 CFLAGS  = -O `uuid-config --cflags`
 LDFLAGS = `uuid-config --ldflags`
 LIBS    = -lm `uuid-config --libs`
 all: foo
 foo: foo.o
     $(CC) $(LDFLAGS) -o foo foo.o $(LIBS)
 foo.o: foo.c
     $(CC) $(CFLAGS) -c foo.c
</pre>
<h2>SEE ALSO</h2>
<p> <i><a href="/docs/linux/man/3-uuid/">uuid</a></i>(3), <i><a href="/docs/linux/man/1-uuid/">uuid</a></i>(1), <i>OSSP::uuid</i>(3). </p>
