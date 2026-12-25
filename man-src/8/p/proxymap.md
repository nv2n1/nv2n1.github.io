---
title: "proxymap(8)"
name: "proxymap"
section: "8"
letter: "p"
url: "/docs/linux/man/8-proxymap/"
description: "proxymap – Postfix lookup table proxy server"
---

<p>proxymap – Postfix lookup table proxy server</p> <h2>SYNOPSIS</h2>
<pre><code>proxymap [generic Postfix daemon options]</code></pre><h2>DESCRIPTION</h2><p>The <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) server provides read-only or read-write table lookup service to Postfix processes. These services are implemented with distinct service names: <b>proxymap</b> and <b>proxywrite</b>, respectively. The purpose of these services is:</p>
<ul> <li>To overcome chroot restrictions. For example, a chrooted SMTP server needs access to the system passwd file in order to reject mail for non-existent local addresses, but it is not practical to maintain a copy of the passwd file in the chroot jail. The solution:  <pre>local_recipient_maps =
    proxy:unix:passwd.byname $alias_maps</pre> </li> <li>To consolidate the number of open lookup tables by sharing one open table among multiple processes. For example, making mysql connections from every Postfix daemon process results in &quot;too many connections&quot; errors. The solution:  <pre>virtual_alias_maps =
    proxy:mysql:/etc/postfix/virtual_alias.cf</pre> <p>The total number of connections is limited by the number of proxymap server processes.</p> </li> <li>To provide single-updater functionality for lookup tables that do not reliably support multiple writers (i.e. all file-based tables that are not based on <b>lmdb</b>).</li>
</ul>
<p>The <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) server implements the following requests:</p>
<dl> 
<dt><b>open</b> <i>maptype:mapname instance-flags</i></dt> 
<dd>Open the table with type <i>maptype</i> and name <i>mapname</i>, with initial dictionary flags <i>instance-flags</i>. The reply contains the actual dictionary flags (for example, to distinguish a fixed-string table from a regular-expression table).</dd> 
<dt><b>lookup</b> <i>maptype:mapname instance-flags request-flags key</i></dt> 
<dd>Look up the data stored under the requested key using the dictionary flags in <i>request-flags</i>. The reply contains the request completion status code, the resulting dictionary flags, and the lookup result value. The <i>maptype:mapname</i> and <i>instance-flags</i> are the same as with the <b>open</b> request.</dd> 
<dt><b>update</b> <i>maptype:mapname instance-flags request-flags key value</i></dt> 
<dd>Update the data stored under the requested key using the dictionary flags in <i>request-flags</i>. The reply contains the request completion status code and the resulting dictionary flags. The <i>maptype:mapname</i> and <i>instance-flags</i> are the same as with the <b>open</b> request. <p>To implement single-updater maps, specify a process limit of 1 in the master.cf file entry for the <b>proxywrite</b> service.</p> <p>This request is supported in Postfix 2.5 and later.</p> </dd> 
<dt><b>delete</b> <i>maptype:mapname instance-flags request-flags key</i></dt> 
<dd>Delete the data stored under the requested key, using the dictionary flags in <i>request-flags</i>. The reply contains the request completion status code and the resulting dictionary flags. The <i>maptype:mapname</i> and <i>instance-flags</i> are the same as with the <b>open</b> request. <p>This request is supported in Postfix 2.5 and later.</p> </dd> 
<dt><b>sequence</b> <i>maptype:mapname instance-flags request-flags function</i></dt> 
<dd>Iterate over the specified database, using the dictionary flags in <i>request-flags</i>. The <i>function</i> is either DICT_SEQ_FUN_FIRST or DICT_SEQ_FUN_NEXT. The reply contains the request completion status code, the resulting dictionary flags, and a lookup key and result value if found. The <i>maptype:mapname</i> and <i>instance-flags</i> are the same as with the <b>open</b> request. <p>This request is supported in Postfix 2.9 and later.</p> </dd> 
<dt>Not implemented: close</dt> 
<dd>There is no <b>close</b> request, nor are tables implicitly closed when a client disconnects. The purpose is to share tables among multiple client processes. Due to the absence of an explicit or implicit <b>close</b>, updates are forced to be synchronous.</dd>
</dl>
<p>The request completion status is one of OK, RETRY, NOKEY (lookup failed because the key was not found), BAD (malformed request) or DENY (the table is not approved for proxy read or update access).</p> <h2>SERVER PROCESS MANAGEMENT</h2>
<pre></pre>
<p><b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) servers run under control by the Postfix <b><a href="/docs/linux/man/8-master/">master</a></b>(8) server. Each server can handle multiple simultaneous connections. When all servers are busy while a client connects, the <b><a href="/docs/linux/man/8-master/">master</a></b>(8) creates a new <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) server process, provided that the process limit is not exceeded. Each server terminates after serving at least <b>$max_use</b> clients or after <b>$max_idle</b> seconds of idle time.</p> <h2>SECURITY</h2>
<pre></pre>
<p>The <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) server opens only tables that are approved via the <b>proxy_read_maps</b> or <b>proxy_write_maps</b> configuration parameters, does not talk to users, and can run at fixed low privilege, chrooted or not. However, running the proxymap server chrooted severely limits usability, because it can open only chrooted tables.</p>
<p>The <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) server is not a trusted daemon process, and must not be used to look up sensitive information such as UNIX user or group IDs, mailbox file/directory names or external commands.</p>
<p>In Postfix version 2.2 and later, the proxymap client recognizes requests to access a table for security-sensitive purposes, and opens the table directly. This allows the same main.cf setting to be used by sensitive and non-sensitive processes.</p>
<p>Postfix-writable data files should be stored under a dedicated directory that is writable only by the Postfix mail system, such as the Postfix-owned <b>data_directory</b>.</p>
<p>In particular, Postfix-writable files should never exist in root-owned directories. That would open up a particular type of security hole where ownership of a file or directory does not match the provider of its content.</p> <h2>DIAGNOSTICS</h2><p>Problems and transactions are logged to <b>syslogd</b>(8) or <b>postlogd</b>(8).</p> <h2>BUGS</h2><p>The <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) server provides service to multiple clients, and must therefore not be used for tables that have high-latency lookups.</p>
<p>The <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) read-write service does not explicitly close lookup tables (even if it did, this could not be relied on, because the process may be terminated between table updates). The read-write service should therefore not be used with tables that leave persistent storage in an inconsistent state between updates (for example, CDB). Tables that support &quot;sync on update&quot; should be safe (for example, Berkeley DB) as should tables that are implemented by a real DBMS.</p> <h2>CONFIGURATION PARAMETERS</h2>
<pre></pre>
<p>On busy mail systems a long time may pass before <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) relevant changes to <b>main.cf</b> are picked up. Use the command &quot;<b>postfix reload</b>&quot; to speed up a change.</p>
<p>The text below provides only a parameter summary. See <b><a href="/docs/linux/man/5-postconf/">postconf</a></b>(5) for more details including examples.</p>
<dl> 
<dt><b>config_directory (see 'postconf -d' output)</b></dt> 
<dd>The default location of the Postfix main.cf and master.cf configuration files.</dd> 
<dt><b>data_directory (see 'postconf -d' output)</b></dt> 
<dd>The directory with Postfix-writable data files (for example: caches, pseudo-random numbers).</dd> 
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
<dt><b>proxy_read_maps (see 'postconf -d' output)</b></dt> 
<dd>The lookup tables that the <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) server is allowed to access for the read-only service.</dd>
</dl>
<p>Available in Postfix 2.5 and later:</p>
<dl> 
<dt><b>data_directory (see 'postconf -d' output)</b></dt> 
<dd>The directory with Postfix-writable data files (for example: caches, pseudo-random numbers).</dd> 
<dt><b>proxy_write_maps (see 'postconf -d' output)</b></dt> 
<dd>The lookup tables that the <b><a href="/docs/linux/man/8-proxymap/">proxymap</a></b>(8) server is allowed to access for the read-write service.</dd>
</dl>
<p>Available in Postfix 3.3 and later:</p>
<dl> 
<dt><b>service_name (read-only)</b></dt> 
<dd>The master.cf service name of a Postfix daemon process.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>postconf(5), configuration parameters
master(5), generic daemon options</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>DATABASE_README, Postfix lookup table overview</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>The proxymap service was introduced with Postfix 2.0.</p> <h2>AUTHOR(S)</h2>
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
