---
title: "verify(8)"
name: "verify"
section: "8"
letter: "v"
url: "/docs/linux/man/8-verify/"
description: "verify – Postfix address verification server"
---

<p>verify – Postfix address verification server</p> <h2>SYNOPSIS</h2>
<pre><code>verify [generic Postfix daemon options]</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) address verification server maintains a record of what recipient addresses are known to be deliverable or undeliverable.</p>
<p>Addresses are verified by injecting probe messages into the Postfix queue. Probe messages are run through all the routing and rewriting machinery except for final delivery, and are discarded rather than being deferred or bounced.</p>
<p>Address verification relies on the answer from the nearest MTA for the specified address, and will therefore not detect all undeliverable addresses.</p>
<p>The <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) server is designed to run under control by the Postfix master server. It maintains an optional persistent database. To avoid being interrupted by &quot;postfix stop&quot; in the middle of a database update, the process runs in a separate process group.</p>
<p>The <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) server implements the following requests:</p>
<dl> 
<dt><b>update</b><i> address status text</i></dt> 
<dd>Update the status and text of the specified address.</dd> 
<dt><b>query</b><i> address</i></dt> 
<dd>Look up the <i>status</i> and <i>text</i> for the specified <i>address</i>. If the status is unknown, a probe is sent and an &quot;in progress&quot; status is returned.</dd>
</dl> <h2>SECURITY</h2>
<pre></pre>
<p>The address verification server is not security-sensitive. It does not talk to the network, and it does not talk to local users. The verify server can run chrooted at fixed low privilege.</p>
<p>The address verification server can be coerced to store unlimited amounts of garbage. Limiting the cache expiry time trades one problem (disk space exhaustion) for another one (poor response time to client requests).</p>
<p>With Postfix version 2.5 and later, the <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) server no longer uses root privileges when opening the <b>address_verify_map</b> cache file. The file should now be stored under the Postfix-owned <b>data_directory</b>. As a migration aid, an attempt to open a cache file under a non-Postfix directory is redirected to the Postfix-owned <b>data_directory</b>, and a warning is logged.</p> <h2>DIAGNOSTICS</h2><p>Problems and transactions are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8).</p> <h2>BUGS</h2><p>Address verification probe messages add additional traffic to the mail queue. Recipient verification may cause an increased load on down-stream servers in the case of a dictionary attack or a flood of backscatter bounces. Sender address verification may cause your site to be denylisted by some providers.</p>
<p>If the persistent database ever gets corrupted then the world comes to an end and human intervention is needed. This violates a basic Postfix principle.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>Changes to <b>main.cf</b> are not picked up automatically, as <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) processes are long-lived. Use the command &quot;<b>postfix reload</b>&quot; after a configuration change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p> <h2>PROBE MESSAGE CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>address_verify_sender ($double_bounce_sender)</b></dt> 
<dd>The sender address to use in address verification probes; prior to Postfix 2.5 the default was &quot;postmaster&quot;.</dd>
</dl>
<p>Available with Postfix 2.9 and later:</p>
<dl> 
<dt><b>address_verify_sender_ttl (0s)</b></dt> 
<dd>The time between changes in the time-dependent portion of address verification probe sender addresses.</dd>
</dl> <h2>CACHE CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>address_verify_map (see 'postconf -d' output)</b></dt> 
<dd>Lookup table for persistent address verification status storage.</dd> 
<dt><b>address_verify_positive_expire_time (31d)</b></dt> 
<dd>The time after which a successful probe expires from the address verification cache.</dd> 
<dt><b>address_verify_positive_refresh_time (7d)</b></dt> 
<dd>The time after which a successful address verification probe needs to be refreshed.</dd> 
<dt><b>address_verify_negative_cache (yes)</b></dt> 
<dd>Enable caching of failed address verification probe results.</dd> 
<dt><b>address_verify_negative_expire_time (3d)</b></dt> 
<dd>The time after which a failed probe expires from the address verification cache.</dd> 
<dt><b>address_verify_negative_refresh_time (3h)</b></dt> 
<dd>The time after which a failed address verification probe needs to be refreshed.</dd>
</dl>
<p>Available with Postfix 2.7 and later:</p>
<dl> 
<dt><b>address_verify_cache_cleanup_interval (12h)</b></dt> 
<dd>The amount of time between <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) address verification database cleanup runs.</dd>
</dl> <h2>PROBE MESSAGE ROUTING CONTROLS</h2>
<pre></pre>
<p>By default, probe messages are delivered via the same route as regular messages. The following parameters can be used to override specific message routing mechanisms.</p>
<dl> 
<dt><b>address_verify_relayhost ($relayhost)</b></dt> 
<dd>Overrides the relayhost parameter setting for address verification probes.</dd> 
<dt><b>address_verify_transport_maps ($transport_maps)</b></dt> 
<dd>Overrides the transport_maps parameter setting for address verification probes.</dd> 
<dt><b>address_verify_local_transport ($local_transport)</b></dt> 
<dd>Overrides the local_transport parameter setting for address verification probes.</dd> 
<dt><b>address_verify_virtual_transport ($virtual_transport)</b></dt> 
<dd>Overrides the virtual_transport parameter setting for address verification probes.</dd> 
<dt><b>address_verify_relay_transport ($relay_transport)</b></dt> 
<dd>Overrides the relay_transport parameter setting for address verification probes.</dd> 
<dt><b>address_verify_default_transport ($default_transport)</b></dt> 
<dd>Overrides the default_transport parameter setting for address verification probes.</dd>
</dl>
<p>Available in Postfix 2.3 and later:</p>
<dl> 
<dt><b>address_verify_sender_dependent_relayhost_maps ($sender_dependent_relayhost_maps)</b></dt> 
<dd>Overrides the sender_dependent_relayhost_maps parameter setting for address verification probes.</dd>
</dl>
<p>Available in Postfix 2.7 and later:</p>
<dl> 
<dt><b>address_verify_sender_dependent_default_transport_maps ($sender_dependent_default_transport_maps)</b></dt> 
<dd>Overrides the sender_dependent_default_transport_maps parameter setting for address verification probes.</dd>
</dl> <h2>SMTPUTF8 CONTROLS</h2>
<pre></pre>
<p>Preliminary SMTPUTF8 support is introduced with Postfix 3.0.</p>
<dl> 
<dt><b>smtputf8_autodetect_classes (sendmail, verify)</b></dt> 
<dd>Detect that a message requires SMTPUTF8 support for the specified mail origin classes.</dd>
</dl>
<p>Available in Postfix version 3.2 and later:</p>
<dl> 
<dt><b>enable_idna2003_compatibility (no)</b></dt> 
<dd>Enable 'transitional' compatibility between IDNA2003 and IDNA2008, when converting UTF-8 domain names to/from the ASCII form that is used for DNS lookups.</dd>
</dl> <h2>MISCELLANEOUS CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>daemon_timeout (18000s)</b></dt> 
<dd>How much time a Postfix daemon process may take to handle a request before it is terminated by a built-in watchdog timer.</dd> 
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
cleanup(8), enqueue Postfix message
postconf(5), configuration parameters
postlogd(8), Postfix logging
syslogd(8), system logging</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>ADDRESS_VERIFICATION_README, address verification howto</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>This service was introduced with Postfix version 2.1.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
