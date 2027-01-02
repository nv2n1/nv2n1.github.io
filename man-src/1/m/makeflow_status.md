---
title: "makeflow_status(1)"
name: "makeflow_status"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makeflow_status/"
description: "makeflow_status – command line tool retrieving the status of makeflow programs."
---

<p><b>makeflow_status</b> - command line tool retrieving the status of makeflow programs.</p>
 <h2>SYNOPSIS</h2>
<pre><code>makeflow_status [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>makeflow_status</b> retrieves the status of makeflow programs and prints out a report to <b>stdout</b>. By using flags, users can filter out certain responses, such as only finding reports of a certain projet, or a certain project owner.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b> -M,--project=<i>&lt;project&gt;</i></b></dt> 
<dd>The project on which to filter results.</dd> 
<dt><b> -u,--username=<i>&lt;user&gt;</i></b></dt> 
<dd>The owner on which to filter results.</dd> 
<dt><b> -s,--server=<i>&lt;server&gt;</i></b></dt> 
<dd>The catalog server to retrieve the reports from.</dd> 
<dt><b> -p,--port=<i>&lt;port&gt;</i></b></dt> 
<dd>The port to contact the catalog server on.</dd> 
<dt><b> -t,--timeout=<i>&lt;time&gt;</i></b></dt> 
<dd>Set remote operation timeout.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show help text.   </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>

<ul> <li>CATALOG_HOST The catalog server to retrieve reports from (same as -s).</li> <li>CATALOG_PORT The port to contact the catalog server on (same as -p).   </li>
</ul> <h2>EXIT STATUS</h2>
<p>On success, returns 0 and prints out the report to stdout.</p>
 <h2>EXAMPLES</h2>
<p>Retrieving reports related to project &quot;awesome&quot;</p>

<dl> 
 
<dd> <pre>% makeflow_status -M awesome</pre> </dd>
</dl>

 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
