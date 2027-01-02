---
title: "SQL::Translator::Producer::SQLite(3)"
name: "sql-translator-producer-sqlite"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-sqlite/"
description: "SQL::Translator::Producer::SQLite – SQLite producer for SQL::Translator"
---

<p>SQL::Translator::Producer::SQLite – SQLite producer for SQL::Translator</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  my $t = SQL::Translator-&gt;new( parser =&gt; '...', producer =&gt; 'SQLite' );
  $t-&gt;translate;</code></pre><h2>DESCRIPTION</h2>
<p>This module will produce text output of the schema suitable for SQLite.</p> <h2>SEE ALSO</h2>
<p>SQL::Translator, http://www.sqlite.org/.</p> <h2>AUTHOR</h2>
<p>Ken Youens-Clark &quot;&lt;kclark@cpan.orgE&gt;&quot;.</p>
<p>Diff code added by Ash Berlin &quot;&lt;ash@cpan.org&gt;&quot;.</p>
