---
title: "Tangram::Driver::mysql(3)"
name: "tangram-driver-mysql"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-driver-mysql/"
description: "Tangram::Driver::mysql – Orthogonal Object Persistence in Mysql databases"
---

<p>Tangram::Driver::mysql – Orthogonal Object Persistence in Mysql databases</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tangram;
   use Tangram::Driver::mysql;
   $schema = Tangram::Driver::mysql-&gt;schema( $hashref );
   Tangram::Driver::mysql-&gt;deploy($schema, $dbh);
      
   $storage = Tangram::Driver::mysql-&gt;connect( $schema,
      $data_source, $username, $password );
   $storage-&gt;disconnect();
   Tangram::Driver::mysql-&gt;retreat($schema, $dbh);</code></pre><h2>DESCRIPTION</h2>
<p>This is the entry point in the mysql-specific object-relational persistence backend.</p>
<p>This backend makes use of Mysql extensions SELECT GET_LOCK, SELECT RELEASE_LOCK and LAST_INSERT_ID to safely allocate object ids in the absence of transactions.</p>
<p>The vanilla Relational backend may not be used with Mysql databases in multiprogramming context.</p> <h2>METHODS</h2>
<p>This backend does not add any methods; for a description of available methods, see Tangram::Relational.</p>
