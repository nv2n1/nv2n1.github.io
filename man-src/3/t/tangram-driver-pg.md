---
title: "Tangram::Driver::Pg(3)"
name: "tangram-driver-pg"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-driver-pg/"
description: "Tangram::Driver::Pg – Orthogonal Object Persistence in PostgreSQL databases"
---

<p>Tangram::Driver::Pg – Orthogonal Object Persistence in PostgreSQL databases</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tangram;
   use Tangram::Driver::Pg;
   $schema = Tangram::Driver::Pg-&gt;schema( $hashref );
   Tangram::Driver::Pg-&gt;deploy($schema, $dbh);
   $storage = Tangram::Driver::Pg-&gt;connect( $schema,
      $data_source, $username, $password );
   $storage-&gt;disconnect();
   Tangram::Driver::Pg-&gt;retreat($schema, $dbh);</code></pre><h2>DESCRIPTION</h2>
<p>This is the entry point in the Pg-specific object-relational persistence backend.</p>
<p>This module performs the following:</p> <h2>METHODS</h2>
<p>This backend does not add any methods; for a description of available methods, see Tangram::Relational.</p> <h2>ERRATA</h2>
<p>Tangram::Type::Dump::Storable objects are first encoded with MIME::Base64, because Tangram does not currently have an easy mechanism for calling &quot;DBI-&gt;bind_param()&quot; at the appropriate time to flag the column as binary.</p>
<p>Tangram::Type::Dump::Perl objects are stored as &quot;BYTEA&quot; columns, which as of DBD::Pg 1.31, also do not get correctly escaped by the DBD driver. This also affects the (as-yet not fully functional) Tangram::Type::Dump::YAML back-end, which might put &quot;\&quot; characters into a YAML document.</p>
<p>It is recommended to use the &quot;storable&quot; type with Tangram::Type::Dump::Any for this reason.</p>
