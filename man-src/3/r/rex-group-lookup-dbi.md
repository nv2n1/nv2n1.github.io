---
title: "Rex::Group::Lookup::DBI(3)"
name: "rex-group-lookup-dbi"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-group-lookup-dbi/"
description: "Rex::Group::Lookup::DBI – read hostnames and groups from a DBI source"
---

<p>Rex::Group::Lookup::DBI – read hostnames and groups from a DBI source</p> <h2>DESCRIPTION</h2>
<p>With this module you can define hostgroups out of an DBI source.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Group::Lookup::DBI;
 groups_dbi "dsn", "user", "password", "SQL request";</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>groups_dbi($dsn, $user, $password, $sql)</h3>
<p>With this function you can read groups from DBI source. Example:</p>

<pre> groups_dbi( 'DBI:mysql:rex;host=db01',
   user             =&gt; 'username',
   password         =&gt; 'password',
   sql              =&gt; &quot;SELECT * FROM HOST&quot;,
   create_all_group =&gt; TRUE);
</pre> <h3>Database sample for MySQL</h3>
<pre> CREATE TABLE IF NOT EXISTS `HOST` (
   `ID` int(11) NOT NULL,
   `GROUP` varchar(255) DEFAULT NULL,
   `HOST` varchar(255) NOT NULL,
   PRIMARY KEY (`ID`)
 );
</pre> <h3>Data sample for MySQL</h3>
<pre> INSERT INTO `HOST` (`ID`, `GROUP`, `HOST`) VALUES
   (1, 'db', 'db01'),
   (2, 'db', 'db02'),
   (3, 'was', 'was01'),
   (4, 'was', 'was02');
</pre>
