---
title: "lmdb_table(5)"
name: "lmdb_table"
section: "5"
letter: "l"
url: "/docs/linux/man/5-lmdb_table/"
description: "lmdb_table – Postfix LMDB adapter"
---

<p>lmdb_table – Postfix LMDB adapter</p> <h2>SYNOPSIS</h2>
<pre><code>postmap lmdb:/etc/postfix/filename
postmap -i lmdb:/etc/postfix/filename &lt;inputfile
postmap -d "key" lmdb:/etc/postfix/filename
postmap -d - lmdb:/etc/postfix/filename &lt;inputfile
postmap -q "key" lmdb:/etc/postfix/filename
postmap -q - lmdb:/etc/postfix/filename &lt;inputfile</code></pre><h2>DESCRIPTION</h2><p>The Postfix LMDB adapter provides access to a persistent, memory-mapped, key-value store. The database size is limited only by the size of the memory address space (typically 31 or 47 bits on 32-bit or 64-bit CPUs, respectively) and by the available file system space.</p> <h2>REQUESTS</h2>

<p>The LMDB adapter supports all Postfix lookup table operations. This makes LMDB suitable for Postfix address rewriting, routing, access policies, caches, or any information that can be stored under a fixed lookup key.</p>
<p>When a transaction fails due to a full database, Postfix resizes the database and retries the transaction.</p>
<p>Postfix table lookups may generate partial search keys such as domain names without one or more subdomains, network addresses without one or more least-significant octets, or email addresses without the localpart, address extension or domain portion. This behavior is also found with, for example, btree:, hash:, or ldap: tables.</p>
<p>Changes to an LMDB database do not trigger an automatic daemon restart, and do not require a daemon restart with &quot;<b>postfix reload</b>&quot;.</p> <h2>RELIABILITY</h2>

<p>LMDB's copy-on-write architecture provides safe updates, at the cost of using more space than some other flat-file databases. Read operations are memory-mapped for speed. Write operations are not memory-mapped to avoid silent corruption due to stray pointer bugs.</p>
<p>Multiple processes can safely update an LMDB database without serializing requests through the <a href="/docs/linux/man/8-proxymap/">proxymap</a>(8) service. This makes LMDB suitable as a shared cache for <a href="/docs/linux/man/8-verify/">verify</a>(8) or <a href="/docs/linux/man/8-postscreen/">postscreen</a>(8) services.</p> <h2>SYNCHRONIZATION</h2>

<p>The Postfix LMDB adapter does not use LMDB's built-in locking scheme, because that would require world-writable lockfiles and therefore violate the Postfix security model. Instead, Postfix uses <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2) locks with whole-file granularity. Programs that use LMDB's built-in locking protocol will corrupt a Postfix LMDB database or will read garbage.</p>
<p>Every Postfix LMDB database read or write transaction must be protected from start to end with a shared or exclusive <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2) lock. A process may atomically downgrade an exclusive lock to a shared lock before opening a database read transaction, but it must hold an exclusive lock while opening a write transaction.</p>
<p>Note that <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2) locks do not protect transactions within the same process against each other. If a program cannot avoid making simultaneous database requests, then it must protect its transactions with in-process locks, in addition to the per-process <a href="/docs/linux/man/2-fcntl/">fcntl</a>(2) locks.</p> <h2>CONFIGURATION PARAMETERS</h2>

<p>Short-lived programs automatically pick up changes to main.cf. With long-running daemon programs, Use the command &quot;<b>postfix reload</b>&quot; after a configuration change.</p>
<dl> 
<dt><b>lmdb_map_size (16777216)</b></dt> 
<dd>The initial OpenLDAP LMDB database size limit in bytes.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>postconf(1), Postfix supported lookup tables
postmap(1), Postfix lookup table maintenance
postconf(5), configuration parameters</pre> <h2>README FILES</h2>

<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>DATABASE_README, Postfix lookup table overview
LMDB_README, Postfix OpenLDAP LMDB howto</pre> <h2>LICENSE</h2>

<p>The Secure Mailer license must be distributed with this software.</p> <h2>HISTORY</h2><p>LMDB support was introduced with Postfix version 2.11.</p> <h2>AUTHOR(S)</h2>
<pre>Howard Chu
Symas Corporation
Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
