---
title: "gendef(1)"
name: "gendef"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gendef/"
description: "gendef – DLL export extractor"
---

<p>gendef – DLL export extractor</p> <h2>SYNOPSIS</h2>
<pre><code>gendef [options] &lt;DLL&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>gendef</b> dumps DLL export information from 32- and 64-bit Windows executables (respectively PE32 and PE32+ executables).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-</b></dt> 
<dd>Dump to stdout</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Briefly describe the syntax and options.</dd> 
<dt><b>-a</b>, <b>--assume-stdcall</b></dt> 
<dd>Assume functions with ambiguous calling conventions use stdcall.</dd> 
<dt><b>-I</b>, <b>--include-def-path</b> &lt;<b><i>path</i></b>&gt;</dt> 
<dd>Add additional search paths in which to look for hint .def files.</dd> 
<dt><b>-f</b>, <b>--no-forward-output</b></dt> 
<dd>Don't output forwarders.</dd>
</dl> <h2>OUTPUT</h2>
<p>By default <b>gendef</b> writes the DLL export information to a file named after the DLL, replacing .dll with .def.</p> <h2>KNOWN ISSUES</h2>
<p>For 32-bit DLLs, <b>gendef</b> cannot detect if a function with no return value (void) exported by a DLL uses stdcall or cdecl. Two workarounds are available: either use the &quot;<i>-a</i>&quot; option to force stdcall calling conventions, or generate .def files for any DLLs the DLL you're interested in depends upon. <b>gendef</b> will read other .def files found in the working directory to determine the calling convention in use.</p>
<p>64-bit DLLs are not affected, since they only use a single calling convention.</p> <h2>SEE ALSO</h2>
<p><b>genidl</b>(1)</p> <h2>AUTHORS</h2>
<p><b>gendef</b> was written by Kai Tietz and Jonathan Yong of the MinGW-w64 project.</p>
<p>This manual page was written by Stephen Kitt &lt;steve@sk2.org&gt;, based on information provided with the program and in the project's wiki, for the Debian GNU/Linux system (but may be used by others).</p>
