---
title: "catalog_server(1)"
name: "catalog_server"
section: "1"
letter: "c"
url: "/docs/linux/man/1-catalog_server/"
description: "catalog_server – start a catalog server"
---

<p><b>catalog_server</b> - start a catalog server</p>
 <h2>SYNOPSIS</h2>
<pre><code>catalog_server [options]</code></pre><h2>DESCRIPTION</h2>
<p>A catalog server provides naming and discovery for multiple components of the Cooperative Computing Tools, particularly the Chirp distributed filesystem and the Work Queue distributed programming framework. Services that wish to be known on the network periodically publish their information to the catalog server via a short TCP or UDP update. Clients wishing to discover services by name may query the catalog by issuing an HTTP request to the catalog server and will receive back a listing of all known services.</p>

<p>To view the complete contents of the catalog, users can direct their browser to http://catalog.cse.nd.edu:9097. Command line tools work_queue_status and chirp_status present the same data in a form most useful for Work Queue and Chirp, respectively. Large sites are encouraged to run their own catalog server and set the CATALOG_HOST and CATALOG_PORT environment variables to direct clients to their server.</p>

<p>The catalog server is a discovery service, not an authentication service, so services are free to advertise whatever names and properties they please. However, the catalog does update each incoming record with the actual IP address and port from which it came, thus preventing a malicious service from overwriting another service's record.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -b,--background</b></dt> 
<dd>Run as a daemon.</dd> 
<dt><b> -B,--pid-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Write process identifier (PID) to file.</dd> 
<dt><b> -d,--debug=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable debugging for this subsystem</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show this help screen</dd> 
<dt><b> -H,--history=<i>&lt;directory&gt;</i></b></dt> 
<dd>Store catalog history in this directory. Enables fast data recovery after a failure or restart, and enables historical queries via deltadb_query.</dd> 
<dt><b> -I,--interface=<i>&lt;addr&gt;</i></b></dt> 
<dd>Listen only on this network interface.</dd> 
<dt><b> -l,--lifetime=<i>&lt;secs&gt;</i></b></dt> 
<dd>Lifetime of data, in seconds (default is 1800)</dd> 
<dt><b> -L,--update-log=<i>&lt;file&gt;</i></b></dt> 
<dd>Log new updates to this file.</dd> 
<dt><b> -m,--max-jobs=<i>&lt;n&gt;</i></b></dt> 
<dd>Maximum number of child processes. (default is 50)</dd> 
<dt><b> -M,--server-size=<i>&lt;size&gt;</i></b></dt> 
<dd>Maximum size of a server to be believed. (default is any)</dd> 
<dt><b> -n,--name=<i>&lt;name&gt;</i></b></dt> 
<dd>Set the preferred hostname of this server.</dd> 
<dt><b> -o,--debug-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Write debugging output to this file. By default, debugging is sent to stderr (&quot;:stderr&quot;). You may specify logs to be sent to stdout (&quot;:stdout&quot;) instead.</dd> 
<dt><b> -O,--debug-rotate-max=<i>&lt;bytes&gt;</i></b></dt> 
<dd>Rotate debug file once it reaches this size (default 10M, 0 disables).</dd> 
<dt><b> -p,--=<i>&lt;port&gt;</i></b></dt> 
<dd>Port number to listen on (default is 9097)</dd> 
<dt><b> -S,--single</b></dt> 
<dd>Single process mode; do not fork on queries.</dd> 
<dt><b> -T,--timeout=<i>&lt;time&gt;</i></b></dt> 
<dd>Maximum time to allow a query process to run. (default is 60s)</dd> 
<dt><b> -u,--update-host=<i>&lt;host&gt;</i></b></dt> 
<dd>Send status updates to this host. (default is catalog.cse.nd.edu,backup-catalog.cse.nd.edu)</dd> 
<dt><b> -U,--update-interval=<i>&lt;time&gt;</i></b></dt> 
<dd>Send status updates at this interval. (default is 5m)</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Show version string</dd> 
<dt><b> -Z,--port-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Select port at random and write it to this file. (default is disabled)   </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>

<ul> <li>CATALOG_HOST Hostname of catalog server (same as -u).</li> <li>CATALOG_PORT Port number of catalog server to be contacted.</li> <li>TCP_LOW_PORT Inclusive low port in range used with -Z.</li> <li>TCP_HIGH_PORT Inclusive high port in range used with -Z.   </li>
</ul> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>
<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>catalog_server(1)</b> <b>catalog_update(1)</b> <b>catalog_query(1)</b> <b>chirp_status(1)</b> <b>work_queue_status(1)</b> <b>deltadb_query(1)</b>    </li>
</ul>
