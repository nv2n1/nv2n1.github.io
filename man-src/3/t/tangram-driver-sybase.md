---
title: "Tangram::Driver::Sybase(3)"
name: "tangram-driver-sybase"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-driver-sybase/"
description: "Tangram::Sybase – Orthogonal Object Persistence in Sybase databases"
---

<p>Tangram::Sybase – Orthogonal Object Persistence in Sybase databases</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tangram;
   use Tangram::Sybase;
   $schema = Tangram::Sybase-&gt;schema( $hashref );
   Tangram::Sybase-&gt;deploy($schema, $dbh);
      
   $storage = Tangram::Sybase-&gt;connect( $schema,
      $data_source, $username, $password );
   $storage-&gt;disconnect();
   Tangram::Sybase-&gt;retreat($schema, $dbh);</code></pre><h2>DESCRIPTION</h2>
<p>This is the entry point in the Sybase-specific object-relational persistence backend.</p>
<p>Sybase only supports a single prepared statement per connection. This backend disables the usage of prepared statements.</p>
<p>The vanilla Relational backend may not be used with Sybase databases.</p> <h2>METHODS</h2>
<p>This backend does not add any methods; for a description of available methods, see Tangram::Relational.</p> <h2>WARNING</h2>
<p>This backend has not been tested in quite some time. Is the database even called &quot;Sybase&quot; any more?</p>
