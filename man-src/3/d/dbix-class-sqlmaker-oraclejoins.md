---
title: "DBIx::Class::SQLMaker::OracleJoins(3)"
name: "dbix-class-sqlmaker-oraclejoins"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-sqlmaker-oraclejoins/"
description: "DBIx::Class::SQLMaker::OracleJoins – Pre-ANSI Joins-via-Where-Clause Syntax"
---

<p>DBIx::Class::SQLMaker::OracleJoins – Pre-ANSI Joins-via-Where-Clause Syntax</p> <h2>PURPOSE</h2>
<p>This module is used with Oracle &lt; 9.0 due to lack of support for standard ANSI join syntax.</p> <h2>SYNOPSIS</h2>
<pre><code>Not intended for use directly; used as the sql_maker_class for schemas and components.</code></pre><h2>DESCRIPTION</h2>
<p>Implements pre-ANSI joins specified in the where clause. Instead of:</p>

<pre>    SELECT x FROM y JOIN z ON y.id = z.id
</pre>
<p>It will write:</p>

<pre>    SELECT x FROM y, z WHERE y.id = z.id
</pre>
<p>It should properly support left joins, and right joins. Full outer joins are not possible due to the fact that Oracle requires the entire query be written to union the results of a left and right join, and by the time this module is called to create the where query and table definition part of the sql query, it's already too late.</p> <h2>METHODS</h2>
<dl> 
<dt>select</dt> 
<dd>Overrides DBIx::Class::SQLMaker's <b>select()</b> method, which calls <b>_oracle_joins()</b> to modify the column and table list before calling <b>next::method()</b>.</dd>
</dl> <h2>BUGS</h2>
<p>Does not support full outer joins (however neither really does DBIC itself)</p> <h2>SEE ALSO</h2>
<dl> 
<dt>DBIx::Class::Storage::DBI::Oracle::WhereJoins - Storage class using this</dt> 
 
<dt>DBIx::Class::SQLMaker - Parent module</dt> 
 
<dt>DBIx::Class - Duh</dt> 

</dl> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
