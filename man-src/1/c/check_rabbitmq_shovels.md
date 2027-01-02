---
title: "check_rabbitmq_shovels(1)"
name: "check_rabbitmq_shovels"
section: "1"
letter: "c"
url: "/docs/linux/man/1-check_rabbitmq_shovels/"
description: "check_rabbitmq_shovels – Nagios plugin to check that all shovels of the given RabbitMQ host are running"
---

<p>check_rabbitmq_shovels – Nagios plugin to check that all shovels of the given RabbitMQ host are running</p> <h2>SYNOPSIS</h2>
<pre><code>    check_rabbitmq_shovels --hostname &lt;host&gt;
    check_rabbitmq_shovels { --help | --man | --version }</code></pre><h2>OPTIONS</h2> <h3>Program options</h3>
<dl> 
<dt><b>-H</b>, <b>--hostname</b> <i>string</i></dt> 
<dd>Specify the RabbitMQ host to query. Defaults to &quot;localhost&quot;.</dd> 
<dt><b>-P</b>, <b>--port</b> <i>number</i></dt> 
<dd>Specify the port number to query RabbitMQ on. Defaults to 55672.</dd> 
<dt><b>-u</b>, <b>--user</b>, <b>--username</b> <i>string</i></dt> 
<dd>Specify the username. Defaults to &quot;guest&quot;.</dd> 
<dt><b>-p</b>, <b>--pass</b>, <b>--password</b> <i>string</i></dt> 
<dd>Specify the password. Defaults to &quot;guest&quot;.</dd> 
<dt><b>-t</b>, <b>--timeout</b> <i>duration</i></dt> 
<dd>Specify the timeout period in seconds. Defaults to 5.</dd>
</dl> <h3>Help options</h3>
<dl> 
<dt><b>-?</b>, <b>--usage</b></dt> 
<dd>Print a short usage description, then exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a more detailed help screen, then exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program name and version, then exit.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This program is a Nagios plugin that uses the JSON over HTTP API to check that all shovels of the given RabbitMQ host are running. The default settings match the standard installation of RabbitMQ.</p>
<p>The check returns &quot;OK&quot; if all shovels are running, &quot;WARNING&quot; if one or more shovels are blocked, &quot;CRITICAL&quot; if one or more shovels are terminated.</p> <h2>EXAMPLES</h2>
<p>With default settings, only the hostname need to be specified:</p>

<pre>    check_rabbitmq_shovels -H &lt;host&gt;
</pre>
<p>It prints the global status and the details of the shovels, by decreasing order or criticity:</p>

<pre>    RABBITMQ_SHOVELS OK - 3 running shovels: klonk zlott swish
    RABBITMQ_SHOVELS WARNING - 1 blocked shovel: klonk, 2 running shovels: zlott swish
    RABBITMQ_SHOVELS CRITICAL - 1 terminated shovel: zlott, 1 blocked shovel: klonk, 1 running shovel: swish
</pre>
<p>In the case of an API error, the program will give an appropriate diagnostic:</p>

<pre>    RABBITMQ_SHOVELS CRITICAL - API error: 401 Unauthorized
    RABBITMQ_SHOVELS CRITICAL - API error: 500 Can't connect to &lt;host&gt;:&lt;port&gt;
    RABBITMQ_SHOVELS CRITICAL - API error: could not parse JSON: malformed JSON string
    RABBITMQ_SHOVELS CRITICAL - API error: empty JSON
</pre> <h2>SEE ALSO</h2>
<p>See Monitoring::Plugin</p>
<p>The RabbitMQ management plugin is described at &lt;http://www.rabbitmq.com/management.html&gt;</p> <h2>LICENSE</h2>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>

<pre>   http://www.apache.org/licenses/LICENSE-2.0
</pre>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p> <h2>AUTHOR</h2>
<p>Sebastien Aperghis-Tramoni (sebastien@aperghis.net)</p>
