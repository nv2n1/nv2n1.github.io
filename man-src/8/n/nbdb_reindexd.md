---
title: "nbdb_reindexd(8)"
name: "nbdb_reindexd"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nbdb_reindexd/"
description: "nbdb_reindexd – Postfix non-Berkeley-DB migration"
---

<p>nbdb_reindexd – Postfix non-Berkeley-DB migration</p> <h2>SYNOPSIS</h2>
<pre><code>nbdb_reindexd [generic Postfix daemon options]</code></pre><h2>DESCRIPTION</h2><p><i>NOTE: This service should be enabled only temporarily to</i> <i>generate most of the non-Berkeley-DB indexed files that Postfix</i> <i>needs. Leaving this service enabled may expose the system to</i> <i>privilege-escalation attacks.</i></p>
<p>The nbdb_reindexd(8) server handles requests to generate a non-Berkeley-DB indexed database file for an existing Berkeley DB database (example: &quot;hash:/path/to/file&quot; or &quot;btree:/path/to/file&quot;). It implements the service by running the <a href="/docs/linux/man/1-postmap/">postmap</a>(1) or <a href="/docs/linux/man/1-postalias/">postalias</a>(1) command with appropriate privileges.</p>
<p>The service reports a success status when the non-Berkeley-DB indexed file already exists. This can happen when multiple clients make the same request. When one request is completed successfully, the service also reports success for the other requests.</p>
<p>This service enforces the following safety policy:</p>
<ul> <li>The legacy Berkeley DB indexed file must exist (file name ends in &quot;.db&quot;). The nbdb_reindexd(8) service will use the owner&quot;s (uid, gid) of this file, when it runs <a href="/docs/linux/man/1-postmap/">postmap</a>(1) or <a href="/docs/linux/man/1-postalias/">postalias</a>(1). It also uses the (uid,gid) for a number of safety checks as described next.</li> <li>The non-indexed source file must exist (file name without &quot;.db&quot; suffix). This file is needed as input for <a href="/docs/linux/man/1-postmap/">postmap</a>(1) or <a href="/docs/linux/man/1-postalias/">postalias</a>(1). The file must be owned by &quot;root&quot; or by the above uid, and must not allow &quot;group&quot; or &quot;other&quot; write access.</li> <li>The parent directory must be owned by &quot;root&quot; or by the above uid, and it must not allow &quot;group&quot; or &quot;other&quot; write access.</li> <li>Additionally, the &quot;non_bdb_migration_allow_root_prefixes&quot; parameter limits the source file directory prefixes that are allowed when this service needs to run <a href="/docs/linux/man/1-postmap/">postmap</a>(1) or <a href="/docs/linux/man/1-postalias/">postalias</a>(1) with &quot;root&quot; privileges.</li> <li>A similar parameter, &quot;non_bdb_migration_allow_user_prefixes&quot;, limits the source file directory prefixes that are allowed when this service needs to run <a href="/docs/linux/man/1-postmap/">postmap</a>(1) or <a href="/docs/linux/man/1-postalias/">postalias</a>(1) as an unprivileged user.</li>
</ul> <h2>SECURITY</h2>

<p>The nbdb_reindexd(8) server is security sensitive. It accepts requests only from processes that can access sockets under $queue_directory/private (i.e., processes that run with &quot;root&quot; or &quot;mail_owner&quot; (usually, postfix) privileges).</p>
<p>The threat is therefore a corrupted Postfix daemon process that wants to elevate privileges, by sending requests with crafted pathnames, and racing against the service by quickly swapping files or directories, hoping that Postfix will be tricked to overwrite a sensitive file with attacker-controlled data.</p>
<p>When the service runs <a href="/docs/linux/man/1-postmap/">postmap</a>(1) or <a href="/docs/linux/man/1-postalias/">postalias</a>(1) as &quot;root&quot;, such racing attacks should not be possible if non_bdb_migration_allow_root_prefixes specifies only prefixes that are already trusted.</p>
<p>This service could block all requests with crafted pathnames, if given complete information about all lookup tables that are referenced through Postfix configuration files. Unfortunately that information was not available at the time that this program was needed.</p> <h2>DIAGNOSTICS</h2><p>Problems and transactions are logged to syslogd(8) or postlogd(8). If an attempt to create an index file fails, this service will attempt to delete the incomplete file.</p> <h2>CONFIGURATION PARAMETERS</h2>

<p>Changes to main.cf are not picked up automatically, as nbdb_reindexd(8) processes are long-lived. Use the command &quot;postfix reload&quot; after a configuration change.</p>
<p>The text below provides only a parameter summary. See <a href="/docs/linux/man/5-postconf/">postconf</a>(5) for more details including examples.</p> <h2>SERVICE-SPECIFIC CONTROLS</h2>

<dl> 
<dt><b>non_bdb_migration_level (disable)</b></dt> 
<dd>The non-Berkeley-DB migration service level.</dd> 
<dt><b>non_bdb_migration_allow_root_prefixes (see 'postconf -d non_bdb_migration_allow_root_prefixes' output)</b></dt> 
<dd>A list of trusted pathname prefixes that must be matched when the non-Berkeley-DB migration service (<b>nbdb_reindexd</b>(8)) needs to run <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) or <b><a href="/docs/linux/man/1-postalias/">postalias</a></b>(1) commands with &quot;root&quot; privilege.</dd> 
<dt><b>non_bdb_migration_allow_user_prefixes (see 'postconf -d non_bdb_migration_allow_user_prefixes' output)</b></dt> 
<dd>A list of trusted pathname prefixes that must be matched when the non-Berkeley-DB migration service (<b>nbdb_reindexd</b>(8)) needs to run <b><a href="/docs/linux/man/1-postmap/">postmap</a></b>(1) or <b><a href="/docs/linux/man/1-postalias/">postalias</a></b>(1) commands with non-root privilege.</dd>
</dl> <h2>MISCELLANEOUS CONTROLS</h2>

<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>process_id (read-only)</b></dt> 
<dd>The process ID of a Postfix command or daemon process.</dd> 
<dt><b>process_name (read-only)</b></dt> 
<dd>The process name of a Postfix command or daemon process.</dd> 
<dt><b>syslog_facility (mail)</b></dt> 
<dd>The syslog facility of Postfix logging.</dd> 
<dt><b>syslog_name (see 'postconf -d' output)</b></dt> 
<dd>A prefix that is prepended to the process name in syslog records, so that, for example, &quot;smtpd&quot; becomes &quot;prefix/smtpd&quot;.</dd> 
<dt><b>service_name (read-only)</b></dt> 
<dd>The master.cf service name of a Postfix daemon process.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>postfix-non-bdb(1), migration management
postconf(5), configuration parameters
postlogd(8), Postfix logging
syslogd(8), system logging</pre> <h2>README FILES</h2>

<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>NON_BERKELEYDB_README, Non-Berkeley-DB migration guide</pre> <h2>LICENSE</h2>

<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>This service was introduced with Postfix version 3.11.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
porcupine.org</pre>
