---
title: "Tangram::Driver::SQLite(3)"
name: "tangram-driver-sqlite"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-driver-sqlite/"
description: "Tangram::Driver::SQLite – Orthogonal Object Persistence in SQLite databases"
---

<p>Tangram::Driver::SQLite – Orthogonal Object Persistence in SQLite databases</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tangram;
   use Tangram::Driver::SQLite;
   $schema = Tangram::Driver::SQLite-&gt;schema( $hashref );
   Tangram::Driver::SQLite-&gt;deploy($schema, $dbh);
   $storage = Tangram::Driver::SQLite-&gt;connect( $schema,
      $data_source, $username, $password );
   $storage-&gt;disconnect();
   Tangram::Driver::SQLite-&gt;retreat($schema, $dbh);</code></pre><h2>DESCRIPTION</h2>
<p>This is the entry point in the SQLite-specific object-relational persistence backend.</p> <h2>ERRATA</h2>
<p>For reasons similar to the Tangram::Driver::Pg module, this back-end automatically encodes Tangram::Type::Dump::Storable objects via MIME::Base64 to avoid truncation of values on NUL bytes.</p>
<p>Also, note that despite what is mentioned on the front page of www.sqlite.org, SQLite is not actually an ACID database; any writer to the database has to wait for all other writers to finish before they can begin their transaction.</p>
<p>So make sure you start and complete your transactions as quickly as possible with this back-end.</p>
