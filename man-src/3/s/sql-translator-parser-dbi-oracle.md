---
title: "SQL::Translator::Parser::DBI::Oracle(3)"
name: "sql-translator-parser-dbi-oracle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-parser-dbi-oracle/"
description: "SQL::Translator::Parser::DBI::Oracle – parser for DBD::Oracle"
---

<p>SQL::Translator::Parser::DBI::Oracle – parser for DBD::Oracle</p> <h2>SYNOPSIS</h2>
<pre><code>See SQL::Translator::Parser::DBI.</code></pre><h2>DESCRIPTION</h2>
<p>Uses DBI introspection methods to determine schema details.</p> <h2>AUTHOR</h2>
<p>Earl Cahill &lt;cpan@spack.net&gt;.</p> <h2>ACKNOWLEDGEMENT</h2>
<p>Initial revision of this module came almost entirely from work done by Todd Hepler &lt;thepler@freeshell.org&gt;. My changes were quite minor (ensuring NAME_uc, changing a couple variable names, skipping tables with a $ in them).</p>
<p>Todd claimed his work to be an almost verbatim copy of SQL::Translator::Parser::DBI::PostgreSQL revision 1.7</p>
<p>For me, the real work happens in DBD::Oracle and DBI, which, also for me, that is the beauty of having introspection methods in DBI.</p> <h2>SEE ALSO</h2>
<p>SQL::Translator, DBD::Oracle.</p>
