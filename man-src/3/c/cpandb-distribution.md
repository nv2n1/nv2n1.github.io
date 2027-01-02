---
title: "CPANDB::Distribution(3)"
name: "cpandb-distribution"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpandb-distribution/"
description: "CPANDB::Distribution – CPANDB class for the distribution table"
---

<p>CPANDB::Distribution – CPANDB class for the distribution table</p> <h2>DESCRIPTION</h2>
<p>TO BE COMPLETED</p> <h2>METHODS</h2> <h3>base</h3>
<pre>  # Returns 'CPANDB'
  my $namespace = CPANDB::Distribution-&gt;base;
</pre>
<p>Normally you will only need to work directly with a table class, and only with one ORLite package.</p>
<p>However, if for some reason you need to work with multiple ORLite packages at the same time without hardcoding the root namespace all the time, you can determine the root namespace from an object or table class with the &quot;base&quot; method.</p> <h3>table</h3>
<pre>  # Returns 'distribution'
  print CPANDB::Distribution-&gt;table;
</pre>
<p>While you should not need the name of table for any simple operations, from time to time you may need it programatically. If you do need it, you can use the &quot;table&quot; method to get the table name.</p> <h3>load</h3>
<pre>  my $object = CPANDB::Distribution-&gt;load( $distribution );
</pre>
<p>If your table has single column primary key, a &quot;load&quot; method will be generated in the class. If there is no primary key, the method is not created.</p>
<p>The &quot;load&quot; method provides a shortcut mechanism for fetching a single object based on the value of the primary key. However it should only be used for cases where your code trusts the record to already exists.</p>
<p>It returns a &quot;CPANDB::Distribution&quot; object, or throws an exception if the object does not exist.</p> <h3>select</h3>
<pre>  # Get all objects in list context
  my @list = CPANDB::Distribution-&gt;select;
  
  # Get a subset of objects in scalar context
  my $array_ref = CPANDB::Distribution-&gt;select(
      'where distribution &gt; ? order by distribution',
      1000,
  );
</pre>
<p>The &quot;select&quot; method executes a typical SQL &quot;SELECT&quot; query on the distribution table.</p>
<p>It takes an optional argument of a SQL phrase to be added after the &quot;FROM distribution&quot; section of the query, followed by variables to be bound to the placeholders in the SQL phrase. Any SQL that is compatible with SQLite can be used in the parameter.</p>
<p>Returns a list of <b>CPANDB::Distribution</b> objects when called in list context, or a reference to an &quot;ARRAY&quot; of <b>CPANDB::Distribution</b> objects when called in scalar context.</p>
<p>Throws an exception on error, typically directly from the DBI layer.</p> <h3>iterate</h3>
<pre>  CPANDB::Distribution-&gt;iterate( sub {
      print $_-&gt;distribution . &quot;\n&quot;;
  } );
</pre>
<p>The &quot;iterate&quot; method enables the processing of large tables one record at a time without loading having to them all into memory in advance.</p>
<p>This plays well to the strength of SQLite, allowing it to do the work of loading arbitrarily large stream of records from disk while retaining the full power of Perl when processing the records.</p>
<p>The last argument to &quot;iterate&quot; must be a subroutine reference that will be called for each element in the list, with the object provided in the topic variable $_.</p>
<p>This makes the &quot;iterate&quot; code fragment above functionally equivalent to the following, except with an O(1) memory cost instead of O(n).</p>

<pre>  foreach ( CPANDB::Distribution-&gt;select ) {
      print $_-&gt;distribution . &quot;\n&quot;;
  }
</pre>
<p>You can filter the list via SQL in the same way you can with &quot;select&quot;.</p>

<pre>  CPANDB::Distribution-&gt;iterate(
      'order by ?', 'distribution',
      sub {
          print $_-&gt;distribution . &quot;\n&quot;;
      }
  );
</pre>
<p>You can also use it in raw form from the root namespace for better control. Using this form also allows for the use of arbitrarily complex queries, including joins. Instead of being objects, rows are provided as &quot;ARRAY&quot; references when used in this form.</p>

<pre>  CPANDB-&gt;iterate(
      'select name from distribution order by distribution',
      sub {
          print $_-&gt;[0] . &quot;\n&quot;;
      }
  );
</pre> <h3>count</h3>
<pre>  # How many objects are in the table
  my $rows = CPANDB::Distribution-&gt;count;
  
  # How many objects 
  my $small = CPANDB::Distribution-&gt;count(
      'where distribution &gt; ?',
      1000,
  );
</pre>
<p>The &quot;count&quot; method executes a &quot;SELECT COUNT(*)&quot; query on the distribution table.</p>
<p>It takes an optional argument of a SQL phrase to be added after the &quot;FROM distribution&quot; section of the query, followed by variables to be bound to the placeholders in the SQL phrase. Any SQL that is compatible with SQLite can be used in the parameter.</p>
<p>Returns the number of objects that match the condition.</p>
<p>Throws an exception on error, typically directly from the DBI layer.</p> <h2>ACCESSORS</h2> <h3>distribution</h3>
<pre>  if ( $object-&gt;distribution ) {
      print &quot;Object has been inserted\n&quot;;
  } else {
      print &quot;Object has not been inserted\n&quot;;
  }
</pre>
<p>Returns true, or throws an exception on error.</p>
<p>REMAINING ACCESSORS TO BE COMPLETED</p> <h2>SQL</h2>
<p>The distribution table was originally created with the following SQL command.</p>

<pre>  CREATE TABLE distribution (
      distribution TEXT NOT NULL PRIMARY KEY,
      version TEXT NULL,
      author TEXT NOT NULL,
      meta INTEGER NOT NULL,
      license TEXT NULL,
      release TEXT NOT NULL,
      uploaded TEXT NULL,
      pass INTEGER NULL,
      fail INTEGER NULL,
      unknown INTEGER NULL,
      na INTEGER NULL,
      rating TEXT NULL,
      ratings INTEGER NOT NULL,
      weight INTEGER NOT NULL,
      volatility INTEGER NOT NULL,
      FOREIGN KEY (author) REFERENCES author (author)
  )
</pre> <h2>SUPPORT</h2>
<p>CPANDB::Distribution is part of the CPANDB API.</p>
<p>See the documentation for CPANDB for more information.</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009 - 2012 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
