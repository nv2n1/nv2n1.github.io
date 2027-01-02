---
title: "check_rabbitmq_objects(1)"
name: "check_rabbitmq_objects"
section: "1"
letter: "c"
url: "/docs/linux/man/1-check_rabbitmq_objects/"
description: "check_rabbitmq_objects – Nagios plugin using RabbitMQ management API to count the number of various broker objects"
---

<p>check_rabbitmq_objects – Nagios plugin using RabbitMQ management API to count the number of various broker objects</p> <h2>SYNOPSIS</h2>
<pre><code>check_rabbitmq_objects [options] -H hostname</code></pre><h2>DESCRIPTION</h2>
<p>Use the management interface of RabbitMQ to count the number of various broker objects. These are published as performance metrics for the check.</p>
<p>Currently the following objects are counted:</p>
<ul> <li>vhost</li> <li>exchange</li> <li>binding</li> <li>queue</li> <li>channel</li>
</ul>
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
</dl> <h2>EXAMPLES</h2>
<p>The defaults all work with a standard fresh install of RabbitMQ, and all that is needed is to specify the host to connect to:</p>

<pre>    check_rabbitmq_objects -H rabbit.example.com
</pre>
<p>This returns a standard Nagios result:</p>

<pre>    RABBITMQ_OBJECTS OK - Gathered Object Counts | vhost=1;; exchange=7;;
      binding=2;; queue=1;; channel=0;;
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
