---
title: "MySQL::Diff(3)"
name: "mysql-diff"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql-diff/"
description: "MySQL::Diff – Generates a database upgrade instruction set"
---

<p>MySQL::Diff – Generates a database upgrade instruction set</p> <h2>SYNOPSIS</h2>
<pre><code>  use MySQL::Diff;
  my $md = MySQL::Diff-&gt;new( %options );
  my $db1 = $md-&gt;register_db($ARGV[0], 1);
  my $db2 = $md-&gt;register_db($ARGV[1], 2);
  my $diffs = $md-&gt;diff();</code></pre><h2>DESCRIPTION</h2>
<p>Generates the SQL instructions required to upgrade the first database to match the second.</p> <h2>METHODS</h2> <h3>Constructor</h3>
<dl> 
<dt>new( %options )</dt> 
<dd>Instantiate the objects, providing the command line options for database access and process requirements.</dd>
</dl> <h3>Public Methods</h3>
<p>Fuller documentation will appear here in time :)</p>
<ul> <li>register_db($name,$inx) <p>Reference the database, and setup a connection. The name can be an already existing 'MySQL::Diff::Database' database object. The index can be '1' or '2', and refers both to the order of the diff, and to the host, port, username and password arguments that have been supplied.</p> </li> <li><b>db1()</b></li> <li><b>db2()</b> <p>Return the first and second databases registered via register_db().</p> </li> <li><b>diff()</b> <p>Performs the diff, returning a string containing the commands needed to change the schema of the first database into that of the second.</p> </li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2000-2016 Adam Spiers. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>mysqldiff, MySQL::Diff::Database, MySQL::Diff::Table, MySQL::Diff::Utils</p> <h2>AUTHOR</h2>
<p>Adam Spiers &lt;mysqldiff@adamspiers.org&gt;</p>
