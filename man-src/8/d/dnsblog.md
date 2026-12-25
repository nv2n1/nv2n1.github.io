---
title: "dnsblog(8)"
name: "dnsblog"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnsblog/"
description: "dnsblog – Postfix DNS allow/denylist logger"
---

<p>dnsblog – Postfix DNS allow/denylist logger</p> <h2>SYNOPSIS</h2>
<pre><code>dnsblog [generic Postfix daemon options]</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/8-dnsblog/">dnsblog</a></b>(8) server implements an ad-hoc DNS allow/denylist lookup service. This may eventually be replaced by an UDP client that is built directly into the <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) server.</p> <h2>PROTOCOL</h2>
<pre></pre>
<p>With each connection, the <b><a href="/docs/linux/man/8-dnsblog/">dnsblog</a></b>(8) server receives a DNS allow/denylist domain name, an IP address, and an ID. If the IP address is listed under the DNS allow/denylist, the <b><a href="/docs/linux/man/8-dnsblog/">dnsblog</a></b>(8) server logs the match and replies with the query arguments plus an address list with the resulting IP addresses, separated by whitespace, and the reply TTL. Otherwise it replies with the query arguments plus an empty address list and the reply TTL; the reply TTL is -1 if there is no reply, or a negative reply that contains no SOA record. Finally, the <b><a href="/docs/linux/man/8-dnsblog/">dnsblog</a></b>(8) server closes the connection.</p> <h2>DIAGNOSTICS</h2><p>Problems and transactions are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8).</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>Changes to <b>main.cf</b> are picked up automatically, as <b><a href="/docs/linux/man/8-dnsblog/">dnsblog</a></b>(8) processes run for only a limited amount of time. Use the command &quot;<b>postfix reload</b>&quot; to speed up a change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>daemon_timeout (18000s)</b></dt> 
<dd>How much time a Postfix daemon process may take to handle a request before it is terminated by a built-in watchdog timer.</dd> 
<dt><b>postscreen_dnsbl_sites (empty)</b></dt> 
<dd>Optional list of patterns with DNS allow/denylist domains, filters and weight factors.</dd> 
<dt><b>ipc_timeout (3600s)</b></dt> 
<dd>The time limit for sending or receiving information over an internal communication channel.</dd> 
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
<pre>smtpd(8), Postfix SMTP server
postconf(5), configuration parameters
postlogd(8), Postfix logging
syslogd(8), system logging</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>This service was introduced with Postfix version 2.8.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
