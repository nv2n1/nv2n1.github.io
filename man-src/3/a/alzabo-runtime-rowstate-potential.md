---
title: "Alzabo::Runtime::RowState::Potential(3)"
name: "alzabo-runtime-rowstate-potential"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-runtime-rowstate-potential/"
description: "Alzabo::Runtime::RowState::Potential – Row objects that are not in the database"
---

<p>Alzabo::Runtime::RowState::Potential – Row objects that are not in the database</p> <h2>SYNOPSIS</h2>
<pre><code>  my $row = $table-&gt;potential_row;
  $row-&gt;make_live;  # $row is now a _real_ row object!</code></pre><h2>DESCRIPTION</h2>
<p>This state is used for potential rows, rows which do not yet exist in the database.</p> <h2>METHODS</h2>
<p>See &quot;Alzabo::Runtime::Row&quot;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p>
