---
title: "spawn(8)"
name: "spawn"
section: "8"
letter: "s"
url: "/docs/linux/man/8-spawn/"
description: "spawn – Postfix external command spawner"
---

<p>spawn – Postfix external command spawner</p> <h2>SYNOPSIS</h2>
<pre><code>spawn [generic Postfix daemon options] command_attributes...</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/8-spawn/">spawn</a></b>(8) daemon monitors a TCP or UNIX-domain stream socket, configured in <b>master.cf</b> with a service type <b>inet</b> or <b>unix</b>.</p>
<p>This daemon spawns an external command whenever a connection is established, with the standard input, output and error file descriptors connected to the remote client.</p>
<p>The command process is subject to the time limit specified with the parameter <i>transport</i>_time_limit (default: command_time_limit) where <i>transport</i> equals the service name field in master.cf. A process that exceeds the time limit will receive a SIGKILL signal.</p>
<p>The <b><a href="/docs/linux/man/8-spawn/">spawn</a></b>(8) daemon service typically has a process limit &gt; 1 in its <b>master.cf</b> service definition, so that the number of processes can scale with demand.</p> <h2>COMMAND ATTRIBUTE SYNTAX</h2>
<pre></pre>
<p>The external command attributes are given in the <b>master.cf</b> file at the end of a service definition. The syntax is as follows:</p>
<dl> 
<dt><b>user</b>=<i>username</i> (required)</dt> 
 
<dt><b>user</b>=<i>username</i>:<i>groupname</i></dt> 
<dd>The external command is executed with the rights of the specified <i>username</i>. The software refuses to execute commands with root privileges, or with the privileges of the mail system owner. If <i>groupname</i> is specified, the corresponding group ID is used instead of the group ID of <i>username</i>.</dd> 
<dt><b>argv</b>=<i>command</i>... (required)</dt> 
<dd>The command to be executed. This must be specified as the last command attribute. The command is executed directly, i.e. without interpretation of shell meta characters by a shell command interpreter. <p>If a command argument must contain whitespace, or if a command argument must begin with &quot;{&quot;, enclose the argument with &quot;{&quot; and &quot;}&quot;. This form will ignore whitespace after the outer &quot;{&quot; and before the outer &quot;}&quot;. Example:</p> <p> <br/> <br/> argv=/bin/sh -c { shell syntax here }</p> </dd>
</dl> <h2>DIAGNOSTICS</h2><p>The <b><a href="/docs/linux/man/8-spawn/">spawn</a></b>(8) daemon reports abnormal child exits. Problems are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8).</p> <h2>SECURITY</h2>
<pre></pre>
<p>The <b><a href="/docs/linux/man/8-spawn/">spawn</a></b>(8) daemon needs root privilege in order to execute external commands as the specified user. It is therefore security sensitive.</p>
<p>However, the <b><a href="/docs/linux/man/8-spawn/">spawn</a></b>(8) daemon does not receive data from or about service clients or external commands, and thus is not vulnerable to data-driven attacks.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>Changes to <b>main.cf</b> are picked up automatically as <b><a href="/docs/linux/man/8-spawn/">spawn</a></b>(8) processes run for only a limited amount of time. Use the command &quot;<b>postfix reload</b>&quot; to speed up a change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<p>In the text below, <i>transport</i> is the first field of the entry in the <b>master.cf</b> file.</p> <h2>RESOURCE AND RATE CONTROL</h2>
<pre></pre>
<dl> 
<dt><b>transport_time_limit ($command_time_limit)</b></dt> 
<dd>A transport-specific override for the command_time_limit parameter value, where <i>transport</i> is the master.cf name of the message delivery transport.</dd>
</dl> <h2>MISCELLANEOUS</h2>
<pre></pre>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>daemon_timeout (18000s)</b></dt> 
<dd>How much time a Postfix daemon process may take to handle a request before it is terminated by a built-in watchdog timer.</dd> 
<dt><b>export_environment (see 'postconf -d' output)</b></dt> 
<dd>The list of environment variables that a Postfix process will export to non-Postfix processes.</dd> 
<dt><b>ipc_timeout (3600s)</b></dt> 
<dd>The time limit for sending or receiving information over an internal communication channel.</dd> 
<dt><b>mail_owner (postfix)</b></dt> 
<dd>The UNIX system account that owns the Postfix queue and most Postfix daemon processes.</dd> 
<dt><b>max_idle (100s)</b></dt> 
<dd>The maximum amount of time that an idle Postfix daemon process waits for an incoming connection before terminating voluntarily.</dd> 
<dt><b>max_use (100)</b></dt> 
<dd>The maximal number of incoming connections that a Postfix daemon process will service before terminating voluntarily.</dd> 
<dt><b>process_id (read-only)</b></dt> 
<dd>The process ID of a Postfix command or daemon process.</dd> 
<dt><b>process_name (read-only)</b></dt> 
<dd>The process name of a Postfix command or daemon process.</dd> 
<dt><b>queue_directory (see 'postconf -d' output)</b></dt> 
<dd>The location of the Postfix top-level queue directory.</dd> 
<dt><b>syslog_facility (mail)</b></dt> 
<dd>The syslog facility of Postfix logging.</dd> 
<dt><b>syslog_name (see 'postconf -d' output)</b></dt> 
<dd>A prefix that is prepended to the process name in syslog records, so that, for example, &quot;smtpd&quot; becomes &quot;prefix/smtpd&quot;.</dd>
</dl>
<p>Available in Postfix 3.3 and later:</p>
<dl> 
<dt><b>service_name (read-only)</b></dt> 
<dd>The master.cf service name of a Postfix daemon process.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>postconf(5), configuration parameters
master(8), process manager
postlogd(8), Postfix logging
syslogd(8), system logging</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
