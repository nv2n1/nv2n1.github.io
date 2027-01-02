---
title: "DBIx::Introspector::Advent(3)"
name: "dbix-introspector-advent"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-introspector-advent/"
description: "DBIx::Introspector::Advent – Original Announcement of ::ResultSet::DateMethods1"
---

<p>DBIx::Introspector::Advent – Original Announcement of ::ResultSet::DateMethods1</p> <h2>VERSION</h2>
<p>version 0.001005</p>  <h2>TEXT</h2>
<p>A common (but rarely acknowledged) problem when writing portable SQL is accurately detecting what kind of database you are connected to, and sometimes how you have connected. The typical solution is to assume that your database driver has a one-to-one mapping to your database. This works for many cases, for example many people only use &quot;DBD::mysql&quot; to connect to mysql, &quot;DBD::Pg&quot; to connect to Postgres, and &quot;DBD::SQLite&quot; to connect to SQLite.</p>
<p>The problem comes when you use a more generic driver. For example &quot;DBD::ODBC&quot; can connect to any database that supports ODBC (which includes mysql, Postgres, Oracle, and probably most importantly SQL Server.) Often users assume that ODBC means SQL Server but that's clearly not correct.</p>
<p>&quot;DBIx::Introspector&quot; solves this problem (as well as one other.) It has a basic but mostly complete set of detection methods. If, after it is released, there are problems discovered in the detection methods, the user can easily swap in new detection methods. The other feature that &quot;DBIx::Introspector&quot; gives the user is a way to query database handles (or DSN's) for various pieces of information.</p> <h3>How can I use it?</h3>
<p>For starters, you need to define a new &quot;DBIx::Introspector&quot;. Let's pretend we are writing some program that needs to concatenate stuff in the database, and should support some major databases. This code would probably be sufficient:</p>

<pre> my $d = DBIx::Introspector-&gt;new(drivers =&gt; '2013-12.01');
 # standard dialects
 $d-&gt;decorate_driver_unconnected(Pg     =&gt; concat_sql =&gt; '? || ?');
 $d-&gt;decorate_driver_unconnected(SQLite =&gt; concat_sql =&gt; '? || ?');
 # non-standard
 $d-&gt;decorate_driver_unconnected(MSSQL  =&gt; concat_sql =&gt; '? + ?');
 $d-&gt;decorate_driver_unconnected(mysql  =&gt; concat_sql =&gt; 'CONCAT( ?, ? )');
</pre>
<p>First, note that we specify a string (&quot;2013-12.01&quot;) for drivers. In order to maintain backwards compatibility &quot;DBIx::Introspector&quot; forces the user to request a driver set. Currently just one set exists, which attempts to match what DBIx::Class does internally at the time of release.</p>
<p>Next, the &quot;decorate_driver_unconnected&quot; call; &quot;unconnected&quot; is because these facts could be determined whether we were connected to the database or not. An example of a connected fact might be the following:</p>

<pre> $d-&gt;decorate_driver_connected(
   MSSQL =&gt; full_version =&gt; sub {
      my ($ret) = $_[1]-&gt;selectcol_arrayref('SELECT @@VERSION');
      return $ret
   },
 );
</pre>
<p>The above code uses a connected &quot;dbh&quot; to ask SQL Server what the versions are of the database, OS, patchlevel, etc.</p>
<p>Note that because this is basically a bespoke prototypical object system you can easily add and replace drivers:</p>

<pre> $d-&gt;replace_driver({
   name =&gt; 'MSSQL',
   connected_determination_strategy =&gt; sub {
      my %to = (
         11 =&gt; '2012',
         10 =&gt; '2008',
         9 =&gt; '2005',
      );
      my ($ver) =
         $_[1]-&gt;selectcol_arrayref(q(SELECT SERVERPROPERTY('ProductVersion')));
      my ($major) = $ver =~ m/^(\d+)\./;
      my $to = $to{$ver} || '-OlderThanDirt', # or newer, but it's a demo
      return &quot;MSSQL$to&quot;
   },
 });
 $d-&gt;add_driver($_) for qw({
   name =&gt; 'MSSQL2000',
   unconnected_options =&gt; { pagination_method =&gt; 'top' },
 },{
   name =&gt; 'MSSQL2005',
   unconnected_options =&gt; { pagination_method =&gt; 'rno' },
 },{
   name =&gt; 'MSSQL2008',
   unconnected_options =&gt; { pagination_method =&gt; 'rno' },
 },{
   name =&gt; 'MSSQL2012',
   unconnected_options =&gt; { pagination_method =&gt; 'sql2012' },
 },{
   name =&gt; 'MSSQL-OlderThanDirt',
   # documentation doesn't get this old, so who knows!
 });
</pre>
<p>This code replaces the MSSQL driver with one that has another layer of detection based on version, and then adds drivers for each (sensible) version. The &quot;unconnected_options&quot; define a known pagination methods for reasonably recent versions of SQL Server.</p> <h3>What's next?</h3>
<p>For &quot;DBIx::Introspector&quot;, there are probably more drivers that could be defined. Additionally a standard set of facts would be very handy. Caching the detection might be worthwhile, but I'd rather wait until someone notices a speed issue before doing that.</p>
<p>On top of that, a number of doors are opened by &quot;DBIx::Introspector&quot;. For example, the long dormant DBIx::Exceptions &lt;https://github.com/frioux/DBIx-Exceptions&gt; has been blocking on exactly this problem. Furthermore a number of already existing modules could be improved by the use of &quot;DBIx::Introspector&quot;, most notably DBIx::Connector, which doesn't work for anything using ODBC, ADO, and other non-one-to-one drives.</p> <h2>AUTHOR</h2>
<p>Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux+cpan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Arthur Axel &quot;fREW&quot; Schmidt.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
