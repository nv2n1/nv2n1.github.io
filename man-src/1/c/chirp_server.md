---
title: "chirp_server(1)"
name: "chirp_server"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chirp_server/"
description: "chirp_server – create a Chirp user-level filesystem"
---

<p><b>chirp_server</b> - create a Chirp user-level filesystem</p>
 <h2>SYNOPSIS</h2>
<pre><code>chirp_server [options]</code></pre><h2>DESCRIPTION</h2>
<p>Starts a Chirp server which allows the sharing of data with friends and colleagues without requiring any administrator privileges. Chirp provides an RPC network interface to a &quot;backend&quot; filesystem which can be the local filesystem or even the Hadoop HDFS filesystem. Chirp supports flexible and robust ACL management of data.</p>

<p>For complete details with examples, see the Chirp User's Manual (<b>http://ccl.cse.nd.edu/software/manuals/chirp.html</b>).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -A,--default-acl=<i>&lt;file&gt;</i></b></dt> 
<dd>Use this file as the default ACL.</dd> 
<dt><b> --inherit-default-acl</b></dt> 
<dd>Directories without an ACL inherit from parent directories.</dd> 
<dt><b> -a,--auth=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable authentication mode: unix, hostname, address, ticket, kerberos, or globus.</dd> 
<dt><b> -b,--background</b></dt> 
<dd>Run as daemon.</dd> 
<dt><b> -B,--pid-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Write PID to file.</dd> 
<dt><b> -C,--no-core-dump</b></dt> 
<dd>Do not create a core dump, even due to a crash.</dd> 
<dt><b> -c,--challenge-dir=<i>&lt;dir&gt;</i></b></dt> 
<dd>Challenge directory for unix filesystem authentication.</dd> 
<dt><b> -d,--debug=<i>&lt;flag&gt;</i></b></dt> 
<dd>Enable debugging for this sybsystem</dd> 
<dt><b> -E,--parent-death</b></dt> 
<dd>Exit if parent process dies.</dd> 
<dt><b> -e,--parent-check=<i>&lt;time&gt;</i></b></dt> 
<dd>Check for presence of parent at this interval. (default is 300s)</dd> 
<dt><b> -F,--free-space=<i>&lt;size&gt;</i></b></dt> 
<dd>Leave this much space free in the filesystem.</dd> 
<dt><b> -G,--group-url=<i>&lt;url&gt;</i></b></dt> 
<dd>Base url for group lookups. (default: disabled)</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Give help information.</dd> 
<dt><b> -I,--interface=<i>&lt;addr&gt;</i></b></dt> 
<dd>Listen only on this network interface.</dd> 
<dt><b> -M,--max-clients=<i>&lt;count&gt;</i></b></dt> 
<dd>Set the maximum number of clients to accept at once. (default unlimited)</dd> 
<dt><b> --max-ticket-duration=<i>&lt;time&gt;</i></b></dt> 
<dd>Set max duration for authentication tickets, in seconds. (default is unlimited)</dd> 
<dt><b> -n,--catalog-name=<i>&lt;name&gt;</i></b></dt> 
<dd>Use this name when reporting to the catalog.</dd> 
<dt><b> -o,--debug-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Write debugging output to this file. By default, debugging is sent to stderr (&quot;:stderr&quot;). You may specify logs to be sent to stdout (&quot;:stdout&quot;) instead.</dd> 
<dt><b> -O,--debug-rotate-max=<i>&lt;bytes&gt;</i></b></dt> 
<dd>Rotate debug file once it reaches this size.</dd> 
<dt><b> -P,--superuser=<i>&lt;user&gt;</i></b></dt> 
<dd>Superuser for all directories. (default is none)</dd> 
<dt><b> -p,--port=<i>&lt;port&gt;</i></b></dt> 
<dd>Listen on this port (default is 9094, arbitrary is 0)</dd> 
<dt><b> --project-name=<i>&lt;name&gt;</i></b></dt> 
<dd>Project name this Chirp server belongs to.</dd> 
<dt><b> -Q,--root-quota=<i>&lt;size&gt;</i></b></dt> 
<dd>Enforce this root quota in software.</dd> 
<dt><b> -R,--read-only</b></dt> 
<dd>Read-only mode.</dd> 
<dt><b> -r,--root=<i>&lt;url&gt;</i></b></dt> 
<dd>URL of storage directory, like file://path or hdfs://host:port/path.</dd> 
<dt><b> -s,--stalled=<i>&lt;time&gt;</i></b></dt> 
<dd>Abort stalled operations after this long. (default is 3600s)</dd> 
<dt><b> -T,--group-cache-exp=<i>&lt;time&gt;</i></b></dt> 
<dd>Maximum time to cache group information. (default is 900s)</dd> 
<dt><b> -t,--idle-clients=<i>&lt;time&gt;</i></b></dt> 
<dd>Disconnect idle clients after this time. (default is 60s)</dd> 
<dt><b> -U,--catalog-update=<i>&lt;time&gt;</i></b></dt> 
<dd>Send status updates at this interval. (default is 5m)</dd> 
<dt><b> -u,--advertize=<i>&lt;host&gt;</i></b></dt> 
<dd>Send status updates to this host. (default is catalog.cse.nd.edu)</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Show version info.</dd> 
<dt><b> -W,--passwd=<i>&lt;file&gt;</i></b></dt> 
<dd>Use alternate password file for unix authentication</dd> 
<dt><b> -w,--owner=<i>&lt;name&gt;</i></b></dt> 
<dd>The name of this server's owner. (default is username)</dd> 
<dt><b> -y,--transient=<i>&lt;dir&gt;</i></b></dt> 
<dd>Location of transient data (default is pwd).</dd> 
<dt><b> -Z,--port-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Select port at random and write it to this file. (default is disabled)</dd> 
<dt><b> -z,--unix-timeout=<i>&lt;time&gt;</i></b></dt> 
<dd>Set max timeout for unix filesystem authentication. (default is 5s)   </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>

<ul> <li>CATALOG_HOST Hostname of catalog server (same as -u).</li> <li>TCP_LOW_PORT Inclusive low port in range used with -Z.</li> <li>TCP_HIGH_PORT Inclusive high port in range used with -Z.   </li>
</ul> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLES</h2>
<p>To start a Chirp server with a local root directory:</p>

<dl> 
 
<dd> <pre>% chirp_server -r file:///tmp/foo</pre> </dd>
</dl>
<p>Setting various authentication modes:</p>

<dl> 
 
<dd> <pre>% chirp_server -a hostname -a unix -a ticket -r file:///tmp/foo</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>
<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Chirp User Manual</b></li> <li><b>chirp(1)</b> <b>chirp_status(1)</b> <b>chirp_fuse(1)</b> <b>chirp_get(1)</b> <b>chirp_put(1)</b> <b>chirp_stream_files(1)</b> <b>chirp_distribute(1)</b> <b>chirp_benchmark(1)</b> <b>chirp_server(1)</b>    </li>
</ul>
