---
title: "DBI::Mock(3)"
name: "dbi-mock"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbi-mock/"
description: "DBI::Mock – mock a DBI if we can't find the real one"
---

<p>DBI::Mock – mock a DBI if we can't find the real one</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBI::Mock;
  my $dbh = DBI::Mock-&gt;connect($data_source, $user, $pass, \%attr) or die $DBI::Mock::errstr;
  my $sth = $dbh-&gt;prepare();
  $sth-&gt;execute();
  ... copy some from DBI SYNOPSIS</code></pre> <h2>AUTHOR</h2>
<p>This module is a team-effort. The current team members are</p>

<pre>  H.Merijn Brand   (Tux)
  Jens Rehsack     (Sno)
  Peter Rabbitson  (ribasushi)
  Joakim TE&lt;0x00f8&gt;rmoen   (trmjoa)
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C)2013 - The DBI development team</p>
<p>You may distribute this module under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p>
