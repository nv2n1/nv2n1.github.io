---
title: "SQL::Translator::Parser::DBIx::Class(3)"
name: "sql-translator-parser-dbix-class"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-parser-dbix-class/"
description: "SQL::Translator::Parser::DBIx::Class – Create a SQL::Translator schema from a DBIx::Class::Schema instance"
---

<p>SQL::Translator::Parser::DBIx::Class – Create a SQL::Translator schema from a DBIx::Class::Schema instance</p> <h2>SYNOPSIS</h2>
<pre><code> ## Via DBIx::Class
 use MyApp::Schema;
 my $schema = MyApp::Schema-&gt;connect("dbi:SQLite:something.db");
 $schema-&gt;create_ddl_dir();
 ## or
 $schema-&gt;deploy();
 ## Standalone
 use MyApp::Schema;
 use SQL::Translator;
 my $schema = MyApp::Schema-&gt;connect;
 my $trans  = SQL::Translator-&gt;new (
      parser      =&gt; 'SQL::Translator::Parser::DBIx::Class',
      parser_args =&gt; {
          dbic_schema =&gt; $schema,
          add_fk_index =&gt; 0,
          sources =&gt; [qw/
            Artist
            CD
          /],
      },
      producer    =&gt; 'SQLite',
     ) or die SQL::Translator-&gt;error;
 my $out = $trans-&gt;translate() or die $trans-&gt;error;</code></pre><h2>DESCRIPTION</h2>
<p>This class requires SQL::Translator installed to work.</p>
<p>&quot;SQL::Translator::Parser::DBIx::Class&quot; reads a DBIx::Class schema, interrogates the columns, and stuffs it all in an $sqlt_schema object.</p>
<p>Its primary use is in deploying database layouts described as a set of DBIx::Class classes, to a database. To do this, see &quot;deploy&quot; in DBIx::Class::Schema.</p>
<p>This can also be achieved by having DBIx::Class export the schema as a set of SQL files ready for import into your database, or passed to other machines that need to have your application installed but don't have SQL::Translator installed. To do this see &quot;create_ddl_dir&quot; in DBIx::Class::Schema.</p> <h2>PARSER OPTIONS</h2> <h3>dbic_schema</h3>
<p>The DBIx::Class schema (either an instance or a class name) to be parsed. This argument is in fact optional - instead one can supply it later at translation time as an argument to &quot;translate&quot; in SQL::Translator. In other words both of the following invocations are valid and will produce conceptually identical output:</p>

<pre>  my $yaml = SQL::Translator-&gt;new(
    parser =&gt; 'SQL::Translator::Parser::DBIx::Class',
    parser_args =&gt; {
      dbic_schema =&gt; $schema,
    },
    producer =&gt; 'SQL::Translator::Producer::YAML',
  )-&gt;translate;
  my $yaml = SQL::Translator-&gt;new(
    parser =&gt; 'SQL::Translator::Parser::DBIx::Class',
    producer =&gt; 'SQL::Translator::Producer::YAML',
  )-&gt;translate(data =&gt; $schema);
</pre> <h3>add_fk_index</h3>
<p>Create an index for each foreign key. Enabled by default, as having indexed foreign key columns is normally the sensible thing to do.</p> <h3>sources</h3>
<dl> 
<dt>Arguments: \@class_names</dt> 

</dl>
<p>Limit the amount of parsed sources by supplying an explicit list of source names.</p> <h2>SEE ALSO</h2>
<p>SQL::Translator, DBIx::Class::Schema</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
