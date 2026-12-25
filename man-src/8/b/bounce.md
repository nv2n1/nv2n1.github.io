---
title: "bounce(8)"
name: "bounce"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bounce/"
description: "bounce – Postfix delivery status reports"
---

<p>bounce – Postfix delivery status reports</p> <h2>SYNOPSIS</h2>
<pre><code>bounce [generic Postfix daemon options]</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8) daemon maintains per-message log files with delivery status information. Each log file is named after the queue file that it corresponds to, and is kept in a queue subdirectory named after the service name in the <b>master.cf</b> file (either <b>bounce</b>, <b>defer</b> or <b>trace</b>). This program expects to be run from the <b><a href="/docs/linux/man/8-master/">master</a></b>(8) process manager.</p>
<p>The <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8) daemon processes two types of service requests:</p>
<ul> <li>Append a recipient (non-)delivery status record to a per-message log file.</li> <li>Enqueue a delivery status notification message, with a copy of a per-message log file and of the corresponding message. When the delivery status notification message is enqueued successfully, the per-message log file is deleted.</li>
</ul>
<p>The software does a best notification effort. A non-delivery notification is sent even when the log file or the original message cannot be read.</p>
<p>Optionally, a bounce (defer, trace) client can request that the per-message log file be deleted when the requested operation fails. This is used by clients that cannot retry transactions by themselves, and that depend on retry logic in their own client.</p> <h2>STANDARDS</h2>
<pre>RFC 822 (ARPA Internet Text Messages)
RFC 2045 (Format of Internet Message Bodies)
RFC 2822 (Internet Message Format)
RFC 3462 (Delivery Status Notifications)
RFC 3464 (Delivery Status Notifications)
RFC 3834 (Auto-Submitted: message header)
RFC 5322 (Internet Message Format)
RFC 6531 (Internationalized SMTP)
RFC 6532 (Internationalized Message Format)
RFC 6533 (Internationalized Delivery Status Notifications)</pre> <h2>DIAGNOSTICS</h2><p>Problems and transactions are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8).</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>Changes to <b>main.cf</b> are picked up automatically, as <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8) processes run for only a limited amount of time. Use the command &quot;<b>postfix reload</b>&quot; to speed up a change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>2bounce_notice_recipient (postmaster)</b></dt> 
<dd>The recipient of undeliverable mail that cannot be returned to the sender.</dd> 
<dt><b>backwards_bounce_logfile_compatibility (yes)</b></dt> 
<dd>Produce additional <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8) logfile records that can be read by Postfix versions before 2.0.</dd> 
<dt><b>bounce_notice_recipient (postmaster)</b></dt> 
<dd>The recipient of postmaster notifications with the message headers of mail that Postfix did not deliver and of SMTP conversation transcripts of mail that Postfix did not receive.</dd> 
<dt><b>bounce_size_limit (50000)</b></dt> 
<dd>The maximal amount of original message text that is sent in a non-delivery notification.</dd> 
<dt><b>bounce_template_file (empty)</b></dt> 
<dd>Pathname of a configuration file with bounce message templates.</dd> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>daemon_timeout (18000s)</b></dt> 
<dd>How much time a Postfix daemon process may take to handle a request before it is terminated by a built-in watchdog timer.</dd> 
<dt><b>delay_notice_recipient (postmaster)</b></dt> 
<dd>The recipient of postmaster notifications with the message headers of mail that cannot be delivered within $delay_warning_time time units.</dd> 
<dt><b>deliver_lock_attempts (20)</b></dt> 
<dd>The maximal number of attempts to acquire an exclusive lock on a mailbox file or <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8) logfile.</dd> 
<dt><b>deliver_lock_delay (1s)</b></dt> 
<dd>The time between attempts to acquire an exclusive lock on a mailbox file or <b><a href="/docs/linux/man/8-bounce/">bounce</a></b>(8) logfile.</dd> 
<dt><b>ipc_timeout (3600s)</b></dt> 
<dd>The time limit for sending or receiving information over an internal communication channel.</dd> 
<dt><b>internal_mail_filter_classes (empty)</b></dt> 
<dd>What categories of Postfix-generated mail are subject to before-queue content inspection by non_smtpd_milters, header_checks and body_checks.</dd> 
<dt><b>mail_name (Postfix)</b></dt> 
<dd>The mail system name that is displayed in Received: headers, in the SMTP greeting banner, and in bounced mail.</dd> 
<dt><b>max_idle (100s)</b></dt> 
<dd>The maximum amount of time that an idle Postfix daemon process waits for an incoming connection before terminating voluntarily.</dd> 
<dt><b>max_use (100)</b></dt> 
<dd>The maximal number of incoming connections that a Postfix daemon process will service before terminating voluntarily.</dd> 
<dt><b>notify_classes (resource, software)</b></dt> 
<dd>The list of error classes that are reported to the postmaster.</dd> 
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
<p>Available in Postfix 3.0 and later:</p>
<dl> 
<dt><b>smtputf8_autodetect_classes (sendmail, verify)</b></dt> 
<dd>Detect that a message requires SMTPUTF8 support for the specified mail origin classes.</dd>
</dl>
<p>Available in Postfix 3.3 and later:</p>
<dl> 
<dt><b>service_name (read-only)</b></dt> 
<dd>The master.cf service name of a Postfix daemon process.</dd>
</dl>
<p>Available in Postfix 3.6 and later:</p>
<dl> 
<dt><b>enable_threaded_bounces (no)</b></dt> 
<dd>Enable non-delivery, success, and delay notifications that link to the original message by including a References: and In-Reply-To: header with the original Message-ID value.</dd>
</dl>
<p>Available in Postfix 3.7 and later:</p>
<dl> 
<dt><b>header_from_format (standard)</b></dt> 
<dd>The format of the Postfix-generated <b>From:</b> header.</dd>
</dl>
<p>Available in Postfix 3.10 and later:</p>
<dl> 
<dt><b>tls_required_enable (yes)</b></dt> 
<dd>Enable support for the &quot;TLS-Required: no&quot; message header, defined in RFC 8689.</dd>
</dl>
<p>Available in Postfix 3.11 and later:</p>
<dl> 
<dt><b>requiretls_redact_dsn (yes)</b></dt> 
<dd>When sending a delivery status notification for an original message received with the REQUIRETLS option, do not send the original message body (as if that message was received with &quot;RET=HDRS&quot;) and do not enforce REQUIRETLS (as if that message was received without REQUIRETLS).</dd>
</dl> <h2>FILES</h2>
<pre>/var/spool/postfix/bounce/* non-delivery records
/var/spool/postfix/defer/* non-delivery records
/var/spool/postfix/trace/* delivery status records</pre> <h2>SEE ALSO</h2>
<pre>bounce(5), bounce message template format
qmgr(8), queue manager
postconf(5), configuration parameters
master(5), generic daemon options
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
New York, NY 10011, USA
Wietse Venema
porcupine.org</pre>
