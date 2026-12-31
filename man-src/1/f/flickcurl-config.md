---

title: "flickcurl-config(1)"
name: "flickcurl-config"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flickcurl-config/"
description: "flickcurl-config – script to get information about the installed version of flickcurl"
---

<p>flickcurl-config – script to get information about the installed version of flickcurl</p> <h2>SYNOPSIS</h2>
<pre><code>flickcurl-config [ OPTION ]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>This program is <b>DEPRECATED</b> and <a href="/docs/linux/man/1-pkg-config/">pkg-config</a>(1) should be used to get flickcurl library parameters and dependencies. The compiling and linking flags are likely to not work since they do not import dependendent libraries (such as Raptor).</dd>
</dl>
<p>Known values for OPTION are:</p>
<dl> 
<dt><b>--prefix</b></dt> 
<dd>Get the flickcurl installation prefix.</dd> 
<dt><b>--libs</b></dt> 
<dd>Print library linking information.</dd> 
<dt><b>--private-libs</b></dt> 
<dd>Print library private/static linking information.</dd> 
<dt><b>--cflags</b></dt> 
<dd>Print pre-processor and compiler flags</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information</dd> 
<dt><b>--version-decimal</b></dt> 
<dd>Output version as a decimal integer.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Kumar Appaiah &lt;akumar@ee.iitm.ac.in&gt;, for the Debian project (but may be used by others).</p>
