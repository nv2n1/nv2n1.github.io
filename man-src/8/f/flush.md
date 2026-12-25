---
title: "flush(8)"
name: "flush"
section: "8"
letter: "f"
url: "/docs/linux/man/8-flush/"
description: "flush – Postfix fast flush server"
---

<p>flush – Postfix fast flush server</p> <h2>SYNOPSIS</h2>
<pre><code>flush [generic Postfix daemon options]</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/8-flush/">flush</a></b>(8) server maintains a record of deferred mail by destination. This information is used to improve the performance of the SMTP <b>ETRN</b> request, and of its command-line equivalent, &quot;<b>sendmail -qR</b>&quot; or &quot;<b>postqueue -f</b>&quot;. This program expects to be run from the <b><a href="/docs/linux/man/8-master/">master</a></b>(8) process manager.</p>
<p>The record is implemented as a per-destination logfile with as contents the queue IDs of deferred mail. A logfile is append-only, and is truncated when delivery is requested for the corresponding destination. A destination is the part on the right-hand side of the right-most <b>@</b> in an email address.</p>
<p>Per-destination logfiles of deferred mail are maintained only for eligible destinations. The list of eligible destinations is specified with the <b>fast_flush_domains</b> configuration parameter, which defaults to <b>$relay_domains</b>.</p>
<p>This server implements the following requests:</p>
<dl> 
<dt><b>add</b><i> sitename queueid</i></dt> 
<dd>Inform the <b><a href="/docs/linux/man/8-flush/">flush</a></b>(8) server that the message with the specified queue ID is queued for the specified destination.</dd> 
<dt><b>send_site</b><i> sitename</i></dt> 
<dd>Request delivery of mail that is queued for the specified destination.</dd> 
<dt><b>send_file</b><i> queueid</i></dt> 
<dd>Request delivery of the specified deferred message.</dd> 
<dt><b>refresh</b></dt> 
<dd>Refresh non-empty per-destination logfiles that were not read in <b>$fast_flush_refresh_time</b> hours, by simulating send requests (see above) for the corresponding destinations. <p>Delete empty per-destination logfiles that were not updated in <b>$fast_flush_purge_time</b> days.</p> <p>This request completes in the background.</p> </dd> 
<dt><b>purge</b></dt> 
<dd>Do a <b>refresh</b> for all per-destination logfiles.</dd>
</dl> <h2>SECURITY</h2>
<pre></pre>
<p>The <b><a href="/docs/linux/man/8-flush/">flush</a></b>(8) server is not security-sensitive. It does not talk to the network, and it does not talk to local users. The fast flush server can run chrooted at fixed low privilege.</p> <h2>DIAGNOSTICS</h2><p>Problems and transactions are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8).</p> <h2>BUGS</h2><p>Fast flush logfiles are truncated only after a &quot;send&quot; request, not when mail is actually delivered, and therefore can accumulate outdated or redundant data. In order to maintain sanity, &quot;refresh&quot; must be executed periodically. This can be automated with a suitable wakeup timer setting in the <b>master.cf</b> configuration file.</p>
<p>Upon receipt of a request to deliver mail for an eligible destination, the <b><a href="/docs/linux/man/8-flush/">flush</a></b>(8) server requests delivery of all messages that are listed in that destination's logfile, regardless of the recipients of those messages. This is not an issue for mail that is sent to a <b>relay_domains</b> destination because such mail typically only has recipients in one domain.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>Changes to <b>main.cf</b> are picked up automatically as <b><a href="/docs/linux/man/8-flush/">flush</a></b>(8) processes run for only a limited amount of time. Use the command &quot;<b>postfix reload</b>&quot; to speed up a change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>daemon_timeout (18000s)</b></dt> 
<dd>How much time a Postfix daemon process may take to handle a request before it is terminated by a built-in watchdog timer.</dd> 
<dt><b>fast_flush_domains ($relay_domains)</b></dt> 
<dd>Optional list of destinations that are eligible for per-destination logfiles with mail that is queued to those destinations.</dd> 
<dt><b>fast_flush_refresh_time (12h)</b></dt> 
<dd>The time after which a non-empty but unread per-destination &quot;fast flush&quot; logfile needs to be refreshed.</dd> 
<dt><b>fast_flush_purge_time (7d)</b></dt> 
<dd>The time after which an empty per-destination &quot;fast flush&quot; logfile is deleted.</dd> 
<dt><b>ipc_timeout (3600s)</b></dt> 
<dd>The time limit for sending or receiving information over an internal communication channel.</dd> 
<dt><b>max_idle (100s)</b></dt> 
<dd>The maximum amount of time that an idle Postfix daemon process waits for an incoming connection before terminating voluntarily.</dd> 
<dt><b>max_use (100)</b></dt> 
<dd>The maximal number of incoming connections that a Postfix daemon process will service before terminating voluntarily.</dd> 
<dt><b>parent_domain_matches_subdomains (see 'postconf -d' output)</b></dt> 
<dd>A list of Postfix features where the pattern &quot;example.com&quot; also matches subdomains of example.com, instead of requiring an explicit &quot;.example.com&quot; pattern.</dd> 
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
</dl> <h2>FILES</h2>
<pre>/var/spool/postfix/flush, &quot;fast flush&quot; logfiles.</pre> <h2>SEE ALSO</h2>
<pre>smtpd(8), SMTP server
qmgr(8), queue manager
postconf(5), configuration parameters
master(5), generic daemon options
master(8), process manager
postlogd(8), Postfix logging
syslogd(8), system logging</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>ETRN_README, Postfix ETRN howto</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>This service was introduced with Postfix version 1.0.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
