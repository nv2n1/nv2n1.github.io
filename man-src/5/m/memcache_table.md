---
title: "memcache_table(5)"
name: "memcache_table"
section: "5"
letter: "m"
url: "/docs/linux/man/5-memcache_table/"
description: "memcache_table – Postfix memcache client configuration"
---

<p>memcache_table – Postfix memcache client configuration</p> <h2>SYNOPSIS</h2>
<pre><code>postmap -q "string" memcache:/etc/postfix/filename
postmap -q - memcache:/etc/postfix/filename &lt;inputfile</code></pre><h2>DESCRIPTION</h2><p>The Postfix mail system uses optional tables for address rewriting or mail routing. These tables are usually in <b>lmdb:</b>, <b>cdb:</b>, <b>hash:</b>, or <b>dbm:</b> format.</p>
<p>Alternatively, lookup tables can be specified as memcache instances. To use memcache lookups, define a memcache source as a lookup table in main.cf, for example:</p>

<pre>    virtual_alias_maps = memcache:/etc/postfix/memcache-aliases.cf</pre>
<p>The file /etc/postfix/memcache-aliases.cf has the same format as the Postfix main.cf file, and specifies the parameters described below.</p>
<p>The Postfix memcache client supports the lookup, update, delete and sequence (first/next) operations. The sequence operation requires a backup database that supports the operation.</p> <h2>MEMCACHE MAIN PARAMETERS</h2>
<pre></pre>
<dl> 
<dt><b>memcache (default: inet:localhost:11211)</b></dt> 
<dd>The memcache server (note: singular) that Postfix will try to connect to. For a TCP server specify &quot;inet:&quot; followed by a hostname or address, &quot;:&quot;, and a port name or number. Specify an IPv6 address inside &quot;[]&quot;. For a UNIX-domain server specify &quot;unix:&quot; followed by the socket pathname. Examples:  <pre>    memcache = inet:memcache.example.com:11211
    memcache = inet:127.0.0.1:11211
    memcache = inet:[fc00:8d00:189::3]:11211
    memcache = unix:/path/to/socket</pre> <p>NOTE: to access a UNIX-domain socket with the <a href="/docs/linux/man/8-proxymap/">proxymap</a>(8) server, the socket must be accessible by the unprivileged postfix user.</p> </dd> 
<dt><b>backup (default: undefined)</b></dt> 
<dd>An optional Postfix database that provides persistent backup for the memcache database. The Postfix memcache client will update the memcache database whenever it looks up or changes information in the persistent database. Specify a Postfix &quot;type:table&quot; database. Examples:  <pre>    # Non-shared postscreen cache.
    backup = btree:/var/lib/postfix/postscreen_cache_map
    # Shared postscreen cache for processes on the same host.
    backup = proxy:btree:/var/lib/postfix/postscreen_cache_map</pre> <p>Access to remote proxymap servers is under development.</p> <p>NOTE 1: When sharing a persistent <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) or <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) cache, disable automatic cache cleanup (set *_cache_cleanup_interval = 0) except with one Postfix instance that will be responsible for cache cleanup.</p> <p>NOTE 2: When multiple tables share the same memcache database, each table should use the <b>key_format</b> feature (see below) to prepend its own unique string to the lookup key. Otherwise, automatic <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) or <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) cache cleanup may not work.</p> <p>NOTE 3: When the backup database is accessed with &quot;proxy:&quot; lookups, the full backup database name (including the &quot;proxy:&quot; prefix) must be specified in the proxymap server's proxy_read_maps or proxy_write_maps setting (depending on whether the access is read-only or read-write).</p> </dd> 
<dt><b>flags (default: 0)</b></dt> 
<dd>Optional flags that should be stored along with a memcache update. The flags are ignored when looking up information.</dd> 
<dt><b>ttl (default: 3600)</b></dt> 
<dd>The expiration time in seconds of memcache updates. <p>NOTE 1: When using a memcache table as <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) or <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) cache without persistent backup, specify a zero *_cache_cleanup_interval value with all Postfix instances that use the memcache, and specify the largest <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) *_ttl value or <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) *_expire_time value as the memcache table's <b>ttl</b> value.</p> <p>NOTE 2: According to memcache protocol documentation, a value greater than 30 days (2592000 seconds) specifies absolute UNIX time. Smaller values are relative to the time of the update.</p> </dd>
</dl> <h2>MEMCACHE KEY PARAMETERS</h2>
<pre></pre>
<dl> 
<dt><b>key_digest (default: empty)</b><b></b></dt> 
<dd>After processing the <b>key_format</b> setting, and before sending a request to the memcache server, run the key through the named message digest algorithm and convert the result to lowercase hexadecimal characters. This prevents a database access error when keys may exceed the memcache server's key length limit (usually, 250 bytes). Specify the name of a message digest algorithm that is supported by OpenSSL, for example, <b>sha256</b>. <p>This feature is available in Postfix 3.11 and later, and requires that Postfix is built with TLS support.</p> </dd> 
<dt><b>key_format (default: %s)</b><b></b></dt> 
<dd>Format of the lookup and update keys that the Postfix memcache client sends to the memcache server. By default, these are the same as the lookup and update keys that the memcache client receives from Postfix applications. <p>NOTE 1: The <b>key_format</b> feature is not used for <b>backup</b> database requests.</p> <p>NOTE 2: When multiple tables share the same memcache database, each table should prepend its own unique string to the lookup key. Otherwise, automatic <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) or <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) cache cleanup may not work.</p> <p>Examples:</p>  <pre>    key_format = aliases:%s
    key_format = verify:%s
    key_format = postscreen:%s</pre> <p>The <b>key_format</b> parameter supports the following '%' expansions:</p> </dd>
</dl> <dl> 
<dt><b>%%</b></dt> 
<dd>This is replaced by a literal '%' character.</dd> 
<dt><b>%s</b></dt> 
<dd>This is replaced by the memcache client input key.</dd> 
<dt><b>%u</b></dt> 
<dd>When the input key is an address of the form user@domain, <b>%u</b> is replaced by the SQL quoted local part of the address. Otherwise, <b>%u</b> is replaced by the entire search string. If the localpart is empty, a lookup is silently suppressed and returns no results (an update is skipped with a warning).</dd> 
<dt><b>%d</b></dt> 
<dd>When the input key is an address of the form user@domain, <b>%d</b> is replaced by the domain part of the address. Otherwise, a lookup is silently suppressed and returns no results (an update is skipped with a warning).</dd> 
<dt><b>%[SUD]</b></dt> 
<dd>The upper-case equivalents of the above expansions behave in the <b>key_format</b> parameter identically to their lower-case counter-parts.</dd> 
<dt><b>%[1-9]</b></dt> 
<dd>The patterns %1, %2, ... %9 are replaced by the corresponding most significant component of the input key's domain. If the input key is <i>user@mail.example.com</i>, then %1 is <b>com</b>, %2 is <b>example</b> and %3 is <b>mail</b>. If the input key is unqualified or does not have enough domain components to satisfy all the specified patterns, a lookup is silently suppressed and returns no results (an update is skipped with a warning).</dd>
</dl> <dl> 
<dt><b>domain (default: no domain list)</b></dt> 
<dd>This feature can significantly reduce database server load. Specify a list of domain names, paths to files, or &quot;type:table&quot; databases. When specified, only fully qualified search keys with a *non-empty* localpart and a matching domain are eligible for lookup or update: bare 'user' lookups, bare domain lookups and &quot;@domain&quot; lookups are silently skipped (updates are skipped with a warning). Example:  <pre>    domain = example.com, hash:/etc/postfix/searchdomains</pre> </dd>
</dl> <h2>MEMCACHE ERROR CONTROLS</h2>
<pre></pre>
<dl> 
<dt><b>data_size_limit (default: 10240)</b></dt> 
<dd>The maximal memcache reply data length in bytes.</dd> 
<dt><b>line_size_limit (default: 1024)</b></dt> 
<dd>The maximal memcache reply line length in bytes.</dd> 
<dt><b>max_try (default: 2)</b></dt> 
<dd>The number of times to try a memcache command before giving up. The memcache client does not retry a command when the memcache server accepts no connection.</dd> 
<dt><b>retry_pause (default: 1)</b></dt> 
<dd>The time in seconds before retrying a failed memcache command.</dd> 
<dt><b>timeout (default: 2)</b></dt> 
<dd>The time limit for sending a memcache command and for receiving a memcache reply.</dd>
</dl> <h2>BUGS</h2><p>The Postfix memcache client cannot be used for security-sensitive tables such as <b>alias_maps</b> (these may contain &quot;<i>|command</i> and &quot;<i>/file/name</i>&quot; destinations), or <b>virtual_uid_maps</b>, <b>virtual_gid_maps</b> and <b>virtual_mailbox_maps</b> (these specify UNIX process privileges for &quot;<i>/file/name</i>&quot; destinations). In a typical deployment a memcache database is writable by any process that can talk to the memcache server; in contrast, security-sensitive tables must never be writable by the unprivileged Postfix user.</p>
<p>The Postfix memcache client requires additional configuration when used as <b><a href="/docs/linux/man/8-postscreen/">postscreen</a></b>(8) or <b><a href="/docs/linux/man/8-verify/">verify</a></b>(8) cache. For details see the <b>backup</b> and <b>ttl</b> parameter discussions in the MEMCACHE MAIN PARAMETERS section above.</p> <h2>SEE ALSO</h2>
<pre>postmap(1), Postfix lookup table manager
postconf(5), configuration parameters</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>DATABASE_README, Postfix lookup table overview
MEMCACHE_README, Postfix memcache client guide</pre> <h2>LICENSE</h2>
<pre></pre>
<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>Memcache support was introduced with Postfix version 2.9.</p> <h2>AUTHOR(S)</h2>
<pre>Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
