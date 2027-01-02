---
title: "AnyData::Format::Passwd(3)"
name: "anydata-format-passwd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anydata-format-passwd/"
description: "Passwd – tied hash and DBI access to passwd files"
---

<p>Passwd – tied hash and DBI access to passwd files</p> <h2>SYNOPSIS</h2>
<pre><code> use AnyData;
 my $users = adTie( 'Passwd', '/etc/passwd' );
 print $users-&gt;{jdoe}-&gt;{homedir};
 # ... other tied hash operations
 OR
 use DBI
 my $dbh = DBI-&gt;connect('dbi:AnyData:');
 $dbh-&gt;func('users','Passwd','/etc/passwd','ad_catalog');
 my $g7 = $dbh-&gt;selectall_arrayref( qq{
     SELECT username, homedir FROM users WHERE GID = '7'
 });
 # ... other DBI/SQL operations</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a tied hash interface and a DBI/SQL interface to passwd files. Simply specify the format as 'Passwd' and give the name of the file and the modules will build a hash table with the column names</p>

<pre> username
 passwd
 UID
 GID
 fullname
 homedir
 shell
</pre>
<p>The username field is treated as a key column.</p>
<p>This module is a submodule of the AnyData.pm and DBD::AnyData.pm modules. Refer to their documentation for further details.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>copyright 2000, Jeff Zucker &lt;jeff@vpservices.com&gt; all rights reserved</p>
