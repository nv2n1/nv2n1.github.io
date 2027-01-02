---
title: "Test::Database::Handle(3)"
name: "test-database-handle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-database-handle/"
description: "Test::Database::Handle – A class for Test::Database handles"
---

<p>Test::Database::Handle – A class for Test::Database handles</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Database;
    my $handle = Test::Database-&gt;handle(@requests);
    my $dbh    = $handle-&gt;dbh();</code></pre><h2>DESCRIPTION</h2>
<p>Test::Database::Handle is a very simple class for encapsulating the information about a test database handle.</p>
<p>Test::Database::Handle objects are used within a test script to obtain the necessary information about a test database handle. Handles are obtained through the &quot;Test::Database-&gt;handles()&quot; or &quot;Test::Database-&gt;handle()&quot; methods.</p> <h2>METHODS</h2>
<p>Test::Database::Handle provides the following methods:</p> <h3>new</h3>
<p>Return a new Test::Database::Handle with the given parameters (&quot;dsn&quot;, &quot;username&quot;, &quot;password&quot;).</p>
<p>The only mandatory argument is &quot;dsn&quot;.</p> <h2>ACCESSORS</h2>
<p>The following accessors are available.</p> <h3>dsn</h3>
<p>Return the Data Source Name.</p> <h3>username</h3>
<p>Return the connection username. Defaults to &quot;undef&quot;.</p> <h3>password</h3>
<p>Return the connection password. Defaults to &quot;undef&quot;.</p> <h3>connection_info</h3>
<p>Return the connection information triplet (&quot;dsn&quot;, &quot;username&quot;, &quot;password&quot;).</p>

<pre>    my ( $dsn, $username, $password ) = $handle-&gt;connection_info;
</pre> <h3>dbh</h3>
<pre>    my $dbh = $handle-&gt;dbh;
    my $dbh = $handle-&gt;dbh( $attr );
</pre>
<p>Return the DBI database handle obtained when connecting with the connection triplet returned by &quot;connection_info()&quot;.</p>
<p>The optional parameter $attr is a reference to a hash of connection attributes, passed directly to DBI's &quot;connect()&quot; method.</p> <h3>name</h3>
<p>Return the database name attached to the handle.</p> <h3>dbd</h3>
<p>Return the DBI driver name, as computed from the &quot;dsn&quot;.</p> <h3>driver</h3>
<p>Return the Test::Database::Driver object attached to the handle.</p> <h2>AUTHOR</h2>
<p>Philippe Bruhat (BooK), &quot;&lt;book@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2010 Philippe Bruhat (BooK), all rights reserved.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
