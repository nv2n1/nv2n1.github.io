---
title: "DBICx::TestDatabase::Subclass(3)"
name: "dbicx-testdatabase-subclass"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbicx-testdatabase-subclass/"
description: "DBICx::TestDatabase::Subclass – a DBICx::TestDatabase you can add your own methods to"
---

<p>DBICx::TestDatabase::Subclass – a DBICx::TestDatabase you can add your own methods to</p> <h2>SYNOPSIS</h2>
<p>Your test database subclass:</p><pre><code>   package MyApp::TestDatabase
   use base qw(DBICx::TestDatabase::Subclass MyApp::Schema);
   sub foo { 
      my $self = shift;
      return $self-&gt;resultset('Foo')-&gt;create({ foo =&gt; 'bar' });
   }</code></pre><p>Later:</p><pre><code>   use MyApp::TestDatabase;
   my $schema = MyApp::TestDatabase-&gt;connect;
   my $foo_row = $schema-&gt;foo; # MyApp::TestDatabase::foo
   my $bars = $schema-&gt;resultset('Bar'); # MyApp::Schema::resultset</code></pre><h2>DESCRIPTION</h2>
<p>Sometimes DBICx::TestDatabase doesn't give you enough control over the object returned. This module lets you create a custom test database class.</p> <h2>METHODS</h2> <h3>connect</h3>
<p>This method creates the temporary database and returns the connection. If your subclass needs to change the way connect works, do something like this:</p>

<pre>    sub connect {
        my ($class) = @_;
        say 'This happens before we create the test database.';
        my $schema = $class-&gt;next::method;
        say '$schema is the temporary test database';
       
        return $schema;
    }
</pre> <h2>SEE ALSO</h2>
<p>If you want a simple test database based on a DBIC schema, just use DBICx::TestDatabase.</p> <h2>AUTHOR</h2>
<p>Jonathan Rockway &quot;&lt;jrockway@cpan.org&gt;&quot;</p> <h2>LICENSE</h2>
<p>Copyright (c) 2007 Jonathan Rockway.</p>
<p>This program is free software. You may use, modify, and redistribute it under the same terms as Perl itself.</p>
