---

title: "pcre2-config(1)"
name: "pcre2-config"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcre2-config/"
description: "pcre2-config – program to return PCRE2 configuration"
---

<p>pcre2-config – program to return PCRE2 configuration</p> <h2>SYNOPSIS</h2>
<pre><code>pcre2-config [--prefix] [--exec-prefix] [--version]
             [--libs8] [--libs16] [--libs32] [--libs-posix]
             [--cflags] [--cflags-posix]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcre2-config</b> returns the configuration of the installed PCRE2 libraries and the options required to compile a program to use them. Some of the options apply only to the 8-bit, or 16-bit, or 32-bit libraries, respectively, and are not available for libraries that have not been built. If an unavailable option is encountered, the &quot;usage&quot; information is output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--prefix</b></dt> 
<dd>Writes the directory prefix used in the PCRE2 installation for architecture independent files (<i>/usr</i> on many systems, <i>/usr/local</i> on some systems) to the standard output.</dd> 
<dt><b>--exec-prefix</b></dt> 
<dd>Writes the directory prefix used in the PCRE2 installation for architecture dependent files (normally the same as <b>--prefix</b>) to the standard output.</dd> 
<dt><b>--version</b></dt> 
<dd>Writes the version number of the installed PCRE2 libraries to the standard output.</dd> 
<dt><b>--libs8</b></dt> 
<dd>Writes to the standard output the command line options required to link with the 8-bit PCRE2 library (<b>-lpcre2-8</b> on many systems).</dd> 
<dt><b>--libs16</b></dt> 
<dd>Writes to the standard output the command line options required to link with the 16-bit PCRE2 library (<b>-lpcre2-16</b> on many systems).</dd> 
<dt><b>--libs32</b></dt> 
<dd>Writes to the standard output the command line options required to link with the 32-bit PCRE2 library (<b>-lpcre2-32</b> on many systems).</dd> 
<dt><b>--libs-posix</b></dt> 
<dd>Writes to the standard output the command line options required to link with PCRE2's POSIX API wrapper library (<b>-lpcre2-posix</b> <b>-lpcre2-8</b> on many systems).</dd> 
<dt><b>--cflags</b></dt> 
<dd>Writes to the standard output the command line options required to compile files that use PCRE2 (this may include some <b>-I</b> options, but is blank on many systems).</dd> 
<dt><b>--cflags-posix</b></dt> 
<dd>Writes to the standard output the command line options required to compile files that use PCRE2's POSIX API wrapper library (this may include some <b>-I</b> options, but is blank on many systems).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pcre2/">pcre2</a>(3)</b></p> <h2>AUTHOR</h2>
<p>This manual page was originally written by Mark Baker for the Debian GNU/Linux system. It has been subsequently revised as a generic PCRE2 man page.</p> <h2>REVISION</h2>
<pre>Last updated: 28 September 2014</pre>
