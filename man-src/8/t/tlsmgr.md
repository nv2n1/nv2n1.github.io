---
title: "tlsmgr(8)"
name: "tlsmgr"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tlsmgr/"
description: "tlsmgr – Postfix TLS session cache and PRNG manager"
---

<p>tlsmgr – Postfix TLS session cache and PRNG manager</p> <h2>SYNOPSIS</h2>
<pre><code>tlsmgr [generic Postfix daemon options]</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) manages the Postfix TLS session caches. It stores and retrieves cache entries on request by <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8) and <b><a href="/docs/linux/man/8-smtp/">smtp</a></b>(8) processes, and periodically removes entries that have expired.</p>
<p>The <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) also manages the PRNG (pseudo random number generator) pool. It answers queries by the <b><a href="/docs/linux/man/8-smtpd/">smtpd</a></b>(8) and <b><a href="/docs/linux/man/8-smtp/">smtp</a></b>(8) processes to seed their internal PRNG pools.</p>
<p>The <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8)'s PRNG pool is initially seeded from an external source (EGD, /dev/urandom, or regular file). It is updated at configurable pseudo-random intervals with data from the external source. It is updated periodically with data from TLS session cache entries and with the time of day, and is updated with the time of day whenever a process requests <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) service.</p>
<p>The <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) saves the PRNG state to an exchange file periodically and when the process terminates, and reads the exchange file when initializing its PRNG.</p> <h2>SECURITY</h2>
<pre></pre>
<p>The <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) is not security-sensitive. The code that maintains the external and internal PRNG pools does not &quot;trust&quot; the data that it manipulates, and the code that maintains the TLS session cache does not touch the contents of the cached entries, except for seeding its internal PRNG pool.</p>
<p>The <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) can be run chrooted and with reduced privileges. At process startup it connects to the entropy source and exchange file, and creates or truncates the optional TLS session cache files.</p>
<p>With Postfix version 2.5 and later, the <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) no longer uses root privileges when opening cache files. These files should now be stored under the Postfix-owned <b>data_directory</b>. As a migration aid, an attempt to open a cache file under a non-Postfix directory is redirected to the Postfix-owned <b>data_directory</b>, and a warning is logged.</p> <h2>DIAGNOSTICS</h2><p>Problems and transactions are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8).</p> <h2>BUGS</h2><p>There is no automatic means to limit the number of entries in the TLS session caches and/or the size of the TLS cache files.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>Changes to <b>main.cf</b> are not picked up automatically, because <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) is a persistent processes. Use the command &quot;<b>postfix reload</b>&quot; after a configuration change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p> <h2>TLS SESSION CACHE</h2>
<pre></pre>
<dl> 
<dt><b>lmtp_tls_loglevel (0)</b></dt> 
<dd>The LMTP-specific version of the smtp_tls_loglevel configuration parameter.</dd> 
<dt><b>lmtp_tls_session_cache_database (empty)</b></dt> 
<dd>The LMTP-specific version of the smtp_tls_session_cache_database configuration parameter.</dd> 
<dt><b>lmtp_tls_session_cache_timeout (3600s)</b></dt> 
<dd>The LMTP-specific version of the smtp_tls_session_cache_timeout configuration parameter.</dd> 
<dt><b>smtp_tls_loglevel (0)</b></dt> 
<dd>Enable additional Postfix SMTP client logging of TLS activity.</dd> 
<dt><b>smtp_tls_session_cache_database (empty)</b></dt> 
<dd>Name of the file containing the optional Postfix SMTP client TLS session cache.</dd> 
<dt><b>smtp_tls_session_cache_timeout (3600s)</b></dt> 
<dd>The expiration time of Postfix SMTP client TLS session cache information.</dd> 
<dt><b>smtpd_tls_loglevel (0)</b></dt> 
<dd>Enable additional Postfix SMTP server logging of TLS activity.</dd> 
<dt><b>smtpd_tls_session_cache_database (empty)</b></dt> 
<dd>Name of the file containing the optional Postfix SMTP server TLS session cache.</dd> 
<dt><b>smtpd_tls_session_cache_timeout (3600s)</b></dt> 
<dd>The expiration time of Postfix SMTP server TLS session cache information.</dd>
</dl> <h2>PSEUDO RANDOM NUMBER GENERATOR</h2>
<pre></pre>
<dl> 
<dt><b>tls_random_source (see 'postconf -d' output)</b></dt> 
<dd>The external entropy source for the in-memory <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) pseudo random number generator (PRNG) pool.</dd> 
<dt><b>tls_random_bytes (32)</b></dt> 
<dd>The number of bytes that <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) reads from $tls_random_source when (re)seeding the in-memory pseudo random number generator (PRNG) pool.</dd> 
<dt><b>tls_random_exchange_name (see 'postconf -d' output)</b></dt> 
<dd>Name of the pseudo random number generator (PRNG) state file that is maintained by <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8).</dd> 
<dt><b>tls_random_prng_update_period (3600s)</b></dt> 
<dd>The time between attempts by <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) to save the state of the pseudo random number generator (PRNG) to the file specified with $tls_random_exchange_name.</dd> 
<dt><b>tls_random_reseed_period (3600s)</b></dt> 
<dd>The maximal time between attempts by <b><a href="/docs/linux/man/8-tlsmgr/">tlsmgr</a></b>(8) to re-seed the in-memory pseudo random number generator (PRNG) pool from external sources.</dd>
</dl> <h2>MISCELLANEOUS CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>data_directory (see 'postconf -d' output)</b></dt> 
<dd>The directory with Postfix-writable data files (for example: caches, pseudo-random numbers).</dd> 
<dt><b>daemon_timeout (18000s)</b></dt> 
<dd>How much time a Postfix daemon process may take to handle a request before it is terminated by a built-in watchdog timer.</dd> 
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
<pre>smtp(8), Postfix SMTP client
smtpd(8), Postfix SMTP server
postconf(5), configuration parameters
master(5), generic daemon options
master(8), process manager
postlogd(8), Postfix logging
syslogd(8), system logging</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>TLS_README, Postfix TLS configuration and operation</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>This service was introduced with Postfix version 2.2.</p> <h2>AUTHOR(S)</h2>
<pre>Lutz Jaenicke
BTU Cottbus
Allgemeine Elektrotechnik
Universitaetsplatz 3-4
D-03044 Cottbus, Germany
Adapted by:
Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
