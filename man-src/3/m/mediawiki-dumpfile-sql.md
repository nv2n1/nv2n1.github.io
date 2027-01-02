---
title: "MediaWiki::DumpFile::SQL(3)"
name: "mediawiki-dumpfile-sql"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mediawiki-dumpfile-sql/"
description: "MediaWiki::DumpFile::SQL – Process SQL dump files from a MediaWiki instance"
---

<p>MediaWiki::DumpFile::SQL – Process SQL dump files from a MediaWiki instance</p> <h2>SYNOPSIS</h2>
<pre><code>  use MediaWiki::DumpFile::SQL;
  
  $sql = MediaWiki::DumpFile::SQL-&gt;new('dumpfile.sql');
  #many compression formats are supported
  $sql = MediaWiki::DumpFile::SQL-&gt;new('dumpfile.sql.gz');
  $sql = MediaWiki::DumpFile::SQL-&gt;new('dumpfile.sql.bz2');
  $sql = MediaWiki::DumpFile::SQL-&gt;new(\*FH);
  
  @schema = $sql-&gt;schema;
  $name = $sql-&gt;table_name;
  
  while(defined($row = $sql-&gt;next)) {
        #do something with the data from the row
  }</code></pre><h2>FUNCTIONS</h2> <h3>new</h3>
<p>This is the constructor for this package. It is called with a single parameter: the location of a MediaWiki SQL dump file or a reference to an already open file handle.</p>
<p>Only the definition and data for the <b>first</b> table in a SQL dump file is processed.</p> <h3>next</h3>
<p>Returns a hash reference where the key is the column name from the table and the value of the hash is the value for that column and row. Returns undef when there is no more data available.</p> <h3>table_name</h3>
<p>Returns a string of the table name that was discovered in the dump file.</p> <h3>table_statement</h3>
<p>Returns a string of the unparsed CREATE TABLE statement straight from the dump file.</p> <h3>schema</h3>
<p>Returns a list that represents the table schema as it was parsed by this module. Each item in the list is a reference to an array with two elements. The first element is the name of the row and the second element is the MySQL datatype associated with the row. The list is in an identical order as the definitions in the CREATE TABLE statement.</p> <h2>AUTHOR</h2>
<p>Tyler Riddle, &quot;&lt;triddle at gmail.com&gt;&quot;</p> <h2>BUGS</h2>
<p>Please see MediaWiki::DumpFile for information on how to report bugs in this software.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 &quot;Tyler Riddle&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
