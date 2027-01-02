---
title: "SQL::Translator::Parser::Storable(3)"
name: "sql-translator-parser-storable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-parser-storable/"
description: "SQL::Translator::Parser::Storable – parser for Schema objects serialized with the Storable module"
---

<p>SQL::Translator::Parser::Storable – parser for Schema objects serialized <br/> with the Storable module</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  my $translator = SQL::Translator-&gt;new;
  $translator-&gt;parser('Storable');</code></pre><h2>DESCRIPTION</h2>
<p>Slurps in a Schema from a Storable file on disk. You can then turn the data into a database tables or graphs.</p> <h2>SEE ALSO</h2>
<p>SQL::Translator.</p> <h2>AUTHOR</h2>
<p>Paul Harrington &lt;harringp@deshaw.com&gt;.</p>
