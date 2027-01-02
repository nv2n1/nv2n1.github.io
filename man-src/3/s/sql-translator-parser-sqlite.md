---
title: "SQL::Translator::Parser::SQLite(3)"
name: "sql-translator-parser-sqlite"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sql-translator-parser-sqlite/"
description: "SQL::Translator::Parser::SQLite – parser for SQLite"
---

<p>SQL::Translator::Parser::SQLite – parser for SQLite</p> <h2>SYNOPSIS</h2>
<pre><code>  use SQL::Translator;
  use SQL::Translator::Parser::SQLite;
  my $translator = SQL::Translator-&gt;new;
  $translator-&gt;parser("SQL::Translator::Parser::SQLite");</code></pre><h2>DESCRIPTION</h2>
<p>This is a grammar for parsing CREATE statements for SQLite as described here:</p>

<pre>    http://www.sqlite.org/lang.html
</pre>
<p>CREATE INDEX</p>
<p>sql-statement ::= <br/> CREATE [TEMP | TEMPORARY] [UNIQUE] INDEX index-name <br/> ON [database-name .] table-name ( column-name [, column-name]* ) <br/> [ ON CONFLICT conflict-algorithm ]</p>
<p>column-name ::= <br/> name [ ASC | DESC ]</p>
<p>CREATE TABLE</p>
<p>sql-command ::= <br/> CREATE [TEMP | TEMPORARY] TABLE table-name ( <br/> column-def [, column-def]* <br/> [, constraint]* <br/> )</p>
<p>sql-command ::= <br/> CREATE [TEMP | TEMPORARY] TABLE table-name AS select-statement</p>
<p>column-def ::= <br/> name [type] [[CONSTRAINT name] column-constraint]*</p>
<p>type ::= <br/> typename | <br/> typename ( number ) | <br/> typename ( number , number )</p>
<p>column-constraint ::= <br/> NOT NULL [ conflict-clause ] | <br/> PRIMARY KEY [sort-order] [ conflict-clause ] | <br/> UNIQUE [ conflict-clause ] | <br/> CHECK ( expr ) [ conflict-clause ] | <br/> DEFAULT value</p>
<p>constraint ::= <br/> PRIMARY KEY ( name [, name]* ) [ conflict-clause ]| <br/> UNIQUE ( name [, name]* ) [ conflict-clause ] | <br/> CHECK ( expr ) [ conflict-clause ]</p>
<p>conflict-clause ::= <br/> ON CONFLICT conflict-algorithm</p>
<p>CREATE TRIGGER</p>
<p>sql-statement ::= <br/> CREATE [TEMP | TEMPORARY] TRIGGER trigger-name [ BEFORE | AFTER ] <br/> database-event ON [database-name .] table-name <br/> trigger-action</p>
<p>sql-statement ::= <br/> CREATE [TEMP | TEMPORARY] TRIGGER trigger-name INSTEAD OF <br/> database-event ON [database-name .] view-name <br/> trigger-action</p>
<p>database-event ::= <br/> DELETE | <br/> INSERT | <br/> UPDATE | <br/> UPDATE OF column-list</p>
<p>trigger-action ::= <br/> [ FOR EACH ROW | FOR EACH STATEMENT ] [ WHEN expression ] <br/> BEGIN <br/> trigger-step ; [ trigger-step ; ]* <br/> END</p>
<p>trigger-step ::= <br/> update-statement | insert-statement | <br/> delete-statement | select-statement</p>
<p>CREATE VIEW</p>
<p>sql-command ::= <br/> CREATE [TEMP | TEMPORARY] VIEW view-name AS select-statement</p>
<p>ON CONFLICT clause</p>

<pre>    conflict-clause ::=
    ON CONFLICT conflict-algorithm
    conflict-algorithm ::=
    ROLLBACK | ABORT | FAIL | IGNORE | REPLACE
</pre>
<p>expression</p>
<p>expr ::= <br/> expr binary-op expr | <br/> expr like-op expr | <br/> unary-op expr | <br/> ( expr ) | <br/> column-name | <br/> table-name . column-name | <br/> database-name . table-name . column-name | <br/> literal-value | <br/> function-name ( expr-list | * ) | <br/> expr (+) | <br/> expr ISNULL | <br/> expr NOTNULL | <br/> expr [NOT] BETWEEN expr AND expr | <br/> expr [NOT] IN ( value-list ) | <br/> expr [NOT] IN ( select-statement ) | <br/> ( select-statement ) | <br/> CASE [expr] ( WHEN expr THEN expr )+ [ELSE expr] END</p>
<p>like-op::= <br/> LIKE | GLOB | NOT LIKE | NOT GLOB</p> <h2>AUTHOR</h2>
<p>Ken Youens-Clark &lt;kclark@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), Parse::RecDescent, SQL::Translator::Schema.</p>
