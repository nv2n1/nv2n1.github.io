---
title: "check_rabbitmq_server(1)"
name: "check_rabbitmq_server"
section: "1"
letter: "c"
url: "/docs/linux/man/1-check_rabbitmq_server/"
description: "check_rabbitmq_server – Nagios plugin using RabbitMQ management API to check the server resource usage (processes, memory, file descriptors, and sock descriptors)"
---

<p>check_rabbitmq_server – Nagios plugin using RabbitMQ management API to check the server resource usage (processes, memory, file descriptors, and sock descriptors)</p> <h2>SYNOPSIS</h2>
<pre><code>check_rabbitmq_server [options] -H hostname</code></pre><h2>DESCRIPTION</h2>
<p>Use the management interface of RabbitMQ to check the resource usage of the server. This check looks at the node statistics for the rabbit node on the host and examines the erlang memory, process and file descriptor usage.</p>
<p>It provides performance data for each of these variables and allows for warning and criticality levels to be specified for each.</p>
<p>It uses Monitoring::Plugin and accepts all standard Nagios options.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h | --help</dt> 
<dd>Display help text</dd> 
<dt>-v | --verbose</dt> 
<dd>Verbose output</dd> 
<dt>-t | --timeout</dt> 
<dd>Set a timeout for the check in seconds</dd> 
<dt>-H | --hostname | --host</dt> 
<dd>The host to connect to</dd> 
<dt>--port</dt> 
<dd>The port to connect to (default: 55672)</dd> 
<dt>--ssl</dt> 
<dd>Use SSL when connecting (default: false)</dd> 
<dt>-w | --warning</dt> 
<dd>The warning levels, expressed as a percentage for each of memory, process, file descriptor and sockets usage. This field consists of four comma-separated integers. (default: 80,80,80,80)</dd> 
<dt>-c | --critical</dt> 
<dd>The critical levels, expressed as a percentage for each of memory, process, file descriptor and sockets usage. This field consists of four comma-separated integers. (default: 90,90,90,90)</dd> 
<dt>-n | --node</dt> 
<dd>The node name (default is hostname)</dd> 
<dt>--username | --user</dt> 
<dd>The user to connect as (default: guest)</dd> 
<dt>--pass</dt> 
<dd>The password for the user (default: guest)</dd>
</dl> <h2>EXAMPLES</h2>
<p>The defaults all work with a standard fresh install of RabbitMQ, and all that is needed is to specify the host to connect to:</p>

<pre>    check_rabbitmq_server -H rabbit.example.com
</pre>
<p>This returns a standard Nagios result:</p>

<pre>    RABBITMQ_SERVER OK - Memory OK (6.19%) Process OK (0.01%)
        FD OK (2.53%) Sockets OK (0.86%) | Memory=6.19%;80;90 Process=0.01%;80;90 FD=2.53%;80;90 Sockets=0.86%;1;2
</pre>
<p>You can specify different warning and criticality levels. <b>-w</b> and <b>-c</b> both accept four comma-separated percentages which represent the thresholds for memory, process and file descriptor usage respectively. For example, to specify warnings for memory at 60%, process at 80%, file descriptors at 95%, and socket descriptors at 90%:</p>

<pre>    check_rabbitmq_server -H rabbit.example.com  -w 60,80,95,90
</pre> <h2>ERRORS</h2>
<p>The check tries to provide useful error messages on the status line for standard error conditions.</p>
<p>Otherwise it returns the HTTP Error message returned by the management interface.</p> <h2>EXIT STATUS</h2>
<p>Returns zero if check is OK otherwise returns standard Nagios exit codes to signify WARNING, UNKNOWN or CRITICAL state.</p> <h2>SEE ALSO</h2>
<p>See <b>Monitoring::Plugin</b>(3)</p>
<p>The RabbitMQ management plugin is described at http://www.rabbitmq.com/management.html</p> <h2>LICENSE</h2>
<p>This file is part of nagios-plugins-rabbitmq.</p>
<p>Copyright 2010, Platform 14.</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>

<pre>   http://www.apache.org/licenses/LICENSE-2.0
</pre>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p> <h2>AUTHOR</h2>
<p>James Casey &lt;jamesc.000@gmail.com&gt;</p>
