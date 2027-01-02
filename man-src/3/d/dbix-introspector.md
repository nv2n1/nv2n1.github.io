---
title: "DBIx::Introspector(3)"
name: "dbix-introspector"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-introspector/"
description: "DBIx::Introspector – Detect what database you are connected to"
---

<p>DBIx::Introspector – Detect what database you are connected to</p> <h2>VERSION</h2>
<p>version 0.001005</p> <h2>SYNOPSIS</h2>
<pre><code> my $d = DBIx::Introspector-&gt;new(drivers =&gt; '2013-12.01');
 # standard dialects
 $d-&gt;decorate_driver_unconnected(Pg     =&gt; concat_sql =&gt; '? || ?');
 $d-&gt;decorate_driver_unconnected(SQLite =&gt; concat_sql =&gt; '? || ?');
 # non-standard
 $d-&gt;decorate_driver_unconnected(MSSQL  =&gt; concat_sql =&gt; '? + ?');
 $d-&gt;decorate_driver_unconnected(mysql  =&gt; concat_sql =&gt; 'CONCAT( ?, ? )');
 my $concat_sql = $d-&gt;get($dbh, $dsn, 'concat_sql');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;DBIx::Introspector&quot; is a module factored out of the DBIx::Class database detection code. Most code that needs to detect which database it is connected to assumes that there is a one-to-one mapping from database drivers to database engines. Unfortunately reality is rarely that simple. For instance, DBD::ODBC is typically used to connect to SQL Server, but ODBC can be used to connect to PostgreSQL, MySQL, and Oracle. Additionally, while ODBC is the most common way to connect to SQL Server, it is not the only option, as DBD::ADO can also be used.</p>
<p>&quot;DBIx::Introspector&quot; can correctly detect which database you are connected to, because it was factored out of a complex, working codebase. On top of that it has been written to be very extensible. So if you needed to detect which version of your given database you are connected to that would not be difficult.</p>
<p>Furthermore, &quot;DBIx::Introspector&quot; does its best to try to detect information based on the dsn you give it if you have not yet connected, so you can possibly avoid connection or at least defer connection.</p> <h2>METHODS</h2> <h3>&quot;add_driver&quot;</h3>
<pre> $dbii-&gt;add_driver({
   name =&gt; 'Pg',
   parents =&gt; ['DBI'],
   unconnected_options =&gt; {
      concat_sql =&gt; '? || ?',
      random_func =&gt; 'RANDOM()',
   })
</pre>
<p>Takes a hashref defining a new driver .</p> <h3>&quot;replace_driver&quot;</h3>
<pre> $dbii-&gt;replace_driver({
   name =&gt; 'Pg',
   parents =&gt; ['DBI'],
   unconnected_options =&gt; {
      concat_sql =&gt; '? || ?',
      random_func =&gt; 'RANDOM()',
   })
</pre>
<p>Takes a hashref replacing an existing driver . Replaces the driver already defined with the same name.</p> <h3>&quot;decorate_driver_connected&quot;</h3>
<pre> $dbii-&gt;decorate_driver_connected('MSSQL', 'concat_sql', '? + ?')
</pre>
<p>Takes a &quot;driver name&quot;, &quot;key&quot; and a &quot;value&quot;. The &quot;key value&quot; pair will be inserted into the driver's &quot;connected_options&quot;.</p> <h3>&quot;decorate_driver_unconnected&quot;</h3>
<pre> $dbii-&gt;decorate_driver_unconnected('SQLite', 'concat_sql', '? || ?')
</pre>
<p>Takes a &quot;driver name&quot;, &quot;key&quot; and a &quot;value&quot;. The &quot;key value&quot; pair will be inserted into the driver's &quot;unconnected_options&quot;.</p> <h3>&quot;get&quot;</h3>
<pre> $dbii-&gt;get($dbh, $dsn, 'concat_sql')
</pre>
<p>Takes a &quot;dbh&quot;, &quot;dsn&quot;, &quot;key&quot;, and optionally a hashref of &quot;options&quot;.</p>
<p>The &quot;dbh&quot; can be a coderef returning a &quot;dbh&quot;. If you provide the &quot;dbh_fallback_connect&quot; option it will be used to connect the &quot;dbh&quot; if it is not already connected and then queried, if the &quot;dsn&quot; was insufficient.</p>
<p>So for example, one might do:</p>

<pre> my $dbh;
 $dbii-&gt;get(sub { $dbh }, $dsn, 'concat_sql', {
    dbh_fallback_connect =&gt; sub { $dbh = DBI-&gt;connect($dsn, $user, $pass) },
 });
</pre>
<p>Which will only connect if it has to, like if the user is using the &quot;DBD::ODBC&quot; driver to connect.</p> <h2>ATTRIBUTES</h2> <h3>&quot;drivers&quot;</h3>
<p>This has no default and is required, though a sane defaultish value does exist.</p>
<p>Currently there is one predefined set of drivers, named &quot;2013-12.01&quot;. If drivers or facts or just the general structure of drivers changes they will always be as a new named set of drivers. &quot;2013-12.01&quot; matches the 0.08250 release of DBIx::Class and probably many previous and following releases.</p>
<p>If you need to define it from scratch, you can just pass an arrayref of drivers; see the &quot;DRIVER DEFINITION&quot; section on what is required for that. But generally it will look something like this (from the tests):</p>

<pre> my $d = DBIx::Introspector-&gt;new(
   drivers =&gt; [ map DBIx::Introspector::Driver-&gt;new($_),
      {
         name =&gt; 'DBI',
         connected_determination_strategy =&gt; sub { $_[1]-&gt;{Driver}{Name} },
         unconnected_determination_strategy =&gt; sub {
            my $dsn = $_[1] || $ENV{DBI_DSN} || '';
            my ($driver) = $dsn =~ /dbi:([^:]+):/i;
            $driver ||= $ENV{DBI_DRIVER};
            return $driver
         },
      },
      {
         name =&gt; 'SQLite',
         parents =&gt; ['DBI'],
         connected_determination_strategy =&gt; sub {
            my ($v) = $_[1]-&gt;selectrow_array('SELECT &quot;value&quot; FROM &quot;a&quot;');
            return &quot;SQLite$v&quot;
         },
         connected_options =&gt; {
            bar =&gt; sub { 2 },
         },
         unconnected_options =&gt; {
            borg =&gt; sub { 'magic ham' },
         },
      },
      { name =&gt; 'SQLite1', parents =&gt; ['SQLite'] },
      { name =&gt; 'SQLite2', parents =&gt; ['SQLite'] },
   ]
 );
</pre> <h2>DRIVER DEFINITION</h2>
<p>Drivers (&quot;DBIx::Introspector::Driver&quot; objects) have the following six attributes:</p> <h3>&quot;name&quot;</h3>
<p>Required. Must be unique among the drivers contained in the introspector.</p> <h3>&quot;parents&quot;</h3>
<p>Arrayref of parent drivers. This allows parent drivers to implement common options among children. So for example on might define a driver for each version of PostgreSQL, and have a parent driver that they all use for common base info.</p> <h3>&quot;connected_determination_strategy&quot;</h3>
<p>This is a code reference that is called as a method on the driver with the &quot;dbh&quot; as the first argument and an optional &quot;dsn&quot; as the second argument. It should return a driver name.</p> <h3>&quot;unconnected_determination_strategy&quot;</h3>
<p>This is a code reference that is called as a method on the driver with the &quot;dsn&quot; as the first argument. It should return a driver name.</p> <h3>&quot;connected_options&quot;</h3>
<p>Hashref of &quot;key value&quot; pairs for detecting information based on the &quot;dbh&quot;. A value that is not a code reference is returned directly, though I suggest non-coderefs all go in the &quot;unconnected_options&quot; so that they may be used without connecting if possilbe.</p>
<p>If a code reference is passed it will get called as a method on the driver with the following list of values:</p>
<dl> 
<dt>&quot;dbh&quot;</dt> 
<dd>This is the connected &quot;dbh&quot; that you can use to introspect the database.</dd> 
<dt>&quot;dsn&quot;</dt> 
<dd>This is the &quot;dsn&quot; passed to &quot;get&quot;, possibly undefined.</dd>
</dl> <h3>&quot;unconnected_options&quot;</h3>
<p>Hashref of &quot;key value&quot; pairs for detecting information based on the &quot;dsn&quot;. A value that is not a code reference is returned directly.</p>
<p>If a code reference is passed it will get called as a method on the driver with the following list value:</p>
<dl> 
<dt>&quot;dsn&quot;</dt> 
<dd>This is the connected &quot;dsn&quot; that you can use to introspect the database.</dd>
</dl> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
