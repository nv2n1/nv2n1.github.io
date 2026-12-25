---
title: "select_into(7)"
name: "select_into"
section: "7"
letter: "s"
url: "/docs/linux/man/7-select_into/"
description: "select_into – define a new table from the results of a query"
---

<p>SELECT_INTO – define a new table from the results of a query</p> <h2>SYNOPSIS</h2>
<pre><code>[ WITH [ RECURSIVE ] with_query [, ...] ]
SELECT [ ALL | DISTINCT [ ON ( expression [, ...] ) ] ]
    [ { * | expression [ [ AS ] output_name ] } [, ...] ]
    INTO [ TEMPORARY | TEMP | UNLOGGED ] [ TABLE ] new_table
    [ FROM from_item [, ...] ]
    [ WHERE condition ]
    [ GROUP BY expression [, ...] ]
    [ HAVING condition ]
    [ WINDOW window_name AS ( window_definition ) [, ...] ]
    [ { UNION | INTERSECT | EXCEPT } [ ALL | DISTINCT ] select ]
    [ ORDER BY expression [ ASC | DESC | USING operator ] [ NULLS { FIRST | LAST } ] [, ...] ]
    [ LIMIT { count | ALL } ]
    [ OFFSET start [ ROW | ROWS ] ]
    [ FETCH { FIRST | NEXT } [ count ] { ROW | ROWS } ONLY ]
    [ FOR { UPDATE | SHARE } [ OF table_name [, ...] ] [ NOWAIT ] [...] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>SELECT INTO</b> creates a new table and fills it with data computed by a query. The data is not returned to the client, as it is with a normal <b>SELECT</b>. The new table's columns have the names and data types associated with the output columns of the <b>SELECT</b>.</p> <h2>PARAMETERS</h2>
<p>TEMPORARY or TEMP</p>
<p>If specified, the table is created as a temporary table. Refer to CREATE TABLE (<b><a href="/docs/linux/man/7-create_table/">CREATE_TABLE</a></b>(7)) for details.</p>
<p>UNLOGGED</p>
<p>If specified, the table is created as an unlogged table. Refer to CREATE TABLE (<b><a href="/docs/linux/man/7-create_table/">CREATE_TABLE</a></b>(7)) for details.</p>
<p><i>new_table</i></p>
<p>The name (optionally schema-qualified) of the table to be created.</p>
<p>All other parameters are described in detail under <b><a href="/docs/linux/man/7-select/">SELECT</a></b>(7).</p> <h2>NOTES</h2>
<p><b>CREATE TABLE AS</b> is functionally similar to <b>SELECT INTO</b>. <b>CREATE TABLE AS</b> is the recommended syntax, since this form of <b>SELECT INTO</b> is not available in ECPG or PL/pgSQL, because they interpret the INTO clause differently. Furthermore, <b>CREATE TABLE AS</b> offers a superset of the functionality provided by <b>SELECT INTO</b>.</p>
<p>In contrast to <b>CREATE TABLE AS</b>, <b>SELECT INTO</b> does not allow specifying properties like a table's access method with USING <i>method</i> or the table's tablespace with TABLESPACE <i>tablespace_name</i>. Use <b>CREATE TABLE AS</b> if necessary. Therefore, the default table access method is chosen for the new table. See default_table_access_method for more information.</p> <h2>EXAMPLES</h2>
<p>Create a new table films_recent consisting of only recent entries from the table films:</p>
 <pre>SELECT * INTO films_recent FROM films WHERE date_prod &gt;= '2002-01-01';</pre> <h2>COMPATIBILITY</h2>
<p>The SQL standard uses <b>SELECT INTO</b> to represent selecting values into scalar variables of a host program, rather than creating a new table. This indeed is the usage found in ECPG (see Chapter 34) and PL/pgSQL (see Chapter 41). The PostgreSQL usage of <b>SELECT INTO</b> to represent table creation is historical. Some other SQL implementations also use <b>SELECT INTO</b> in this way (but most SQL implementations support <b>CREATE TABLE AS</b> instead). Apart from such compatibility considerations, it is best to use <b>CREATE TABLE AS</b> for this purpose in new code.</p> <h2>SEE ALSO</h2>
<p>CREATE TABLE AS (<b><a href="/docs/linux/man/7-create_table_as/">CREATE_TABLE_AS</a></b>(7))</p>
