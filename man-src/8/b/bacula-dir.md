---
title: "bacula-dir(8)"
name: "bacula-dir"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bacula-dir/"
description: "bacula-dir – Bacula Director"
---

<p><b>bacula-dir</b> - Bacula Director</p> <h2>SYNOPSIS</h2>
<pre><code>bacula-dir [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>bacula-dir</b> command. <br/> Bacula's Director Daemon acts as the controller of the network backup system: it is responsible for scheduling and coordinating backups across the network.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c </b><i>file</i></dt> 
<dd>Specify the configuration file to use.</dd> 
<dt><b>-d </b><i>nn</i></dt> 
<dd>Set debug level to <i>nn</i>.</dd> 
<dt><b>-dt</b></dt> 
<dd>Print timestamp in debug output.</dd> 
<dt><b>-T</b></dt> 
<dd>Send debug messages to the trace file.</dd> 
<dt><b>-f</b></dt> 
<dd>Run in foreground (for debugging).</dd> 
<dt><b>-g </b><i>group</i></dt> 
<dd>Set the group/gid to run as.</dd> 
<dt><b>-m</b></dt> 
<dd>Print kaboom output (for debugging).</dd> 
<dt><b>-P</b></dt> 
<dd>Do not create a PID file.</dd> 
<dt><b>-r </b><i>job</i></dt> 
<dd>Run &lt;job&gt;.</dd> 
<dt><b>-s</b></dt> 
<dd>No signals (for debugging).</dd> 
<dt><b>-t</b></dt> 
<dd>Test the configuration file and report errors.</dd> 
<dt><b>-u </b><i>user</i></dt> 
<dd>Set the username/uid to run as.</dd> 
<dt><b>-v</b></dt> 
<dd>Set verbose mode.</dd> 
<dt><b>-?</b></dt> 
<dd>Show version and usage of program.</dd>
</dl> <h2>TCP-WRAPPERS CONFIGURATION</h2>
<p>Tcpwrappers looks for the service name of the bacula daemons in <i>hosts.allow</i> , and the service names of these daemons is configured to be different from the binary. The service names are configured to be <b>%hostname%-%component%</b> rather than <b>bacula-dir</b> (As defined in the bacula-dir.conf.in file)</p>

<p>So the hosts.allow entry has to match <b>%hostname%-%component%</b> (servername-dir for example) instead of bacula-%component%</p>
<p><b>WARNING:</b> This means that if the hosts.allow file has the entry:</p>
<p><b>bacula-dir: ALL</b></p>
<p>you will not be able to run bconsole to connect to the local director!</p>
<p>The entry would have to read:</p>
<p><b>server-dir: ALL</b></p>
<p>and this will allow the console to connect to the director. (The process running is bacula-dir.)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-bacula-fd/">bacula-fd</a></b>(8), <b><a href="/docs/linux/man/8-bacula-sd/">bacula-sd</a></b>(8).</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Jose Luis Tallon &lt;jltallon@adv-solutions.net&gt;.</p> <h2>COPYRIGHT</h2>
<p>This man page document is released under the BSD 2-Clause license.</p>
