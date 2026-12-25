---
title: "anvil(8)"
name: "anvil"
section: "8"
letter: "a"
url: "/docs/linux/man/8-anvil/"
description: "anvil – Postfix session count and request rate control"
---

<p>anvil – Postfix session count and request rate control</p> <h2>SYNOPSIS</h2>
<pre><code>anvil [generic Postfix daemon options]</code></pre><h2>DESCRIPTION</h2><p>The Postfix <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server maintains statistics about client connection counts or client request rates. This information can be used to defend against clients that hammer a server with either too many simultaneous sessions, or with too many successive requests within a configurable time interval. This server is designed to run under control by the Postfix <b><a href="/docs/linux/man/8-master/">master</a></b>(8) server.</p>
<p>In the following text, <b>ident</b> specifies a (service, client) combination. The exact syntax of that information is application-dependent; the <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server does not care.</p> <h2>CONNECTION COUNT/RATE CONTROL</h2>
<pre></pre>
<p>To register a new connection send the following request to the <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server:</p>

<pre>    <b>request=connect</b>
    <b>ident=</b><i>string</i></pre>
<p>The <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server answers with the number of simultaneous connections and the number of connections per unit time for the (service, client) combination specified with <b>ident</b>:</p>

<pre>    <b>status=0</b>
    <b>count=</b><i>number</i>
    <b>rate=</b><i>number</i></pre>
<p>To register a disconnect event send the following request to the <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server:</p>

<pre>    <b>request=disconnect</b>
    <b>ident=</b><i>string</i></pre>
<p>The <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server replies with:</p>

<pre>    <b>status=0</b></pre> <h2>MESSAGE RATE CONTROL</h2>
<pre></pre>
<p>To register a message delivery request send the following request to the <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server:</p>

<pre>    <b>request=message</b>
    <b>ident=</b><i>string</i></pre>
<p>The <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server answers with the number of message delivery requests per unit time for the (service, client) combination specified with <b>ident</b>:</p>

<pre>    <b>status=0</b>
    <b>rate=</b><i>number</i></pre> <h2>RECIPIENT RATE CONTROL</h2>
<pre></pre>
<p>To register a recipient request send the following request to the <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server:</p>

<pre>    <b>request=recipient</b>
    <b>ident=</b><i>string</i></pre>
<p>The <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server answers with the number of recipient addresses per unit time for the (service, client) combination specified with <b>ident</b>:</p>

<pre>    <b>status=0</b>
    <b>rate=</b><i>number</i></pre> <h2>TLS SESSION NEGOTIATION RATE CONTROL</h2>
<pre></pre>
<p>The features described in this section are available with Postfix 2.3 and later.</p>
<p>To register a request for a new (i.e. not cached) TLS session send the following request to the <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server:</p>

<pre>    <b>request=newtls</b>
    <b>ident=</b><i>string</i></pre>
<p>The <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server answers with the number of new TLS session requests per unit time for the (service, client) combination specified with <b>ident</b>:</p>

<pre>    <b>status=0</b>
    <b>rate=</b><i>number</i></pre>
<p>To retrieve new TLS session request rate information without updating the counter information, send:</p>

<pre>    <b>request=newtls_report</b>
    <b>ident=</b><i>string</i></pre>
<p>The <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server answers with the number of new TLS session requests per unit time for the (service, client) combination specified with <b>ident</b>:</p>

<pre>    <b>status=0</b>
    <b>rate=</b><i>number</i></pre> <h2>AUTH RATE CONTROL</h2>
<pre></pre>
<p>To register an AUTH request send the following request to the <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server:</p>

<pre>    <b>request=auth</b>
    <b>ident=</b><i>string</i></pre>
<p>The <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server answers with the number of auth requests per unit time for the (service, client) combination specified with <b>ident</b>:</p>

<pre>    <b>status=0</b>
    <b>rate=</b><i>number</i></pre> <h2>SECURITY</h2>
<pre></pre>
<p>The <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server does not talk to the network or to local users, and can run chrooted at fixed low privilege.</p>
<p>The <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server maintains an in-memory table with information about recent clients requests. No persistent state is kept because standard system library routines are not sufficiently robust for update-intensive applications.</p>
<p>Although the in-memory state is kept only temporarily, this may require a lot of memory on systems that handle connections from many remote clients. To reduce memory usage, reduce the time unit over which state is kept.</p> <h2>DIAGNOSTICS</h2><p>Problems and transactions are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8).</p>
<p>Upon exit, and every <b>anvil_status_update_time</b> seconds, the server logs the maximal count and rate values measured, together with (service, client) information and the time of day associated with those events. In order to avoid unnecessary overhead, no measurements are done for activity that isn't concurrency limited or rate limited.</p> <h2>BUGS</h2><p>Systems behind network address translating routers or proxies appear to have the same client address and can run into connection count and/or rate limits falsely.</p>
<p>In this preliminary implementation, a count (or rate) limited server process can have only one remote client at a time. If a server process reports multiple simultaneous clients, state is kept only for the last reported client.</p>
<p>The <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server automatically discards client request information after it expires. To prevent the <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) server from discarding client request rate information too early or too late, a rate limited service should always register connect/disconnect events even when it does not explicitly limit them.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>On low-traffic mail systems, changes to <b>main.cf</b> are picked up automatically as <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) processes run for only a limited amount of time. On other mail systems, use the command &quot;<b>postfix reload</b>&quot; to speed up a change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>anvil_rate_time_unit (60s)</b></dt> 
<dd>The time unit over which client connection rates and other rates are calculated.</dd> 
<dt><b>anvil_status_update_time (600s)</b></dt> 
<dd>How frequently the <b><a href="/docs/linux/man/8-anvil/">anvil</a></b>(8) connection and rate limiting server logs peak usage information.</dd> 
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
master(5), generic daemon options</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>TUNING_README, performance tuning</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>The anvil service is available in Postfix 2.2 and later.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
