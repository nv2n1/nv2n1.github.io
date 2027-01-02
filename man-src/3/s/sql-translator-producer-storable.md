---
title: "SQL::Translator::Producer::Storable(3)"
name: "sql-translator-producer-storable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-storable/"
description: "SQL::Translator::Producer::Storable – serializes the SQL::Translator::Schema object via the Storable module"
---

<p>SQL::Translator::Producer::Storable – serializes the SQL::Translator::Schema <br/> object via the Storable module</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  my $translator = SQL::Translator-&gt;new;
  $translator-&gt;producer('Storable');</code></pre><h2>DESCRIPTION</h2>
<p>This module uses Storable to serialize a schema to a string so that it can be saved to disk. Serializing a schema and then calling producers on the stored can realize significant performance gains when parsing takes a long time.</p> <h2>AUTHOR</h2>
<p>Paul Harrington &lt;harringp@deshaw.com&gt;.</p> <h2>SEE ALSO</h2>
<p>SQL::Translator, SQL::Translator::Schema, Storable.</p>
