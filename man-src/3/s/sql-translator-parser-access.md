---
title: "SQL::Translator::Parser::Access(3)"
name: "sql-translator-parser-access"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-parser-access/"
description: "SQL::Translator::Parser::Access – parser for Access as produced by mdbtools"
---

<p>SQL::Translator::Parser::Access – parser for Access as produced by mdbtools</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  use SQL::Translator::Parser::Access;
  my $translator = SQL::Translator-&gt;new;
  $translator-&gt;parser("SQL::Translator::Parser::Access");</code></pre><h2>DESCRIPTION</h2>
<p>The grammar derived from the MySQL grammar. The input is expected to be something similar to the output of mdbtools (http://mdbtools.sourceforge.net/).</p> <h2>AUTHOR</h2>
<p>Ken Y. Clark &lt;kclark@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Parse::RecDescent, SQL::Translator::Schema.</p>
