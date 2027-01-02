---
title: "Parse::Dia::SQL::Output(3)"
name: "parse-dia-sql-output"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-dia-sql-output/"
description: "Parse::Dia::SQL::Output – Create SQL base class."
---

<p>Parse::Dia::SQL::Output – Create SQL base class.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Parse::Dia::SQL;
    my $dia = Parse::Dia::SQL-&gt;new(...);
    my $output = $dia-&gt;get_output_instance();
    print $output-&gt;get_sql();</code></pre><h2>DESCRIPTION</h2>
<p>This is the base sql formatter class for creating sql. It contains basic functionality, which can be overridden in subclasses, one for each RDBMS.</p> <h2>SEE ALSO</h2>
<pre>  Parse::Dia::SQL::Output::DB2
  Parse::Dia::SQL::Output::Oracle
</pre> <h2>METHODS</h2>
<dl> 
<dt><b>new()</b></dt> 
<dd>The constructor. Arguments:  <pre>  db    - the target database type
    </pre> </dd> 
<dt><b>get_sql()</b></dt> 
<dd>Return all sql. The sequence of statements is as follows:  <pre>  constraints drop
  permissions drop
  view drop
  schema drop
  smallpackage pre sql
  schema create
  view create
  permissions create
  inserts
  smallpackage post sql
  associations create  (indices first, then foreign keys)
    </pre> </dd>
</dl>
