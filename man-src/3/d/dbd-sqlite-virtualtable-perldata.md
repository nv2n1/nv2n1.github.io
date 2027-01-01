---
title: "DBD::SQLite::VirtualTable::PerlData(3)"
name: "dbd-sqlite-virtualtable-perldata"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-sqlite-virtualtable-perldata/"
description: "DBD::SQLite::VirtualTable::PerlData – virtual table hooked to Perl data"
---

<p>DBD::SQLite::VirtualTable::PerlData -- virtual table hooked to Perl data</p> <h2>SYNOPSIS</h2>
<p>Within Perl :</p><pre><code>  $dbh-&gt;sqlite_create_module(perl =&gt; "DBD::SQLite::VirtualTable::PerlData");</code></pre><p>Then, within SQL :</p><pre><code>  CREATE VIRTUAL TABLE atbl USING perl(foo, bar, etc,
                                       arrayrefs="some::global::var::aref")
  CREATE VIRTUAL TABLE htbl USING perl(foo, bar, etc,
                                       hashrefs="some::global::var::href")
  CREATE VIRTUAL TABLE ctbl USING perl(single_col
                                       colref="some::global::var::ref")
  SELECT foo, bar FROM atbl WHERE ...;</code></pre><h2>DESCRIPTION</h2>
<p>A &quot;PerlData&quot; virtual table is a database view on some datastructure within a Perl program. The data can be read or modified both from SQL and from Perl. This is useful for simple import/export operations, for debugging purposes, for joining data from different sources, etc.</p> <h2>PARAMETERS</h2>
<p>Parameters for creating a &quot;PerlData&quot; virtual table are specified within the &quot;CREATE VIRTUAL TABLE&quot; statement, mixed with regular column declarations, but with an '=' sign.</p>
<p>The only authorized (and mandatory) parameter is the one that specifies the Perl datastructure to which the virtual table is bound. It must be given as the fully qualified name of a global variable; the parameter can be one of three different kinds :</p>
<dl> 
<dt>&quot;arrayrefs&quot;</dt> 
<dd>arrayref that contains an arrayref for each row. Each such row will have a size equivalent to the number of columns declared for the virtual table.</dd> 
<dt>&quot;hashrefs&quot;</dt> 
<dd>arrayref that contains a hashref for each row. Keys in each hashref should correspond to the columns declared for the virtual table.</dd> 
<dt>&quot;colref&quot;</dt> 
<dd>arrayref that contains a single scalar for each row; obviously, this is a single-column virtual table.</dd>
</dl> <h2>USAGE</h2> <h3>Common part of all examples : declaring the module</h3>
<p>In all examples below, the common part is that the Perl program should connect to the database and then declare the &quot;PerlData&quot; virtual table module, like this</p>

<pre>  # connect to the database
  my $dbh = DBI-&gt;connect(&quot;dbi:SQLite:dbname=$dbfile&quot;, '', '',
                          {RaiseError =&gt; 1, AutoCommit =&gt; 1});
                          # or any other options suitable to your needs
  
  # register the module
  $dbh-&gt;sqlite_create_module(perl =&gt; &quot;DBD::SQLite::VirtualTable::PerlData&quot;);
</pre>
<p>Then create a global arrayref variable, using &quot;our&quot; instead of &quot;my&quot;, so that the variable is stored in the symbol table of the enclosing module.</p>

<pre>  package Foo::Bar; # could as well be just &quot;main&quot;
  our $rows = [ ... ];
</pre>
<p>Finally, create the virtual table and bind it to the global variable (here we assume that @$rows contains arrayrefs) :</p>

<pre>  $dbh-&gt;do('CREATE VIRTUAL TABLE temp.vtab'
          .'  USING perl(col1 INT, col2 TEXT, etc,
                         arrayrefs=&quot;Foo::Bar::rows');
</pre>
<p>In most cases, the virtual table will be for temporary use, which is the reason why this example prepends &quot;temp.&quot; in front of the table name : this tells SQLite to cleanup that table when the database handle will be disconnected, without the need to emit an explicit DROP statement.</p>
<p>Column names (and optionally their types) are specified in the virtual table declaration, just like for any regular table.</p> <h3>Arrayref example : statistics from files</h3>
<p>Let's suppose we want to perform some searches over a collection of files, where search constraints may be based on some of the fields returned by stat, such as the size of the file or its last modify time. Here is a way to do it with a virtual table :</p>

<pre>  my @files = ... ; # list of files to inspect
  # apply the L&lt;stat&gt; function to each file
  our $file_stats = [ map { [ $_, stat $_ ] } @files];
  # create a temporary virtual table
  $dbh-&gt;do(&lt;&lt;&quot;&quot;);
     CREATE VIRTUAL TABLE temp.file_stats'
        USING perl(path, dev, ino, mode, nlink, uid, gid, rdev, size,
                         atime, mtime, ctime, blksize, blocks,
                   arrayrefs=&quot;main::file_stats&quot;);
  # search files
  my $sth = $dbh-&gt;prepare(&lt;&lt;&quot;&quot;);
    SELECT * FROM file_stats 
      WHERE mtime BETWEEN ? AND ?
        AND uid IN (...)
</pre> <h3>Hashref example : unicode characters</h3>
<p>Given any unicode character, the &quot;charinfo&quot; in Unicode::UCD function returns a hashref with various bits of information about that character. So this can be exploited in a virtual table :</p>

<pre>  use Unicode::UCD 'charinfo';
  our $chars = [map {charinfo($_)} 0x300..0x400]; # arbitrary subrange
  # create a temporary virtual table
  $dbh-&gt;do(&lt;&lt;&quot;&quot;);
    CREATE VIRTUAL TABLE charinfo USING perl(
      code, name, block, script, category,
      hashrefs=&quot;main::chars&quot;
     )
  # search characters
  my $sth = $dbh-&gt;prepare(&lt;&lt;&quot;&quot;);
    SELECT * FROM charinfo 
     WHERE script='Greek' 
       AND name LIKE '%SIGMA%'
</pre> <h3>Colref example: SELECT WHERE ... IN ...</h3>
<p><i>Note: The idea for the following example is borrowed from the</i> <i></i><i>&quot;test_intarray.h&quot;</i><i> file in SQLite's source</i> <i>(&lt;http://www.sqlite.org/src&gt;).</i></p>
<p>A &quot;colref&quot; virtual table is designed to facilitate using an array of values as the right-hand side of an IN operator. The usual syntax for IN is to prepare a statement like this:</p>

<pre>    SELECT * FROM table WHERE x IN (?,?,?,...,?);
</pre>
<p>and then bind individual values to each of the ? slots; but this has the disadvantage that the number of values must be known in advance. Instead, we can store values in a Perl array, bind that array to a virtual table, and then write a statement like this</p>

<pre>    SELECT * FROM table WHERE x IN perl_array;
</pre>
<p>Here is how such a program would look like :</p>

<pre>  # connect to the database
  my $dbh = DBI-&gt;connect(&quot;dbi:SQLite:dbname=$dbfile&quot;, '', '',
                          {RaiseError =&gt; 1, AutoCommit =&gt; 1});
  
  # Declare a global arrayref containing the values. Here we assume
  # they are taken from @ARGV, but any other datasource would do.
  # Note the use of &quot;our&quot; instead of &quot;my&quot;.
  our $values = \@ARGV; 
  
  # register the module and declare the virtual table
  $dbh-&gt;sqlite_create_module(perl =&gt; &quot;DBD::SQLite::VirtualTable::PerlData&quot;);
  $dbh-&gt;do('CREATE VIRTUAL TABLE temp.intarray'
          .'  USING perl(i INT, colref=&quot;main::values');
  
  # now we can SELECT from another table, using the intarray as a constraint
  my $sql    = &quot;SELECT * FROM some_table WHERE some_col IN intarray&quot;;
  my $result = $dbh-&gt;selectall_arrayref($sql);
</pre>
<p>Beware that the virtual table is read-write, so the statement below would push 99 into @ARGV !</p>

<pre>  INSERT INTO intarray VALUES (99);
</pre> <h2>AUTHOR</h2>
<p>Laurent Dami &lt;dami@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright Laurent Dami, 2014.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
