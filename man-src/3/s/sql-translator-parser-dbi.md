---
title: "SQL::Translator::Parser::DBI(3)"
name: "sql-translator-parser-dbi"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-parser-dbi/"
description: "SQL::Translator::Parser::DBI – \"parser\" for DBI handles"
---

<p>SQL::Translator::Parser::DBI – &quot;parser&quot; for DBI handles</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBI;
  use SQL::Translator;
  my $dbh = DBI-&gt;connect('dsn', 'user', 'pass',
      {
          RaiseError       =&gt; 1,
          FetchHashKeyName =&gt; 'NAME_lc',
      }
  );
  my $translator  =  SQL::Translator-&gt;new(
      parser      =&gt; 'DBI',
      parser_args =&gt; {
          dbh =&gt; $dbh,
      },
  );</code></pre><p>Or:</p><pre><code>  use SQL::Translator;
  my $translator      =  SQL::Translator-&gt;new(
      parser          =&gt; 'DBI',
      parser_args     =&gt; {
          dsn         =&gt; 'dbi:mysql:FOO',
          db_user     =&gt; 'guest',
          db_password =&gt; 'password',
    }
  );</code></pre><h2>DESCRIPTION</h2>
<p>This parser accepts an open database handle (or the arguments to create one) and queries the database directly for the information.</p>
<p>The following are acceptable arguments:</p>
<ul> <li>dbh <p>An open DBI database handle. NB: Be sure to create the database with the &quot;FetchHashKeyName =&gt; 'NAME_lc'&quot; option as all the DBI parsers expect lowercased column names.</p> </li> <li>dsn <p>The DSN to use for connecting to a database.</p> </li> <li>db_user <p>The user name to use for connecting to a database.</p> </li> <li>db_password <p>The password to use for connecting to a database.</p> </li>
</ul>
<p>There is no need to specify which type of database you are querying as this is determined automatically by inspecting $dbh-&gt;{'Driver'}{'Name'}. If a parser exists for your database, it will be used automatically; if not, the code will fail automatically (and you can write the parser and contribute it to the project!).</p>
<p>Currently parsers exist for the following databases:</p>
<ul> <li>MySQL</li> <li>SQLite</li> <li>Sybase</li> <li>PostgreSQL (still experimental)</li>
</ul>
<p>Most of these parsers are able to query the database directly for the structure rather than parsing a text file. For large schemas, this is probably orders of magnitude faster than traditional parsing (which uses Parse::RecDescent, an amazing module but really quite slow).</p>
<p>Though no Oracle parser currently exists, it would be fairly easy to query an Oracle database directly by using DDL::Oracle to generate a DDL for the schema and then using the normal Oracle parser on this. Perhaps future versions of SQL::Translator will include the ability to query Oracle directly and skip the parsing of a text file, too.</p> <h2>AUTHOR</h2>
<p>Ken Y. Clark &lt;kclark@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>DBI, SQL::Translator.</p>
