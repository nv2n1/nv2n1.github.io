---
title: "ext_sql_session_acl(8)"
name: "ext_sql_session_acl"
section: "8"
letter: "e"
url: "/docs/linux/man/8-ext_sql_session_acl/"
description: "ext_sql_session_acl – Validates an HTTP requests access authorization with a session database."
---

<pre> ext_sql_session_acl - SQL Database session lookup helper for Squid
</pre> <h2>SYNOPSIS</h2>
<pre><code> ext_sql_session_acl [options]</code></pre><h2>DESCRIPTION</h2>
<p>Validates an HTTP requests access authorization with a session database.</p>
<p>Taking an identity token to be validated (as determined by the external_acl_type format) it returns a username or tag associated with the identity token passed in.</p>
<p>Common forms of identifiers are IP address, EUI (MAC) address, passwords, or UUID tokens.</p>
<p>This program uses Squid concurrency support.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--dsn</b></dt> 
<dd>Database DSN. Default &quot;DBI:mysql:database=squid&quot;</dd> 
<dt><b>--user</b></dt> 
<dd>Database User</dd> 
<dt><b>--password</b></dt> 
<dd>Database password</dd> 
<dt><b>--table</b></dt> 
<dd>Database table. Default &quot;passwd&quot;.</dd> 
<dt><b>--uidcol</b></dt> 
<dd>Unique Session Identifier column. Default &quot;id&quot;.</dd> 
<dt><b>--usercol</b></dt> 
<dd>External ACL user= result column.</dd> 
<dt><b>--tagcol</b></dt> 
<dd>External ACL tag= result column.</dd> 
<dt><b>--cond</b></dt> 
<dd>Condition, defaults to enabled=1. Specify 1 or &quot;&quot; for no condition</dd> 
<dt><b>--persist</b></dt> 
<dd>Keep a persistent database connection open between queries.</dd> 
<dt><b>--debug</b></dt> 
<dd>Write debug info to stderr.</dd>
</dl> <h2>AUTHOR</h2>
<p>This program and documentation was written by <i>Amos Jeffries &lt;amosjeffries@squid-cache.org</i>&gt;</p>
<p>Based on original work in DB_auth by Henrik Nordstrom &lt;henrik@henriknordstrom.net&gt; With assistance of Nishant Sharma &lt;codemarauder@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<pre> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors
 *
 * Squid software is distributed under GPLv2+ license and includes
 * contributions from numerous individuals and organizations.
 * Please see the COPYING and CONTRIBUTORS files for details.
 Copyright (C) 2012 Amos Jeffries &lt;amosjeffries@squid-cache.org&gt;
 This program is free software. You may redistribute copies of it under the
 terms of the GNU General Public License version 2, or (at your opinion) any
 later version.
</pre> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list &lt;squid-users@lists.squid-cache.org</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org</i>&gt;</p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list &lt;squid-dev@lists.squid-cache.org</i>&gt;</p> <h2>SEE ALSO</h2>
<p>squid (8), GPL (7),</p>
<p>The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq</p>
<p>The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>
