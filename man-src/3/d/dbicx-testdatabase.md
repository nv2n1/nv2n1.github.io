---
title: "DBICx::TestDatabase(3)"
name: "dbicx-testdatabase"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbicx-testdatabase/"
description: "DBICx::TestDatabase – create a temporary database from a DBIx::Class::Schema"
---

<p>DBICx::TestDatabase – create a temporary database from a DBIx::Class::Schema</p> <h2>SYNOPSIS</h2>
<p>Given a DBIx::Class::Schema at "MyApp::Schema", create a test database like this:</p><pre><code>   use DBICx::TestDatabase;
   my $schema = DBICx::TestDatabase-&gt;new('MyApp::Schema');</code></pre><p>Then you can use $schema normally:</p><pre><code>   $schema-&gt;resultset('Blah')-&gt;create({ blah =&gt; '123' });</code></pre><p>When your program exits, the temporary database will go away.</p><h2>DESCRIPTION</h2>
<p>This module creates a temporary SQLite database, deploys your DBIC schema, and then connects to it. This lets you easily test your DBIC schema. Since you have a fresh database for every test, you don't have to worry about cleaning up after your tests, ordering of tests affecting failure, etc.</p> <h2>METHODS</h2> <h3>new($schema)</h3>
<p>Loads $schema and returns a connection to it.</p> <h3>connect</h3>
<p>Alias for new.</p> <h2>ENVIRONMENT</h2>
<p>You can control the behavior of this module at runtime by setting environment variables.</p> <h3>DBIC_KEEP_TEST</h3>
<p>If this variable is true, then the test database will not be deleted at &quot;END&quot; time. Instead, a message containing the paths of the test databases will be printed.</p>
<p>This is good if you want to look at the database your test generated, for debugging.</p>
<p>(Note that the database will never exist on disk if you don't set this to a true value.)</p> <h2>AUTHOR</h2>
<p>Jonathan Rockway &quot;&lt;jrockway@cpan.org&gt;&quot;</p> <h2>LICENSE</h2>
<p>Copyright (c) 2007 Jonathan Rockway.</p>
<p>This program is free software. You may use, modify, and redistribute it under the same terms as Perl itself.</p>
