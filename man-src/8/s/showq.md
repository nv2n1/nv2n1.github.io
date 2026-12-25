---
title: "showq(8)"
name: "showq"
section: "8"
letter: "s"
url: "/docs/linux/man/8-showq/"
description: "showq – list the Postfix mail queue"
---

<p>showq – list the Postfix mail queue</p> <h2>SYNOPSIS</h2>
<pre><code>showq [generic Postfix daemon options]</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/8-showq/">showq</a></b>(8) daemon reports the Postfix mail queue status. The output is meant to be formatted by the <a href="/docs/linux/man/1-postqueue/">postqueue</a>(1) command, as it emulates the Sendmail `mailq' command.</p>
<p>The <b><a href="/docs/linux/man/8-showq/">showq</a></b>(8) daemon can also be run in stand-alone mode by the superuser. This mode of operation is used to emulate the `mailq' command while the Postfix mail system is down.</p> <h2>SECURITY</h2>
<pre></pre>
<p>The <b><a href="/docs/linux/man/8-showq/">showq</a></b>(8) daemon can run in a chroot jail at fixed low privilege, and takes no input from the client. Its service port is accessible to local untrusted users, so the service can be susceptible to denial of service attacks.</p> <h2>STANDARDS</h2>
<pre></pre>
<p>None. The <b><a href="/docs/linux/man/8-showq/">showq</a></b>(8) daemon does not interact with the outside world.</p> <h2>DIAGNOSTICS</h2><p>Problems and transactions are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8).</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>Changes to <b>main.cf</b> are picked up automatically as <b><a href="/docs/linux/man/8-showq/">showq</a></b>(8) processes run for only a limited amount of time. Use the command &quot;<b>postfix reload</b>&quot; to speed up a change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>daemon_timeout (18000s)</b></dt> 
<dd>How much time a Postfix daemon process may take to handle a request before it is terminated by a built-in watchdog timer.</dd> 
<dt><b>duplicate_filter_limit (1000)</b></dt> 
<dd>The maximal number of addresses remembered by the address duplicate filter for <b><a href="/docs/linux/man/5-aliases/">aliases</a></b>(5) or <b><a href="/docs/linux/man/5-virtual/">virtual</a></b>(5) alias expansion, or for <b><a href="/docs/linux/man/8-showq/">showq</a></b>(8) queue displays.</dd> 
<dt><b>empty_address_recipient (MAILER-DAEMON)</b></dt> 
<dd>The recipient of mail addressed to the null address.</dd> 
<dt><b>ipc_timeout (3600s)</b></dt> 
<dd>The time limit for sending or receiving information over an internal communication channel.</dd> 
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
<p>Available in Postfix version 2.9 and later:</p>
<dl> 
<dt><b>enable_long_queue_ids (no)</b></dt> 
<dd>Enable long, non-repeating, queue IDs (queue file names).</dd>
</dl>
<p>Available in Postfix 3.3 and later:</p>
<dl> 
<dt><b>service_name (read-only)</b></dt> 
<dd>The master.cf service name of a Postfix daemon process.</dd>
</dl> <h2>FILES</h2>
<pre>/var/spool/postfix, queue directories</pre> <h2>SEE ALSO</h2>
<pre>pickup(8), local mail pickup service
cleanup(8), canonicalize and enqueue mail
qmgr(8), queue manager
postconf(5), configuration parameters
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
