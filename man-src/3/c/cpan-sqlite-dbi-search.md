---
title: "CPAN::SQLite::DBI::Search(3)"
name: "cpan-sqlite-dbi-search"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-sqlite-dbi-search/"
description: "CPAN::SQLite::DBI::Search – DBI information for searching the CPAN::SQLite database"
---

<p>CPAN::SQLite::DBI::Search – DBI information for searching the CPAN::SQLite database</p> <h2>VERSION</h2>
<p>version 0.220</p> <h2>DESCRIPTION</h2>
<p>This module provides methods for CPAN::SQLite::Search for searching the &quot;CPAN::SQLite&quot; database. There are two main methods.</p>
<dl> 
<dt>&quot;fetch&quot;</dt> 
<dd>This takes information from &quot;CPAN::SQLite::Search&quot; and sets up a query on the database, returning the results found.</dd> 
<dt>&quot;sql_statement&quot;</dt> 
<dd>This is used by the &quot;fetch&quot; method to construct the appropriate SQL statement.</dd>
</dl> <h2>SEE ALSO</h2>
<p>CPAN::SQLite::Search</p>
