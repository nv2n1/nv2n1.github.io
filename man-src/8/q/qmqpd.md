---
title: "qmqpd(8)"
name: "qmqpd"
section: "8"
letter: "q"
url: "/docs/linux/man/8-qmqpd/"
description: "qmqpd – Postfix QMQP server"
---

<p>qmqpd – Postfix QMQP server</p> <h2>SYNOPSIS</h2>
<pre><code>qmqpd [generic Postfix daemon options]</code></pre><h2>DESCRIPTION</h2><p>The Postfix QMQP server receives one message per connection. Each message is piped through the <b><a href="/docs/linux/man/8-cleanup/">cleanup</a></b>(8) daemon, and is placed into the <b>incoming</b> queue as one single queue file. The program expects to be run from the <b><a href="/docs/linux/man/8-master/">master</a></b>(8) process manager.</p>
<p>The QMQP server implements one access policy: only explicitly authorized client hosts are allowed to use the service.</p> <h2>SECURITY</h2>
<pre></pre>
<p>The QMQP server is moderately security-sensitive. It talks to QMQP clients and to DNS servers on the network. The QMQP server can be run chrooted at fixed low privilege.</p> <h2>DIAGNOSTICS</h2><p>Problems and transactions are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8).</p> <h2>BUGS</h2><p>The QMQP protocol provides only one server reply per message delivery. It is therefore not possible to reject individual recipients.</p>
<p>The QMQP protocol requires the server to receive the entire message before replying. If a message is malformed, or if any netstring component is longer than acceptable, Postfix replies immediately and closes the connection. It is left up to the client to handle the situation.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>Changes to <b>main.cf</b> are picked up automatically, as <b><a href="/docs/linux/man/8-qmqpd/">qmqpd</a></b>(8) processes run for only a limited amount of time. Use the command &quot;<b>postfix reload</b>&quot; to speed up a change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p> <h2>CONTENT INSPECTION CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>content_filter (empty)</b></dt> 
<dd>After the message is queued, send the entire message to the specified <i>transport:destination</i>.</dd> 
<dt><b>receive_override_options (empty)</b></dt> 
<dd>Enable or disable recipient validation, built-in content filtering, or address mapping.</dd>
</dl> <h2>SMTPUTF8 CONTROLS</h2>
<pre></pre>
<p>Preliminary SMTPUTF8 support is introduced with Postfix 3.0.</p>
<dl> 
<dt><b>smtputf8_enable (yes)</b></dt> 
<dd>Enable preliminary SMTPUTF8 support for the protocols described in RFC 6531, RFC 6532, and RFC 6533.</dd> 
<dt><b>smtputf8_autodetect_classes (sendmail, verify)</b></dt> 
<dd>Detect that a message requires SMTPUTF8 support for the specified mail origin classes.</dd>
</dl>
<p>Available in Postfix version 3.2 and later:</p>
<dl> 
<dt><b>enable_idna2003_compatibility (no)</b></dt> 
<dd>Enable 'transitional' compatibility between IDNA2003 and IDNA2008, when converting UTF-8 domain names to/from the ASCII form that is used for DNS lookups.</dd>
</dl> <h2>RESOURCE AND RATE CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>line_length_limit (2048)</b></dt> 
<dd>Upon input, long lines are chopped up into pieces of at most this length; upon delivery, long lines are reconstructed.</dd> 
<dt><b>hopcount_limit (50)</b></dt> 
<dd>The maximal number of Received: message headers that is allowed in the primary message headers.</dd> 
<dt><b>message_size_limit (10240000)</b></dt> 
<dd>The maximal size in bytes of a message, including envelope information.</dd> 
<dt><b>qmqpd_timeout (300s)</b></dt> 
<dd>The time limit for sending or receiving information over the network.</dd>
</dl> <h2>TROUBLE SHOOTING CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>debug_peer_level (2)</b></dt> 
<dd>The increment in verbose logging level when a nexthop destination, remote client or server name or network address matches a pattern given with the debug_peer_list parameter.</dd> 
<dt><b>debug_peer_list (empty)</b></dt> 
<dd>Optional list of nexthop destination, remote client or server name or network address patterns that, if matched, cause the verbose logging level to increase by the amount specified in $debug_peer_level.</dd> 
<dt><b>soft_bounce (no)</b></dt> 
<dd>Safety net to keep mail queued that would otherwise be returned to the sender.</dd>
</dl> <h2>TARPIT CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>qmqpd_error_delay (1s)</b></dt> 
<dd>How long the Postfix QMQP server will pause before sending a negative reply to the remote QMQP client.</dd>
</dl> <h2>MISCELLANEOUS CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>daemon_timeout (18000s)</b></dt> 
<dd>How much time a Postfix daemon process may take to handle a request before it is terminated by a built-in watchdog timer.</dd> 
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
<dt><b>qmqpd_authorized_clients (empty)</b></dt> 
<dd>What remote QMQP clients are allowed to connect to the Postfix QMQP server port.</dd> 
<dt><b>queue_directory (see 'postconf -d' output)</b></dt> 
<dd>The location of the Postfix top-level queue directory.</dd> 
<dt><b>syslog_facility (mail)</b></dt> 
<dd>The syslog facility of Postfix logging.</dd> 
<dt><b>syslog_name (see 'postconf -d' output)</b></dt> 
<dd>A prefix that is prepended to the process name in syslog records, so that, for example, &quot;smtpd&quot; becomes &quot;prefix/smtpd&quot;.</dd> 
<dt><b>verp_delimiter_filter (-=+)</b></dt> 
<dd>The characters Postfix accepts as VERP delimiter characters on the Postfix <b><a href="/docs/linux/man/1-sendmail/">sendmail</a></b>(1) command line and in SMTP commands.</dd>
</dl>
<p>Available in Postfix version 2.5 and later:</p>
<dl> 
<dt><b>qmqpd_client_port_logging (no)</b></dt> 
<dd>Enable logging of the remote QMQP client port in addition to the hostname and IP address.</dd>
</dl>
<p>Available in Postfix 3.3 and later:</p>
<dl> 
<dt><b>service_name (read-only)</b></dt> 
<dd>The master.cf service name of a Postfix daemon process.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>https://cr.yp.to/proto/qmqp.html, QMQP protocol
cleanup(8), message canonicalization
master(8), process manager
postlogd(8), Postfix logging
syslogd(8), system logging</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>QMQP_README, Postfix ezmlm-idx howto.</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>The qmqpd service was introduced with Postfix version 1.1.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
