---

title: "rasqal-config(1)"
name: "rasqal-config"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rasqal-config/"
description: "rasqal-config – script to get information about the installed version of the RDF query library"
---

<p>rasqal-config – script to get information about the installed version of the RDF query library</p> <h2>SYNOPSIS</h2>
<pre><code>rasqal-config [--prefix[=DIR]] [--libs] [--libtool-libs] [--cflags] [--version] [--version-decimal] [--help]</code></pre><h2>DESCRIPTION</h2>
<p><i>rasqal-config</i> is a tool that is used to determine the compile and linker flags that should be used to compile and link programs that use the Rasqal RDF query library.</p> <h2>OPTIONS</h2>
<p><i>rasqal-config</i> accepts the following options:</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the currently installed version of rasqal on the standard output.</dd> 
<dt><b>--version-decimal</b></dt> 
<dd>Print the currently installed version of rasqal as a decimal integer.</dd> 
<dt><b>--libs</b></dt> 
<dd>Print the linker flags that are necessary to link a program with Rasqal.</dd> 
<dt><b>--libtool-libs</b></dt> 
<dd>Print the path to the libtool file for rasqal.</dd> 
<dt><b>--cflags</b></dt> 
<dd>Print the compiler flags that are necessary to compile a program with the RDF query language.</dd> 
<dt><b>--prefix=PREFIX</b></dt> 
<dd>If specified, use PREFIX instead of the installation prefix that Rasqal was built with when computing the output for the --cflags and --libs options. This option must be specified before any --libs or --cflags options.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-librasqal/">librasqal</a>(3)</b></p> <h2>AUTHOR</h2>
<p>Dave Beckett - <a href="http://www.dajobe.org/">http://www.dajobe.org/</a></p>
