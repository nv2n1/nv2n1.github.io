---
title: "SQL::Translator::Parser::DB2(3)"
name: "sql-translator-parser-db2"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-parser-db2/"
description: "SQL::Translator::Parser::DB2 – parser for DB2"
---

<p>SQL::Translator::Parser::DB2 – parser for DB2</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  use SQL::Translator::Parser::DB2;
  my $translator = SQL::Translator-&gt;new;
  $translator-&gt;parser("SQL::Translator::Parser::DB2");</code></pre><h2>DESCRIPTION</h2>
<p>This is a grammar for parsing CREATE statements for DB2</p> <h2>AUTHOR</h2>
<p>Jess Robinson &lt;cpan@desert-island.me.uk&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Parse::RecDescent, SQL::Translator::Schema.</p>
