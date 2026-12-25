---
title: "scache(8)"
name: "scache"
section: "8"
letter: "s"
url: "/docs/linux/man/8-scache/"
description: "scache – Postfix shared connection cache server"
---

<p>scache – Postfix shared connection cache server</p> <h2>SYNOPSIS</h2>
<pre><code>scache [generic Postfix daemon options]</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/8-scache/">scache</a></b>(8) server maintains a shared multi-connection cache. This information can be used by, for example, Postfix SMTP clients or other Postfix delivery agents.</p>
<p>The connection cache is organized into logical destination names, physical endpoint names, and connections.</p>
<p>As a specific example, logical SMTP destinations specify (transport, domain, port), and physical SMTP endpoints specify (transport, IP address, port). An SMTP connection may be saved after a successful mail transaction.</p>
<p>In the general case, one logical destination may refer to zero or more physical endpoints, one physical endpoint may be referenced by zero or more logical destinations, and one endpoint may refer to zero or more connections.</p>
<p>The exact syntax of a logical destination or endpoint name is application dependent; the <b><a href="/docs/linux/man/8-scache/">scache</a></b>(8) server does not care. A connection is stored as a file descriptor together with application-dependent information that is needed to re-activate a connection object. Again, the <b><a href="/docs/linux/man/8-scache/">scache</a></b>(8) server is completely unaware of the details of that information.</p>
<p>All information is stored with a finite time to live (ttl). The connection cache daemon terminates when no client is connected for <b>max_idle</b> time units.</p>
<p>This server implements the following requests:</p>
<dl> 
<dt><b>save_endp</b><i> ttl endpoint endpoint_properties file_descriptor</i></dt> 
<dd>Save the specified file descriptor and connection property data under the specified endpoint name. The endpoint properties are used by the client to re-activate a passivated connection object.</dd> 
<dt><b>find_endp</b><i> endpoint</i></dt> 
<dd>Look up cached properties and a cached file descriptor for the specified endpoint.</dd> 
<dt><b>save_dest</b><i> ttl destination destination_properties endpoint</i></dt> 
<dd>Save the binding between a logical destination and an endpoint under the destination name, together with destination specific connection properties. The destination properties are used by the client to re-activate a passivated connection object.</dd> 
<dt><b>find_dest</b><i> destination</i></dt> 
<dd>Look up cached destination properties, cached endpoint properties, and a cached file descriptor for the specified logical destination.</dd>
</dl> <h2>SECURITY</h2>
<pre></pre>
<p>The <b><a href="/docs/linux/man/8-scache/">scache</a></b>(8) server is not security-sensitive. It does not talk to the network, and it does not talk to local users. The <b><a href="/docs/linux/man/8-scache/">scache</a></b>(8) server can run chrooted at fixed low privilege.</p>
<p>The <b><a href="/docs/linux/man/8-scache/">scache</a></b>(8) server is not a trusted process. It must not be used to store information that is security sensitive.</p> <h2>DIAGNOSTICS</h2><p>Problems and transactions are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8).</p> <h2>BUGS</h2><p>The session cache cannot be shared among multiple machines.</p>
<p>When a connection expires from the cache, it is closed without the appropriate protocol specific handshake.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>Changes to <b>main.cf</b> are picked up automatically as <b><a href="/docs/linux/man/8-scache/">scache</a></b>(8) processes run for only a limited amount of time. Use the command &quot;<b>postfix reload</b>&quot; to speed up a change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p> <h2>RESOURCE CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>connection_cache_ttl_limit (2s)</b></dt> 
<dd>The maximal time-to-live value that the <b><a href="/docs/linux/man/8-scache/">scache</a></b>(8) connection cache server allows.</dd> 
<dt><b>connection_cache_status_update_time (600s)</b></dt> 
<dd>How frequently the <b><a href="/docs/linux/man/8-scache/">scache</a></b>(8) server logs usage statistics with connection cache hit and miss rates for logical destinations and for physical endpoints.</dd>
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
<dt><b>process_id (read-only)</b></dt> 
<dd>The process ID of a Postfix command or daemon process.</dd> 
<dt><b>process_name (read-only)</b></dt> 
<dd>The process name of a Postfix command or daemon process.</dd> 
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
<pre>smtp(8), SMTP client
postconf(5), configuration parameters
master(8), process manager
postlogd(8), Postfix logging
syslogd(8), system logging</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>CONNECTION_CACHE_README, Postfix connection cache</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>This service was introduced with Postfix version 2.2.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
