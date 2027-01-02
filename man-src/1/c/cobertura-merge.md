---
title: "cobertura-merge(1)"
name: "cobertura-merge"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cobertura-merge/"
description: "cobertura-merge – merge multiple data files into a single data file"
---

<p>cobertura-merge – merge multiple data files into a single data file</p> <h2>SYNOPSIS</h2>
<pre><code>cobertura-merge [--datafile file] datafile [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>cobertura-merge</b> can be run after your JUnit tests to merge multiple data files into a single data file.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--datafile file</b> </dt> 
<dd>Specify the name of the file containing metadata about your classes. This is the &quot;destination&quot; file into which the contents of the other data files will be merged. Default value: &quot;./cobertura.ser&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>junit(1), cobertura-instrument(1), cobertura-report(1), cobertura-check(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Miguel Landaeta &lt;miguel@miguel.cc&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the terms of GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
