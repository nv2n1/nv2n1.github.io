---
title: "cobertura-check(1)"
name: "cobertura-check"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cobertura-check/"
description: "cobertura-check – show which classes do not have adequate test coverage"
---

<p>cobertura-check – show which classes do not have adequate test coverage</p> <h2>SYNOPSIS</h2>
<pre><code>cobertura-check [--branch 0..100] [--datafile file] [--line 0..100] [--regex regex:branchrate:linerate] [--packagebranch 0..100] [--packageline 0..100] [--totalbranch 0..100] [--totalline 0..100]</code></pre><h2>DESCRIPTION</h2>
<p><b>cobertura-check</b> can be run after your JUnit tests to show which classes do not have adequate test coverage.</p>
 <h2>OPTIONS</h2>
<p>If no parameters are specified then all values will be set to 50%.</p>
<dl> 
<dt><b>--branch 0..100</b> </dt> 
<dd>Specify the minimum acceptable branch coverage rate needed by each class. This should be an integer value between 0 and 100. Default value is 0.</dd> 
<dt><b>--datafile file</b> </dt> 
<dd>Specify the name of the file containing metadata about your classes. Default value: &quot;./cobertura.ser&quot;.</dd> 
<dt><b>--line 0..100</b> </dt> 
<dd>Specify the minimum acceptable line coverage rate needed by each class. This should be an integer value between 0 and 100. Default value is 0.</dd> 
<dt><b>--regex regex:branchrate:linerate</b> </dt> 
<dd>For finer grained control, you can optionally specify minimum branch and line coverage rates for individual classes using any number of regular expressions.</dd> 
<dt><b>--packagebranch 0..100</b> </dt> 
<dd>Specify the minimum acceptable average branch coverage rate needed by each package. This should be an integer value between 0 and 100. Default value is 0.</dd> 
<dt><b>--packageline 0..100</b> </dt> 
<dd>Specify the minimum acceptable average line coverage rate needed by each package. This should be an integer value between 0 and 100. Default value is 0.</dd> 
<dt><b>--totalbranch 0..100</b> </dt> 
<dd>Specify the minimum acceptable average branch coverage rate needed by the project as a whole. This should be an integer value between 0 and 100. Default value is 0.</dd> 
<dt><b>--totalline 0..100</b> </dt> 
<dd>Specify the minimum acceptable average line coverage rate needed by the project as a whole. This should be an integer value between 0 and 100. Default value is 0.</dd>
</dl> <h2>SEE ALSO</h2>
<p>junit(1), cobertura-instrument(1), cobertura-report(1), cobertura-merge(1).</p> <h2>AUTHOR</h2>
<p>This manual page was written by Miguel Landaeta &lt;miguel@miguel.cc&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the terms of GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p>

<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p>
