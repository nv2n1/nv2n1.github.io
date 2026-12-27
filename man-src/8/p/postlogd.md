---
title: "postlogd(8)"
name: "postlogd"
section: "8"
letter: "p"
url: "/docs/linux/man/8-postlogd/"
description: "postlogd – Postfix internal log server"
---

<p>postlogd – Postfix internal log server</p> <h2>SYNOPSIS</h2>
<pre><code>postlogd [generic Postfix daemon options]</code></pre><h2>DESCRIPTION</h2><p>This program logs events on behalf of Postfix programs when the maillog_file configuration parameter specifies a non-empty value.</p> <h2>BUGS</h2><p>Non-daemon Postfix programs don't know that they should log to the internal logging service before they have processed command-line options and main.cf parameters. These programs still log earlier events to the syslog service.</p>
<p>If Postfix is down, the non-daemon programs <b><a href="/docs/linux/man/1-postfix/">postfix</a></b>(1), <b><a href="/docs/linux/man/1-postsuper/">postsuper</a></b>(1), <b><a href="/docs/linux/man/1-postmulti/">postmulti</a></b>(1), and <b><a href="/docs/linux/man/1-postlog/">postlog</a></b>(1), will log directly to <b>$maillog_file</b>. These programs expect to run with root privileges, for example during Postfix start-up, reload, or shutdown.</p>
<p>Other non-daemon Postfix programs will never write directly to <b>$maillog_file</b> (also, logging to stdout would interfere with the operation of some of these programs). These programs can log to <b>postlogd</b>(8) if they are run by the super-user, or if their executable file has set-gid permission. Do not set this permission on programs other than <b><a href="/docs/linux/man/1-postdrop/">postdrop</a></b>(1), <b><a href="/docs/linux/man/1-postqueue/">postqueue</a></b>(1) and (Postfix &gt;= 3.7) <b><a href="/docs/linux/man/1-postlog/">postlog</a></b>(1).</p> <h2>CONFIGURATION PARAMETERS</h2>

<p>Changes to <b>main.cf</b> are not picked up automatically, because <b>postlogd</b>(8) terminates only after reaching the <b>max_idle</b> time limit. Use the command &quot;<b>postfix reload</b>&quot; to speed up a change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>maillog_file (empty)</b></dt> 
<dd>The name of an optional logfile that is written by the Postfix <b>postlogd</b>(8) service.</dd> 
<dt><b>process_id (read-only)</b></dt> 
<dd>The process ID of a Postfix command or daemon process.</dd> 
<dt><b>process_name (read-only)</b></dt> 
<dd>The process name of a Postfix command or daemon process.</dd> 
<dt><b>syslog_name (see 'postconf -d' output)</b></dt> 
<dd>A prefix that is prepended to the process name in syslog records, so that, for example, &quot;smtpd&quot; becomes &quot;prefix/smtpd&quot;.</dd> 
<dt><b>service_name (read-only)</b></dt> 
<dd>The master.cf service name of a Postfix daemon process.</dd> 
<dt><b>postlogd_watchdog_timeout (10s)</b></dt> 
<dd>How much time a <b>postlogd</b>(8) process may take to process a request before it is terminated by a built-in watchdog timer.</dd>
</dl>
<p>Available in Postfix 3.9 and later:</p>
<dl> 
<dt><b>maillog_file_permissions (0600)</b></dt> 
<dd>The file access permissions that will be set when the file $maillog_file is created for the first time, or when the file is created after an existing file is rotated.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>postconf(5), configuration parameters
syslogd(8), system logging</pre> <h2>README_FILES</h2>

<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>MAILLOG_README, Postfix logging to file or stdout</pre> <h2>LICENSE</h2>

<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>This service was introduced with Postfix version 3.4.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA
Wietse Venema
porcupine.org</pre>
