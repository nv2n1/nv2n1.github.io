---
title: "cobertura-report(1)"
name: "cobertura-report"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cobertura-report/"
description: "cobertura-report – generate coverage reports"
---

<p>cobertura-report – generate coverage reports</p> <h2>SYNOPSIS</h2>
<pre><code>cobertura-report [--datafile file] --destination dir [--format html|xml] [--encoding encoding] directory [--basedir dir]</code></pre><h2>DESCRIPTION</h2>
<p><b>cobertura-report</b> generates coverage reports from the source code directories and calculates the cyclomatic code complexity of each class. The HTML reports are also made of annotated versions of each source file, showing which lines of code were exercised.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--datafile file</b> </dt> 
<dd>Specify the name of the file containing metadata about your classes. Default value: &quot;./cobertura.ser&quot;.</dd> 
<dt><b>--basedir dir</b> </dt> 
<dd>Specify a directory containing source code. All files listed after this are assumed to be underneath this directory. This should only be used if you want to include only a few specific files underneath a source tree and exclude all other files.  </dd> 
<dt><b>--destination dir</b> </dt> 
<dd>Specify the output directory for the report.</dd> 
<dt><b>--format xml|html</b> </dt> 
<dd>The type of report you want to generate. Default value: html.  </dd> 
<dt><b>--encoding encoding</b> </dt> 
<dd>Specify the encoding used to read the source. See javadocs for java.nio.charset.Charset for more details.</dd>
</dl> <h2>SEE ALSO</h2>
<p>junit(1), cobertura-instrument(1), cobertura-check(1), cobertura-merge(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Miguel Landaeta &lt;miguel@miguel.cc&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the terms of GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
