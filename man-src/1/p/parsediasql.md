---
title: "parsediasql(1)"
name: "parsediasql"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parsediasql/"
description: "parsediasql – Dia is a diagram creation program for Linux, Unix and Windows released under the GPL license."
---

<pre>  parsediasql - Command-line interface to Parse::Dia::SQL
</pre> <h2>SYNOPSIS</h2>
<pre><code>  parsediasql [OPTIONS] --file FILE --db DB</code></pre><h2>OPTIONS</h2>
<pre>  file                   - Filename of Dia file
  db                     - Database type (e.g. 'db2')
  ignore_type_mismatch   - Allows foreign keys to have a different
                           type than the primary key it references, 
                           if true. Default false.
  uml                    - Use UML interpretation of the diagram, 
                           default is ERD interpretation.
  loglevel               - Log verbosity, valid values are
                           DEBUG|INFO|WARN|ERROR|FATAL|TRACE|ALL|OFF.
  backticks              - Use `backtick` notation (mysql-innodb only).
  htmlformat             - Optional custom format file (html only).
</pre> <h2>DESCRIPTION</h2>
<p>Dia is a diagram creation program for Linux, Unix and Windows released under the GPL license.</p>
<p>parsediasql is a Command-line interface to Parse::Dia::SQL</p>
<p>Parse::Dia::SQL converts Dia class diagrams into SQL.</p> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>Add options that correspond to %param in Parse::Dia::SQL::new</dd>
</dl> <h2>SEE ALSO</h2>
<pre>  Parse::Dia::SQL
</pre> <h2>AUTHOR</h2>
<p>Parse::Dia::SQL is based on <i>tedia2sql</i> by Tim Ellis and others. See the <i>AUTHORS</i> file for details.</p>
<p>Modified by Andreas Faafeng, &quot;&lt;aff at cpan.org&gt;&quot; for release on CPAN.</p>
