---
title: "SQL::Translator::Parser::DBI::PostgreSQL(3)"
name: "sql-translator-parser-dbi-postgresql"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-parser-dbi-postgresql/"
description: "SQL::Translator::Parser::DBI::PostgreSQL – parser for DBD::Pg"
---

<p>SQL::Translator::Parser::DBI::PostgreSQL – parser for DBD::Pg</p> <h2>SYNOPSIS</h2>
<pre><code>See SQL::Translator::Parser::DBI.</code></pre><h2>DESCRIPTION</h2>
<p>Uses DBI to query PostgreSQL system tables to determine schema structure.</p> <h2>CONFIGURATION</h2>
<p>You can specify the following for &quot;parser_args&quot; in SQL::Translator :</p> <h3>deconstruct_enum_types</h3>
<p>If set to a true value, the parser will look for column types which are user-defined Enums, and generate a column definition like:</p>

<pre>  {
    data_type =&gt; 'enum',
    extra =&gt; {
      custom_type_name =&gt; 'MyEnumType',
      list =&gt; [ 'enum_val_1', 'enum_val_2', ... ],
    }
  }
</pre>
<p>This makes a proper round-trip with SQL::Translator::Producer::PostgreSQL (which re-creates the custom enum type if &quot;producer_args-&gt;{postgres_version} &gt;= 8.003&quot;) and can be translated to other engines.</p>
<p>If the option is false (the default) you would just get</p>

<pre>  { data_type =&gt; 'MyEnumType' }
</pre>
<p>with no provided method to translate it to other SQL engines.</p> <h2>AUTHOR</h2>
<p>Scott Cain &lt;cain@cshl.edu&gt;, previous author: Paul Harrington &lt;harringp@deshaw.com&gt;.</p> <h2>SEE ALSO</h2>
<p>SQL::Translator, DBD::Pg.</p>
