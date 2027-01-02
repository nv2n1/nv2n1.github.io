---
title: "Test::Database::Driver(3)"
name: "test-database-driver"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-database-driver/"
description: "Test::Database::Driver – Base class for Test::Database drivers"
---

<p>Test::Database::Driver – Base class for Test::Database drivers</p> <h2>SYNOPSIS</h2>
<pre><code>    package Test::Database::Driver::MyDatabase;
    use strict;
    use warnings;
    use Test::Database::Driver;
    our @ISA = qw( Test::Database::Driver );
    sub _version {
        my ($class) = @_;
        ...;
        return $version;
    }
    sub create_database {
        my ( $self ) = @_;
        ...;
        return $handle;
    }
    sub drop_database {
        my ( $self, $name ) = @_;
        ...;
    }
    sub databases {
        my ($self) = @_;
        ...;
        return @databases;
    }</code></pre><h2>DESCRIPTION</h2>
<p>Test::Database::Driver is a base class for creating Test::Database drivers.</p> <h2>METHODS</h2>
<p>The class provides the following methods:</p> <h3>new</h3>
<pre>    my $driver = Test::Database::Driver-&gt;new( driver =&gt; 'SQLite' );
    my $driver = Test::Database::Driver::SQLite-&gt;new();
</pre>
<p>Create a new Test::Database::Driver object.</p>
<p>If called as &quot;Test::Database::Driver-&gt;new()&quot;, requires a &quot;driver&quot; parameter to define the actual object class.</p> <h3>make_handle</h3>
<pre>    my $handle = $driver-&gt;make_handle();
</pre>
<p>Create a new Test::Database::Handle object, attached to an existing database or to a newly created one.</p>
<p>The decision whether to create a new database or not is made by Test::Database::Driver based on the information in the mapper. See &quot;TEMPORARY STORAGE ORGANIZATION&quot; for details.</p> <h3>make_dsn</h3>
<pre>    my $dsn = $driver-&gt;make_dsn( %args )
</pre>
<p>Return a Data Source Name based on the driver's DSN, with the key/value pairs contained in %args as additional parameters.</p>
<p>This is typically used by &quot;dsn()&quot; to make a DSN for a specific database, based on the driver's DSN.</p> <h3>name</h3> <h3>dbd</h3>
<pre>    my $name = $driver-&gt;dbd;
</pre>
<p>The driver's short name (everything after &quot;Test::Database::Driver::&quot;).</p> <h3>base_dir</h3>
<pre>    my $dir = $driver-&gt;base_dir;
</pre>
<p>The directory where the driver should store all the files for its databases, if needed. Typically used by file-based database drivers.</p> <h3>version</h3>
<pre>    my $db_version = $driver-&gt;version;
</pre>
<p>&quot;version&quot; object representing the version of the underlying database enginge. This object is build with the return value of &quot;_version()&quot;.</p> <h3>version_string</h3>
<pre>    my $db_version = $driver-&gt;version_string;
</pre>
<p>Version string representing the version of the underlying database enginge. This string is the actual return value of &quot;_version()&quot;.</p> <h3>dbd_version</h3>
<pre>    my $dbd_version = $driver-&gt;dbd_version;
</pre>
<p>The version of the DBD used to connect to the database engine, as returned by &quot;VERSION()&quot;.</p> <h3>driver_dsn</h3>
<pre>    my $dsn = $driver-&gt;driver_dsn;
</pre>
<p>Return a driver Data Source Name, sufficient to connect to the database engine without specifying an actual database.</p> <h3>username</h3>
<pre>    my $username = $driver-&gt;username;
</pre>
<p>Return the connection username. Defaults to &quot;undef&quot;.</p> <h3>password</h3>
<pre>    my $password = $driver-&gt;password;
</pre>
<p>Return the connection password. Defaults to &quot;undef&quot;.</p> <h3><b>connection_info()</b></h3>
<pre>    my @info = $driver-&gt;connection_info;
</pre>
<p>Return the connection information triplet (&quot;driver_dsn&quot;, &quot;username&quot;, &quot;password&quot;).</p> <h3>version_matches</h3>
<pre>    if ( $driver-&gt;version_matches($request) ) {
        ...;
    }
</pre>
<p>Return a boolean indicating if the driver's version matches the version constraints in the given request (see Test::Database documentation's section about requests).</p> <h2>METHODS FOR DRIVER AUTHORS</h2>
<p>The class also provides a few helpful commands that may be useful for driver authors:</p> <h3>available_dbname</h3>
<pre>    my $dbname = $self-&gt;available_dbname();
</pre>
<p>Return an unused database name that can be used to create a new database for the driver.</p> <h3>dsn</h3>
<pre>    my $dns = $self-&gt;dsn( $dbname )
</pre>
<p>Build a Data Source Name for the database with the given $dbname, based on the driver's DSN.</p> <h2>WRITING A DRIVER FOR YOUR DATABASE OF CHOICE</h2>
<p>The SYNOPSIS contains a good template for writing a Test::Database::Driver class.</p>
<p>Creating a driver requires writing the following methods:</p> <h3>_version</h3>
<pre>    my $version = $driver-&gt;_version;
</pre>
<p>Return the version of the underlying database engine.</p> <h3>create_database</h3>
<pre>    $driver-&gt;create_database( $name );
</pre>
<p>Create the database for the corresponding DBD driver.</p>
<p>Return a Test::Database::Handle in case of success, and nothing in case of failure to create the database.</p> <h3>drop_database( $name )</h3>
<pre>    $driver-&gt;drop_database( $name );
</pre>
<p>Drop the database named $name.</p> <h2>OVERRIDABLE METHODS WHEN WRITING A DRIVER</h2>
<p>Some methods have defaults implementations in Test::Database::Driver, but those can be overridden in the derived class:</p> <h3>is_filebased</h3>
<p>Return a boolean value indicating if the database engine is file-based or not, i.e. if all the database information is stored in a file or a directory, and no external database server is needed.</p> <h3>databases</h3>
<pre>    my @db = $driver-&gt;databases();
</pre>
<p>Return the names of all existing databases for this driver as a list (the default implementation is only valid for file-based drivers).</p> <h2>TEMPORARY STORAGE ORGANIZATION</h2>
<p>Subclasses of Test::Database::Driver store useful information in the system's temporary directory, under a directory named <i>Test-Database-$user</i> ($user being the current user's name).</p>
<p>That directory contains the following files:</p>
<dl> 
<dt>database files</dt> 
<dd>The database files and directories created by file-based drivers controlled by Test::Database are stored here, under names matching <i>tdd_</i><b><i>DRIVER</i></b><i>_</i><b><i>N</i></b><i></i>, where <b>DRIVER</b> is the lowercased name of the driver and <b>N</b> is a number.</dd> 
<dt>the <i>mapping.yml</i> file</dt> 
<dd>A YAML file containing a &quot;cwd()&quot; / database name mapping, to enable a given test suite to receive the same database handles in all the test scripts that call the &quot;Test::Database-&gt;handles()&quot; method.</dd>
</dl> <h2>AUTHOR</h2>
<p>Philippe Bruhat (BooK), &quot;&lt;book@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2010 Philippe Bruhat (BooK), all rights reserved.</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
