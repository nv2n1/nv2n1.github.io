---
title: "basic_db_auth(8)"
name: "basic_db_auth"
section: "8"
letter: "b"
url: "/docs/linux/man/8-basic_db_auth/"
description: "basic_db_auth"
---

<pre> basic_db_auth - Database auth helper for Squid
</pre> <h2>SYNOPSIS</h2>
<pre><code> basic_db_auth [options]</code></pre><h2>DESCRIPTION</h2>
<p>This program verifies username &amp; password to a database</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Write debug info to stderr.</dd> 
<dt><b>--dsn</b></dt> 
<dd>Database DSN. Default &quot;DBI:mysql:database=squid&quot;</dd> 
<dt><b>--user</b></dt> 
<dd>Database User</dd> 
<dt><b>--password</b></dt> 
<dd>Database password</dd> 
<dt><b>--table</b></dt> 
<dd>Database table. Default &quot;passwd&quot;.</dd> 
<dt><b>--usercol</b></dt> 
<dd>Username column. Default &quot;user&quot;.</dd> 
<dt><b>--passwdcol</b></dt> 
<dd>Password column. Default &quot;password&quot;.</dd> 
<dt><b>--cond</b></dt> 
<dd>Condition, defaults to enabled=1. Specify 1 or &quot;&quot; for no condition If you use --joomla flag, this condition will be changed to block=0</dd> 
<dt><b>--plaintext</b></dt> 
<dd>Database contains plain-text passwords</dd> 
<dt><b>--md5</b></dt> 
<dd>Database contains unsalted MD5 passwords</dd> 
<dt><b>--sha1</b></dt> 
<dd>Database contains unsalted SHA1 passwords</dd> 
<dt><b>--salt</b></dt> 
<dd>Selects the correct salt to evaluate passwords</dd> 
<dt><b>--persist</b></dt> 
<dd>Keep a persistent database connection open between queries.</dd> 
<dt><b>--joomla</b></dt> 
<dd>Tells helper that user database is Joomla DB. So their unusual salt hashing is understood.</dd>
</dl> <h2>AUTHOR</h2>
<p>This program was written by <i>Henrik Nordstrom &lt;henrik@henriknordstrom.net</i>&gt; and <i>Luis Daniel Lucio Quiroz &lt;dlucio@okay.com.mx</i>&gt;</p>
<p>This manual was written by <i>Henrik Nordstrom &lt;henrik@henriknordstrom.net</i>&gt;</p> <h2>COPYRIGHT</h2>
<pre> * Copyright (C) 1996-2026 The Squid Software Foundation and contributors
 *
 * Squid software is distributed under GPLv2+ license and includes
 * contributions from numerous individuals and organizations.
 * Please see the COPYING and CONTRIBUTORS files for details.
</pre>
<p>Copyright (C) 2007 Henrik Nordstrom &lt;henrik@henriknordstrom.net&gt; Copyright (C) 2010 Luis Daniel Lucio Quiroz &lt;dlucio@okay.com.mx&gt; (Joomla support) This program is free software. You may redistribute copies of it under the terms of the GNU General Public License version 2, or (at your opinion) any later version.</p> <h2>QUESTIONS</h2>
<p>Questions on the usage of this program can be sent to the <i>Squid Users mailing list &lt;squid-users@lists.squid-cache.org</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bug reports need to be made in English. See https://wiki.squid-cache.org/SquidFaq/BugReporting for details of what you need to include with your bug report.</p>
<p>Report bugs or bug fixes using https://bugs.squid-cache.org/</p>
<p>Report serious security bugs to <i>Squid Bugs &lt;squid-bugs@lists.squid-cache.org</i>&gt;</p>
<p>Report ideas for new improvements to the <i>Squid Developers mailing list &lt;squid-dev@lists.squid-cache.org</i>&gt;</p> <h2>SEE ALSO</h2>
<p>squid (8), GPL (7),</p>
<p>The Squid FAQ wiki https://wiki.squid-cache.org/SquidFaq</p>
<p>The Squid Configuration Manual http://www.squid-cache.org/Doc/config/</p>
