---
title: "ORLite::Migrate::Timeline(3)"
name: "orlite-migrate-timeline"
section: "3"
letter: "o"
url: "/docs/linux/man/3-orlite-migrate-timeline/"
description: "ORLite::Migrate::Timeline – ORLite::Migrate timelines contained in a single class"
---

<p>ORLite::Migrate::Timeline – ORLite::Migrate timelines contained in a single class</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Timeline;
  
  use strict;
  use base 'ORLite::Migrate::Timeline';
  
  sub upgrade1 { $_[0]-&gt;do(&lt;&lt;'END_SQL') }
  CREATE TABLE foo (
      bar INTEGER NOT NULL PRIMARY KEY,
  )
  END_SQL
  
  sub upgrade2 {
      my $self = shift;
      $self-&gt;do('TRUNCATE TABLE foo');
      foreach ( 1 .. 10 ) {
          $self-&gt;do( 'INSERT INTO foo VALUES ( ? )', {}, $_ );
      }
  }
  
  1;</code></pre><h2>DESCRIPTION</h2>
<p>The default ORLite::Migrate timeline implementation makes use of separate Perl &quot;patch&quot; scripts to move the database schema timeline forwards.</p>
<p>This solution is preferred because the separate scripts provide process isolation between your migration and run-time code. That is, the code that migrates the schema a single step forwards is guaranteed to never use the same variables or load the same modules or interact strangely with any other patch scripts, or with the main program.</p>
<p>However, to execute a sub-script your program needs to reliably know where the Perl executable that launched it is and in some situations this is difficult or infeasible.</p>
<p><b>ORLite::Migrate::Timeline</b> provides an alternative mechanism for specifying the migration timeline which adds the ability to run migration timelines in strange Perl environments at the cost of losing process isolation for your patch code.</p>
<p>When using this method, extra caution should be taken to avoid all use of global variables, and to strictly avoid loading large amounts of data into memory or using magic Perl modules such as Aspect or UNIVERSAL::isa which might have a global impact on your program.</p>
<p>To use this method, create a new class which inherits from ORLite::Migrate::Timeline and create a &quot;upgrade1&quot; method. When encountering a new unversioned SQLite database, the migration planner will execute this &quot;upgrade1&quot; method and set the schema version to 1 once completed.</p>
<p>To make further changes to the schema, you add additional &quot;upgrade2&quot;, &quot;upgrade3&quot; and so on.</p> <h2>METHODS</h2>
<p>A series of convenience methods are provided for you by the base class to assist in making your schema patch code simpler and easier.</p> <h3>new</h3>
<pre>  my $timeline = My::Class-&gt;new(
      dbh =&gt; $DBI_db_object,
  );
</pre>
<p>The &quot;new&quot; method is called internally by ORLite::Migrate on the timeline class you specify to construct the timeline object.</p>
<p>The constructor takes a single parameter which should be a DBI::db database connection to your SQLite database.</p>
<p>Returns an instance of your timeline class, or throws an exception (dies) if not passed a DBI connection object, or the database handle is not &quot;AutoCommit&quot;.</p> <h3>upgrade</h3>
<pre>  $timeline-&gt;upgrade(10);
</pre>
<p>The &quot;update&quot; method is called on the timeline object by ORLite::Migrate to trigger the sequential execution of the individual &quot;upgradeN&quot; methods.</p>
<p>The first method to be called will be the method one greater than the current value of the &quot;user_revision&quot; pragma, and the last method to be called will be the target revision, the first parameter to the method.</p>
<p>As all upgrade methods are contained in a single class, a high level of control is assumed and so the execution plan will not be calculated in advance. The &quot;upgrade&quot; method will simply start rolling forwards and keep going until it reaches the target version (or die's trying).</p>
<p>Returns true if all (zero or more) upgrade methods executed without throwing an exception.</p>
<p>Throws an exception (dies) if any &quot;upgradeN&quot; method throws an exception, or if the migration process expects to find a particular numeric &quot;upgradeN&quot; method and cannot do so.</p> <h3>do</h3>
<p>The &quot;do&quot; method is a convenience which provides a direct wrapper over the DBI method &quot;do&quot;. It takes the same parameters and returns the same results.</p> <h3>selectall_arrayref</h3>
<p>The &quot;selectall_arrayref&quot; method is a convenience which provides a direct wrapper over the DBI method &quot;selectall_arrayref&quot;. It takes the same parameters and returns the same results.</p> <h3>selectall_hashref</h3>
<p>The &quot;selectall_hashref&quot; method is a convenience which provides a direct wrapper over the DBI method &quot;selectall_hashref&quot;. It takes the same parameters and returns the same results.</p> <h3>selectcol_arrayref</h3>
<p>The &quot;selectcol_arrayref&quot; method is a convenience which provides a direct wrapper over the DBI method &quot;selectcol_arrayref&quot;. It takes the same parameters and returns the same results.</p> <h3>selectrow_array</h3>
<p>The &quot;selectrow_array&quot; method is a convenience which provides a direct wrapper over the DBI method &quot;selectrow_array&quot;. It takes the same parameters and returns the same results.</p> <h3>selectrow_arrayref</h3>
<p>The &quot;selectrow_arrayref&quot; method is a convenience which provides a direct wrapper over the DBI method &quot;selectrow_arrayref&quot;. It takes the same parameters and returns the same results.</p> <h3>selectrow_hashref</h3>
<p>The &quot;selectrow_hashref&quot; method is a convenience which provides a direct wrapper over the DBI method &quot;selectrow_hashref&quot;. It takes the same parameters and returns the same results.</p> <h3>pragma</h3>
<pre>  # Get a pragma value
  my $locking = $self-&gt;pragma('locking_mode');
  
  # Set a pragma value
  $self-&gt;pragma( synchronous =&gt; 0 );
</pre>
<p>The &quot;pragma&quot; method provides a convenience over the top of the &quot;PRAGMA&quot; SQL statement, and allows the convenience query and change of SQLite pragmas.</p>
<p>For example, if your application wanted to switch SQLite auto vacuuming off and instead control vacuuming of the database manually, you could do something like the following.</p>

<pre>    # Disable auto-vacuuming because we'll only fill this once.
    # Do a one-time vacuum so we start with a clean empty database.
    $dbh-&gt;pragma( auto_vacuum =&gt; 0 );
    $dbh-&gt;do('VACUUM');
</pre> <h3>table_exists</h3>
<p>The &quot;table_exists&quot; method is a convenience to check for the existence of a table already. Most of the time this isn't going to be needed because the schema revisioning itself guarantees there is or is not an existing table of a particular name.</p>
<p>However, occasionally you may encounter a situation where your ORLite module is sharing a SQLite database with other code, or you are taking over control of a table from a plugin, or similar.</p>
<p>In these situations it provides a small amount of added safety to be able to say things like.</p>

<pre>  sub upgrade25 {
      my $self = shift;
      if ( $self-&gt;table_exists('foo') ) {
          $self-&gt;do('DROP TABLE foo');
      }
  }
</pre>
<p>Returns true (1) if the table exists or false (0) if not.</p> <h3>column_exists</h3>
<p>The &quot;column_exists&quot; method is a convenience to check for the existence of a column already. It has somewhat less uses than the similar &quot;table_exists&quot; and is mainly used when a column may exist on various miscellaneous developer versions of databases, or where the table structure may be variable across different groups of users.</p>
<p>Returns true (1) if the table exists or false (0) if not.</p> <h3>dbh</h3>
<p>If you need to do something to the database outside the scope of the methods described above, the &quot;dbh&quot; method can be used to get access to the database connection directly.</p>
<p>This is discouraged as it can allow your migration code to create changes that might cause unexpected problems. However, in the 1% of cases where the methods above are not enough, using it with caution will allow you to make changes that would not otherwise be possible.</p> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=ORLite-Migrate&gt;</p>
<p>For other issues, contact the author.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009 - 2012 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
