---
title: "Tangram::Driver::Oracle(3)"
name: "tangram-driver-oracle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-driver-oracle/"
description: "Tangram::Driver::Oracle – Orthogonal Object Persistence in Oracle databases"
---

<p>Tangram::Driver::Oracle – Orthogonal Object Persistence in Oracle databases</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tangram;
   use Tangram::Driver::Oracle;
   $schema = Tangram::Driver::Oracle-&gt;schema( $hashref );
   Tangram::Driver::Oracle-&gt;deploy($schema, $dbh);
      
   $storage = Tangram::Driver::Oracle-&gt;connect( $schema,
      $data_source, $username, $password );
   $storage-&gt;disconnect();
   Tangram::Driver::Oracle-&gt;retreat($schema, $dbh);</code></pre><h2>DESCRIPTION</h2>
<p>This is the entry point in the Oracle-specific object-relational persistence backend.</p>
<p>This module performs the following</p> <h2>METHODS</h2>
<p>This backend does not add any methods; for a description of available methods, see Tangram::Relational.</p>
