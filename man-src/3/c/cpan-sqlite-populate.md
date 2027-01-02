---
title: "CPAN::SQLite::Populate(3)"
name: "cpan-sqlite-populate"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-sqlite-populate/"
description: "CPAN::SQLite::Populate – create and populate database tables"
---

<p>CPAN::SQLite::Populate – create and populate database tables</p> <h2>VERSION</h2>
<p>version 0.220</p> <h2>DESCRIPTION</h2>
<p>This module is responsible for creating the tables (if &quot;setup&quot; is passed as an option) and then for inserting, updating, or deleting (as appropriate) the relevant information from the indices of <i>CPAN::SQLite::Info</i> and the state information from <i>CPAN::SQLite::State</i>. It does this through the &quot;insert&quot;, &quot;update&quot;, and &quot;delete&quot; methods associated with each table.</p>
<p>Note that the tables are created with the &quot;setup&quot; argument passed into the &quot;new&quot; method when creating the &quot;CPAN::SQLite::Index&quot; object; existing tables will be dropped.</p> <h2>TABLES</h2>
<p>The tables used are described below - the data types correspond to mysql tables, with the corresponding adjustments made if the SQLite database is used.</p> <h3>mods</h3>
<p>This table contains module information, and is created as</p>

<pre>  mod_id INTEGER NOT NULL PRIMARY KEY
  mod_name VARCHAR(100) NOT NULL
  dist_id INTEGER NOT NULL
  mod_abs TEXT
  mod_vers VARCHAR(10)
</pre>
<ul> <li>mod_id <p>This is the primary (unique) key of the table.</p> </li> <li>dist_id <p>This key corresponds to the id of the associated distribution in the &quot;dists&quot; table.</p> </li> <li>mod_name <p>This is the module's name.</p> </li> <li>mod_abs <p>This is a description, if available, of the module.</p> </li> <li>mod_vers <p>This value, if present, gives the version of the module.</p> </li>
</ul> <h3>dists</h3>
<p>This table contains distribution information, and is created as</p>

<pre>  dist_id INTEGER NOT NULL PRIMARY KEY
  dist_name VARCHAR(90) NOT NULL
  auth_id INTEGER NOT NULL
  dist_file VARCHAR(110) NOT NULL
  dist_vers VARCHAR(20)
  dist_abs TEXT
</pre>
<ul> <li>dist_id <p>This is the primary (unique) key of the table.</p> </li> <li>auth_id <p>This corresponds to the CPAN author id of the distribution in the &quot;auths&quot; table.</p> </li> <li>dist_name <p>This corresponds to the distribution name (eg, for <i>My-Distname-0.22.tar.gz</i>, &quot;dist_name&quot; will be &quot;My-Distname&quot;).</p> </li> <li>dist_file <p>This corresponds to the CPAN file name.</p> </li> <li>dist_vers <p>This is the version of the CPAN file (eg, for <i>My-Distname-0.22.tar.gz</i>, &quot;dist_vers&quot; will be 0.22).</p> </li> <li>dist_abs <p>This is a description of the distribution. If not directly supplied, the description for, eg, &quot;Foo::Bar&quot;, if present, will be used for the &quot;Foo-Bar&quot; distribution.</p> </li>
</ul> <h3>auths</h3>
<p>This table contains CPAN author information, and is created as</p>

<pre>  auth_id INTEGER NOT NULL PRIMARY KEY
  cpanid VARCHAR(20) NOT NULL
  fullname VARCHAR(40) NOT NULL
  email TEXT
</pre>
<ul> <li>auth_id <p>This is the primary (unique) key of the table.</p> </li> <li>cpanid <p>This gives the CPAN author id.</p> </li> <li>fullname <p>This is the full name of the author.</p> </li> <li>email <p>This is the supplied email address of the author.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>CPAN::SQLite::Index</p>
