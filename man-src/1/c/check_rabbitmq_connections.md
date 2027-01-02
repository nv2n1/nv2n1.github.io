---
title: "check_rabbitmq_connections(1)"
name: "check_rabbitmq_connections"
section: "1"
letter: "c"
url: "/docs/linux/man/1-check_rabbitmq_connections/"
description: "check_rabbitmq_connections – Nagios plugin using RabbitMQ management API to count the connections running, their state and optionally limit these checks to specific connected client user accounts."
---

<p>check_rabbitmq_connections – Nagios plugin using RabbitMQ management API to count the connections running, their state and optionally limit these checks to specific connected client user accounts.</p> <h2>SYNOPSIS</h2>
<pre><code>check_rabbitmq_connections [options] -H hostname</code></pre><h2>DESCRIPTION</h2>
<p>Use the management interface of RabbitMQ to count the number of established connections, those that are not in state running and also their throughput. All values are published as performance metrics for the check.</p>
<p>Critical and warning thresholds can be set for each of the metric.</p>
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
<dt>--username | --user</dt> 
<dd>The user to connect as (default: guest)</dd> 
<dt>--pass</dt> 
<dd>The password for the user (default: guest)</dd> 
<dt>-w | --warning</dt> 
<dd>The warning levels for each count of connections established, connections in a non-running state (flow, blocked), receive rate and send rate. This field consists of one to four comma-separated thresholds. Specify -1 if no threshold for a particular count.</dd> 
<dt>-c | --critical</dt> 
<dd>The critical levels for each count of connections established, connections in a non-running state (flow, blocked), receive rate and send rate. This field consists of one to four comma-separated thresholds. Specify -1 if no threshold for a particular count.</dd> 
<dt>--clientuser</dt> 
<dd>Specify the client username to limit the connections checks for.</dd>
</dl> <h2>THRESHOLD FORMAT</h2>
<p>The format of thresholds specified in --warning and --critical arguments is defined at &lt;http://nagiosplug.sourceforge.net/developer-guidelines.html#THRESHOLDFORMAT&gt;.</p>
<p>For example to be crtical if more than 5 connections, more than 2 connections not running, less than 200b/s received use</p>
<p>--critical=5,2,200,-1</p> <h2>EXAMPLES</h2>
<p>The defaults all work with a standard fresh install of RabbitMQ, and all that is needed is to specify the host to connect to:</p>

<pre>    check_rabbitmq_connections -H localhost -w 1: -c 1:
</pre>
<p>This returns a standard Nagios result:</p>

<pre>  RABBITMQ_CONNECTIONS CRITICAL - connections CRITICAL (0),
    connections_notrunning WARNING (0), receive_rate OK (0) send_rate OK (0) |
    connections=0;;1: connections_notrunning=0;1:; receive_rate=0;; send_rate=0;;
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
