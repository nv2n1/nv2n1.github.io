---
title: "SQL::Translator::Producer::POD(3)"
name: "sql-translator-producer-pod"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-producer-pod/"
description: "SQL::Translator::Producer::POD – POD producer for SQL::Translator"
---

<p>SQL::Translator::Producer::POD – POD producer for SQL::Translator</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  my $t = SQL::Translator-&gt;new( parser =&gt; '...', producer =&gt; 'POD', '...' );
  print $t-&gt;translate;</code></pre><h2>DESCRIPTION</h2>
<p>Creates a POD description of each table, field, index, and constraint. A good starting point for text documentation of a schema. You can easily convert the output to HTML or text using &quot;perldoc&quot; or other interesting formats using Pod::POM or Template::Toolkit's POD plugin.</p> <h2>AUTHOR</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p> <h3>CONTRIBUTORS</h3>
<p>Jonathan Yu &lt;frequency@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>perldoc, perlpod, Pod::POM, Template::Manual::Plugins.</p>
