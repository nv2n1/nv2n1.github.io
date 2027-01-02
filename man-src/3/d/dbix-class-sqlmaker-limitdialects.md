---
title: "DBIx::Class::SQLMaker::LimitDialects(3)"
name: "dbix-class-sqlmaker-limitdialects"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-sqlmaker-limitdialects/"
description: "DBIx::Class::SQLMaker::LimitDialects – SQL::Abstract::Limit-like functionality in DBIx::Class::SQLMaker"
---

<p>DBIx::Class::SQLMaker::LimitDialects – SQL::Abstract::Limit-like functionality in DBIx::Class::SQLMaker</p> <h2>DESCRIPTION</h2>
<p>DBIC's SQLMaker stack replicates and surpasses all of the functionality originally found in SQL::Abstract::Limit. While simple limits would work as-is, the more complex dialects that require e.g. subqueries could not be reliably implemented without taking full advantage of the metadata locked within DBIx::Class::ResultSource classes. After reimplementation of close to 80% of the SQL::Abstract::Limit functionality it was deemed more practical to simply make an independent DBIx::Class-specific limit-dialect provider.</p> <h2>SQL LIMIT DIALECTS</h2>
<p>Note that the actual implementations listed below never use &quot;*&quot; literally. Instead proper re-aliasing of selectors and order criteria is done, so that the limit dialect are safe to use on joined resultsets with clashing column names.</p>
<p>Currently the provided dialects are:</p> <h3>LimitOffset</h3>
<pre> SELECT ... LIMIT $limit OFFSET $offset
</pre>
<p>Supported by <b>PostgreSQL</b> and <b>SQLite</b></p> <h3>LimitXY</h3>
<pre> SELECT ... LIMIT $offset, $limit
</pre>
<p>Supported by <b>MySQL</b> and any SQL::Statement based DBD</p> <h3>RowNumberOver</h3>
<pre> SELECT * FROM (
  SELECT *, ROW_NUMBER() OVER( ORDER BY ... ) AS RNO__ROW__INDEX FROM (
   SELECT ...
  )
 ) WHERE RNO__ROW__INDEX BETWEEN ($offset+1) AND ($limit+$offset)
</pre>
<p>ANSI standard Limit/Offset implementation. Supported by <b>DB2</b> and <b>MSSQL &gt;= 2005</b>.</p> <h3>SkipFirst</h3>
<pre> SELECT SKIP $offset FIRST $limit * FROM ...
</pre>
<p>Supported by <b>Informix</b>, almost like LimitOffset. According to SQL::Abstract::Limit &quot;... SKIP $offset LIMIT $limit ...&quot; is also supported.</p> <h3>FirstSkip</h3>
<pre> SELECT FIRST $limit SKIP $offset * FROM ...
</pre>
<p>Supported by <b>Firebird/Interbase</b>, reverse of SkipFirst. According to SQL::Abstract::Limit &quot;... ROWS $limit TO $offset ...&quot; is also supported.</p> <h3>RowNum</h3>
<p>Depending on the resultset attributes one of:</p>

<pre> SELECT * FROM (
  SELECT *, ROWNUM AS rownum__index FROM (
   SELECT ...
  ) WHERE ROWNUM &lt;= ($limit+$offset)
 ) WHERE rownum__index &gt;= ($offset+1)
</pre>
<p>or</p>

<pre> SELECT * FROM (
  SELECT *, ROWNUM AS rownum__index FROM (
    SELECT ...
  )
 ) WHERE rownum__index BETWEEN ($offset+1) AND ($limit+$offset)
</pre>
<p>or</p>

<pre> SELECT * FROM (
    SELECT ...
  ) WHERE ROWNUM &lt;= ($limit+1)
</pre>
<p>Supported by <b>Oracle</b>.</p> <h3>Top</h3>
<pre> SELECT * FROM
 SELECT TOP $limit FROM (
  SELECT TOP $limit FROM (
   SELECT TOP ($limit+$offset) ...
  ) ORDER BY $reversed_original_order
 ) ORDER BY $original_order
</pre>
<p>Unreliable Top-based implementation, supported by <b>MSSQL &lt; 2005</b>.</p>
<p><i>CAVEAT</i></p>
<p>Due to its implementation, this limit dialect returns <b>incorrect results</b> when $limit+$offset &gt; total amount of rows in the resultset.</p> <h3>FetchFirst</h3>
<pre> SELECT * FROM
 (
 SELECT * FROM (
  SELECT * FROM (
   SELECT * FROM ...
  ) ORDER BY $reversed_original_order
    FETCH FIRST $limit ROWS ONLY
 ) ORDER BY $original_order
   FETCH FIRST $limit ROWS ONLY
 )
</pre>
<p>Unreliable FetchFirst-based implementation, supported by <b>IBM DB2 &lt;= V5R3</b>.</p>
<p><i>CAVEAT</i></p>
<p>Due to its implementation, this limit dialect returns <b>incorrect results</b> when $limit+$offset &gt; total amount of rows in the resultset.</p> <h3>GenericSubQ</h3>
<pre> SELECT * FROM (
  SELECT ...
 )
 WHERE (
  SELECT COUNT(*) FROM $original_table cnt WHERE cnt.id &lt; $original_table.id
 ) BETWEEN $offset AND ($offset+$rows-1)
</pre>
<p>This is the most evil limit &quot;dialect&quot; (more of a hack) for <i>really</i> stupid databases. It works by ordering the set by some unique column, and calculating the amount of rows that have a less-er value (thus emulating a &quot;RowNum&quot;-like index). Of course this implies the set can only be ordered by a single unique column.</p>
<p>Also note that this technique can be and often is <b>excruciatingly slow</b>. You may have much better luck using &quot;software_limit&quot; in DBIx::Class::ResultSet instead.</p>
<p>Currently used by <b>Sybase ASE</b>, due to lack of any other option.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
