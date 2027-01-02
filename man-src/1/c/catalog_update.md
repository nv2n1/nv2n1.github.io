---
title: "catalog_update(1)"
name: "catalog_update"
section: "1"
letter: "c"
url: "/docs/linux/man/1-catalog_update/"
description: "catalog_update – send update to catalog server"
---

<p><b>catalog_update</b> - send update to catalog server</p>
 <h2>SYNOPSIS</h2>
<pre><code>catalog_update [options] [name=value] ..</code></pre><h2>DESCRIPTION</h2>
<p>The catalog_update tool allows users to manually send an update to a catalog server via TCP or UDP.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -c,--catalog=<i>&lt;host&gt;</i></b></dt> 
<dd>Send update to this catalog host.</dd> 
<dt><b> -f,--file=<i>&lt;json-file&gt;</i></b></dt> 
<dd>Send additional JSON attributes in this file.</dd> 
<dt><b> -d,--debug=<i>&lt;flags&gt;</i></b></dt> 
<dd>Enable debug flags.</dd> 
<dt><b> -o,--debug-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Send debug output to this file.</dd> 
<dt><b> -v <i>&lt;version&gt;</i></b></dt> 
<dd>Show software version.</dd> 
<dt><b> -h <i>&lt;help&gt;</i></b></dt> 
<dd>Show all options.  </dd>
</dl>
<p>The catalog_update tool sends a custom message to the catalog server in the from of a JSON object with various properties describing the host. By default, the catalog_update tool includes the following fields in the update:</p>

<ul> <li>type This describes the node type (default is &quot;node&quot;).</li> <li>version This is the version of CCTools.</li> <li>cpu This is CPU architecture of the machine.</li> <li>opsys This is operating system of the machine.</li> <li>opsysversion This is operating system version of the machine.</li> <li>load1 This is 1-minute load of the machine.</li> <li>load5 This is 5-minute load of the machine.</li> <li>load15 This is 15-minute load of the machine.</li> <li>memory_total This is total amount of memory on the machine</li> <li>memory_avail This is amount of available memory on the machine</li> <li>cpus This is number of detected CPUs on the machine.</li> <li>uptime This how long the machine has been running.</li> <li>owner This is user who sent the update.   <p>The field name is intended to give a human-readable name to a service or application which accepts incoming connections at port.</p>   </li>
</ul> <h2>ENVIRONMENT VARIABLES</h2>

<dl> 
<dt>•</dt> 
<dd>CATALOG_HOST Hostname of catalog server (same as -c).   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>The following example sends an update to the catalog server located at catalog.cse.nd.edu with three custom fields.</p>

<dl> 
 
<dd> <pre>% cat &gt; test.json &lt;&lt; EOF
{
    &quot;type&quot; : &quot;node&quot;,
    &quot;has_java&quot; : true,
    &quot;mode&quot; : 3
}
EOF
% catalog_update -c catalog.cse.nd.edu -f test.json</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>
<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>catalog_server(1)</b> <b>catalog_update(1)</b> <b>catalog_query(1)</b> <b>chirp_status(1)</b> <b>work_queue_status(1)</b> <b>deltadb_query(1)</b>    </li>
</ul>
