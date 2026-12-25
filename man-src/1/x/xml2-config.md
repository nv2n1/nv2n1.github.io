---

title: "xml2-config(1)"
name: "xml2-config"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xml2-config/"
description: "xml2-config – script to get information about the installed version of libxml2"
---

<p>xml2-config – script to get information about the installed version of libxml2</p> <h2>SYNOPSIS</h2>
<pre><code>xml2-config [--prefix[=DIR]] [--libs] [--cflags]
    [--version] [--help]</code></pre><h2>DESCRIPTION</h2>
<p><i>xml2-config</i> is a tool that is used to determine the compile and linker flags that should be used to compile and link programs that use <i>libxml2</i>.</p> <h2>OPTIONS</h2>
<p><i>xml2-config</i> accepts the following options:</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the currently installed version of <i>libxml2</i> on the standard output.</dd> 
<dt><b>--libs</b></dt> 
<dd>Print the linker flags that are necessary to link a <i>libxml2</i> program. Add --dynamic after --libs to print only shared library linking information.</dd> 
<dt><b>--cflags</b></dt> 
<dd>Print the compiler flags that are necessary to compile a <i>libxml2</i> program.</dd> 
<dt><b>--prefix=PREFIX</b></dt> 
<dd>If specified, use PREFIX instead of the installation prefix that <i>libxml2</i> was built with when computing the output for the --cflags and --libs options. This option must be specified before any --libs or --cflags options.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Fredrik Hallenberg &lt;hallon@lysator.liu.se&gt;, for the Debian GNU/linux system (but may be used by others).</p>
