---
title: "master(8)"
name: "master"
section: "8"
letter: "m"
url: "/docs/linux/man/8-master/"
description: "master – Postfix master process"
---

<p>master – Postfix master process</p> <h2>SYNOPSIS</h2>
<pre><code>master [-Dditvw] [-c config_dir] [-e exit_time]</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/8-master/">master</a></b>(8) daemon is the resident process that runs Postfix daemons on demand: daemons to send or receive messages via the network, daemons to deliver mail locally, etc. These daemons are created on demand up to a configurable maximum number per service.</p>
<p>Postfix daemons terminate voluntarily, either after being idle for a configurable amount of time, or after having serviced a configurable number of requests. Exceptions to this rule are the resident queue manager, address verification server, and the TLS session cache and pseudo-random number server.</p>
<p>The behavior of the <b><a href="/docs/linux/man/8-master/">master</a></b>(8) daemon is controlled by the <b>master.cf</b> configuration file, as described in <b><a href="/docs/linux/man/5-master/">master</a></b>(5).</p>
<p>Options:</p>
<dl> 
<dt><b>-c </b><i>config_dir</i></dt> 
<dd>Read the <b>main.cf</b> and <b>master.cf</b> configuration files in the named directory instead of the default configuration directory. This also overrides the configuration files for other Postfix daemon processes.</dd> 
<dt><b>-D</b></dt> 
<dd>After initialization, run a debugger on the master process. The debugging command is specified with the <b>debugger_command</b> in the <b>main.cf</b> global configuration file.</dd> 
<dt><b>-d</b></dt> 
<dd>Do not redirect stdin, stdout or stderr to /dev/null, and do not discard the controlling terminal. This must be used for debugging only.</dd> 
<dt><b>-e </b><i>exit_time</i></dt> 
<dd>Terminate the master process after <i>exit_time</i> seconds. Child processes terminate at their convenience.</dd> 
<dt><b>-i</b></dt> 
<dd>Enable <b>init</b> mode: do not become a session or process group leader; and similar to <b>-s</b>, do not redirect stdout to /dev/null, so that &quot;maillog_file = /dev/stdout&quot; works. This mode is allowed only if the process ID equals 1. <p>This feature is available in Postfix 3.3 and later.</p> </dd> 
<dt><b>-s</b></dt> 
<dd>Do not redirect stdout to /dev/null, so that &quot;maillog_file = /dev/stdout&quot; works. <p>This feature is available in Postfix 3.4 and later.</p> </dd> 
<dt><b>-t</b></dt> 
<dd>Test mode. Return a zero exit status when the <b>master.pid</b> lock file does not exist or when that file is not locked. This is evidence that the <b><a href="/docs/linux/man/8-master/">master</a></b>(8) daemon is not running.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose logging for debugging purposes. This option is passed on to child processes. Multiple <b>-v</b> options make the software increasingly verbose.</dd> 
<dt><b>-w</b></dt> 
<dd>Wait in a dummy foreground process, while the real master daemon initializes in a background process. The dummy foreground process returns a zero exit status only if the master daemon initialization is successful, and if it completes in a reasonable amount of time. <p>This feature is available in Postfix 2.10 and later.</p> </dd>
</dl>
<p>Signals:</p>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>Upon receipt of a <b>HUP</b> signal (e.g., after &quot;<b>postfix reload</b>&quot;), the master process re-reads its configuration files. If a service has been removed from the <b>master.cf</b> file, its running processes are terminated immediately. Otherwise, running processes are allowed to terminate as soon as is convenient, so that changes in configuration settings affect only new service requests.</dd> 
<dt><b>SIGTERM</b></dt> 
<dd>Upon receipt of a <b>TERM</b> signal (e.g., after &quot;<b>postfix abort</b>&quot;), the master process passes the signal on to its child processes and terminates. This is useful for an emergency shutdown. Normally one would terminate only the master (&quot;<b>postfix stop</b>&quot;) and allow running processes to finish what they are doing.</dd>
</dl> <h2>DIAGNOSTICS</h2><p>Problems are reported to <b>syslogd</b>(8) or <b>postlogd</b>(8). The exit status is non-zero in case of problems, including problems while initializing as a master daemon process in the background.</p> <h2>ENVIRONMENT</h2>
<pre></pre>
<dl> 
<dt><b>MAIL_DEBUG</b></dt> 
<dd>After initialization, start a debugger as specified with the <b>debugger_command</b> configuration parameter in the <b>main.cf</b> configuration file.</dd> 
<dt><b>MAIL_CONFIG</b></dt> 
<dd>Directory with Postfix configuration files.</dd>
</dl> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>Unlike most Postfix daemon processes, the <b><a href="/docs/linux/man/8-master/">master</a></b>(8) server does not automatically pick up changes to <b>main.cf</b>. Changes to <b>master.cf</b> are never picked up automatically. Use the &quot;<b>postfix reload</b>&quot; command after a configuration change.</p> <h2>RESOURCE AND RATE CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>default_process_limit (100)</b></dt> 
<dd>The default maximal number of Postfix child processes that provide a given service.</dd> 
<dt><b>max_idle (100s)</b></dt> 
<dd>The maximum amount of time that an idle Postfix daemon process waits for an incoming connection before terminating voluntarily.</dd> 
<dt><b>max_use (100)</b></dt> 
<dd>The maximal number of incoming connections that a Postfix daemon process will service before terminating voluntarily.</dd> 
<dt><b>service_throttle_time (60s)</b></dt> 
<dd>How long the Postfix <b><a href="/docs/linux/man/8-master/">master</a></b>(8) waits before forking a server that appears to be malfunctioning.</dd>
</dl>
<p>Available in Postfix version 2.6 and later:</p>
<dl> 
<dt><b>master_service_disable (empty)</b></dt> 
<dd>Selectively disable <b><a href="/docs/linux/man/8-master/">master</a></b>(8) listener ports by service type or by service name and type.</dd>
</dl> <h2>MISCELLANEOUS CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>daemon_directory (see 'postconf -d' output)</b></dt> 
<dd>The directory with Postfix support programs and daemon programs.</dd> 
<dt><b>debugger_command (empty)</b></dt> 
<dd>The external command to execute when a Postfix daemon program is invoked with the -D option.</dd> 
<dt><b>inet_interfaces (all)</b></dt> 
<dd>The local network interface addresses that this mail system receives mail on.</dd> 
<dt><b>inet_protocols (see 'postconf -d' output)</b></dt> 
<dd>The Internet protocols Postfix will attempt to use when making or accepting connections.</dd> 
<dt><b>import_environment (see 'postconf -d' output)</b></dt> 
<dd>The list of environment variables that a privileged Postfix process will import from a non-Postfix parent process, or name=value environment overrides.</dd> 
<dt><b>mail_owner (postfix)</b></dt> 
<dd>The UNIX system account that owns the Postfix queue and most Postfix daemon processes.</dd> 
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
</dl>
<p>Available in Postfix 3.6 and later:</p>
<dl> 
<dt><b>known_tcp_ports (lmtp=24, smtp=25, smtps=submissions=465, submission=587)</b></dt> 
<dd>Optional setting that avoids lookups in the <b><a href="/docs/linux/man/5-services/">services</a></b>(5) database.</dd>
</dl> <h2>FILES</h2>
<pre></pre>
<p>To expand the directory names below into their actual values, use the command &quot;<b>postconf config_directory</b>&quot; etc.</p>
<pre>$config_directory/main.cf, global configuration file.
$config_directory/master.cf, master server configuration file.
$queue_directory/pid/master.pid, master lock file.
$data_directory/master.lock, master lock file.</pre> <h2>SEE ALSO</h2>
<pre>qmgr(8), queue manager
verify(8), address verification
master(5), master.cf configuration file syntax
postconf(5), main.cf configuration file syntax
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
