---
title: "ncinfo(1)"
name: "ncinfo"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncinfo/"
description: "ncinfo – a program to print summary information about a netCDF file"
---

<p>ncinfo – a program to print summary information about a netCDF file</p> <h2>SYNOPSIS</h2>
<pre><code>ncinfo [-h] [-g|--group=grp] [-v|--variable=var] [-d|--dimension=dim] filename</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ncinfo</b> command.</p>
<p><b>ncinfo</b> is a program that prints summary information about a netCDF file</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Shows a summary of the available options.</dd> 
<dt><b>-g grp, --group=grp</b></dt> 
<dd>Prints information for this group. The default group is the root group. Nested groups are specified using posix paths e.g. group1/group2/group3.</dd> 
<dt><b>-v &lt;variable name&gt;, --variable=&lt;variable name&gt;</b></dt> 
<dd>Prints information for this variable.</dd> 
<dt><b>-d &lt;dimension name&gt;, --dimension=&lt;dimension name&gt;</b></dt> 
<dd>Prints information for this dimension.</dd> 
<dt>The filename of the netCDF file must be supplied as the last argument.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>nc3tonc4</b>(1), <b>nc4tonc3</b>(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ross Gammon &lt;rossgammon@mail.dk&gt; based on the options displayed by ncinfo -h.</p>
