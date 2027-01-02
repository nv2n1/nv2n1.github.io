---
title: "MySQL::Diff::Utils(3)"
name: "mysql-diff-utils"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mysql-diff-utils/"
description: "MySQL::Diff::Utils – Supporting functions for MySQL:Diff"
---

<p>MySQL::Diff::Utils – Supporting functions for MySQL:Diff</p> <h2>SYNOPSIS</h2>
<pre><code>  use MySQL::Diff::Utils qw(debug_level debug);</code></pre><h2>DESCRIPTION</h2>
<p>Currently contains the debug message handling routines.</p> <h2>FUNCTIONS</h2> <h3>Public Functions</h3>
<p>Fuller documentation will appear here in time :)</p>
<ul> <li>debug_file( $file ) <p>Accessor to set/get the current debug log file.</p> </li> <li>debug_level( $level ) <p>Accessor to set/get the current debug level for messages.</p> <p>Current levels range from 1 to 4, with 1 being very brief processing messages, 2 providing high level process flow messages, 3 providing low level process flow messages and 4 providing data dumps, etc where appropriate.</p> </li> <li>debug <p>Writes to debug log file (if specified) and STDERR the given message, provided is equal to or lower than the current debug level.</p> </li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2000-2016 Adam Spiers. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>mysqldiff, MySQL::Diff, MySQL::Diff::Database, MySQL::Diff::Table</p> <h2>AUTHOR</h2>
<p>Adam Spiers &lt;mysqldiff@adamspiers.org&gt;</p>
