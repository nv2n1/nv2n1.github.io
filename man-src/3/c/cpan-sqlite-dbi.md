---
title: "CPAN::SQLite::DBI(3)"
name: "cpan-sqlite-dbi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-sqlite-dbi/"
description: "CPAN::SQLite::DBI – DBI information for the CPAN::SQLite database"
---

<p>CPAN::SQLite::DBI – DBI information for the CPAN::SQLite database</p> <h2>VERSION</h2>
<p>version 0.220</p> <h2>DESCRIPTION</h2>
<p>This module is used by CPAN::SQLite::Index and CPAN::SQLite::Search to set up some basic database information. It exports two variables:</p>
<dl> 
<dt>$tables</dt> 
<dd>This is a hash reference whose keys are the table names, with corresponding values being hash references whose keys are the columns of the table and values being the associated data types.</dd> 
<dt>$dbh</dt> 
<dd>This is a DBI database handle used to connect to the database.</dd>
</dl>
<p>The main method of this module is &quot;make&quot;, which is used to make the tables of the database.</p> <h2>SEE ALSO</h2>
<p>CPAN::SQLite::Index and CPAN::SQLite::Search</p>
