---
title: "create_table_as(7)"
name: "create_table_as"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_table_as/"
description: "create_table_as – define a new table from the results of a query"
---

<p>CREATE_TABLE_AS – define a new table from the results of a query</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE [ [ GLOBAL | LOCAL ] { TEMPORARY | TEMP } | UNLOGGED ] TABLE [ IF NOT EXISTS ] table_name
    [ (column_name [, ...] ) ]
    [ USING method ]
    [ WITH ( storage_parameter [= value] [, ... ] ) | WITHOUT OIDS ]
    [ ON COMMIT { PRESERVE ROWS | DELETE ROWS | DROP } ]
    [ TABLESPACE tablespace_name ]
    AS query
    [ WITH [ NO ] DATA ]</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE TABLE AS</b> creates a table and fills it with data computed by a <b>SELECT</b> command. The table columns have the names and data types associated with the output columns of the <b>SELECT</b> (except that you can override the column names by giving an explicit list of new column names).</p>
<p><b>CREATE TABLE AS</b> bears some resemblance to creating a view, but it is really quite different: it creates a new table and evaluates the query just once to fill the new table initially. The new table will not track subsequent changes to the source tables of the query. In contrast, a view re-evaluates its defining <b>SELECT</b> statement whenever it is queried.</p>
<p><b>CREATE TABLE AS</b> requires CREATE privilege on the schema used for the table.</p> <h2>PARAMETERS</h2>
<p>GLOBAL or LOCAL</p>
<p>Ignored for compatibility. Use of these keywords is deprecated; refer to CREATE TABLE (<b><a href="/docs/linux/man/7-create_table/">CREATE_TABLE</a></b>(7)) for details.</p>
<p>TEMPORARY or TEMP</p>
<p>If specified, the table is created as a temporary table. Refer to CREATE TABLE (<b><a href="/docs/linux/man/7-create_table/">CREATE_TABLE</a></b>(7)) for details.</p>
<p>UNLOGGED</p>
<p>If specified, the table is created as an unlogged table. Refer to CREATE TABLE (<b><a href="/docs/linux/man/7-create_table/">CREATE_TABLE</a></b>(7)) for details.</p>
<p>IF NOT EXISTS</p>
<p>Do not throw an error if a relation with the same name already exists; simply issue a notice and leave the table unmodified.</p>
<p><i>table_name</i></p>
<p>The name (optionally schema-qualified) of the table to be created.</p>
<p><i>column_name</i></p>
<p>The name of a column in the new table. If column names are not provided, they are taken from the output column names of the query.</p>
<p>USING <i>method</i></p>
<p>This optional clause specifies the table access method to use to store the contents for the new table; the method needs be an access method of type TABLE. See Chapter 62 for more information. If this option is not specified, the default table access method is chosen for the new table. See default_table_access_method for more information.</p>
<p>WITH ( <i>storage_parameter</i> [= <i>value</i>] [, ... ] )</p>
<p>This clause specifies optional storage parameters for the new table; see Storage Parameters in the CREATE TABLE (<b><a href="/docs/linux/man/7-create_table/">CREATE_TABLE</a></b>(7)) documentation for more information. For backward-compatibility the WITH clause for a table can also include OIDS=FALSE to specify that rows of the new table should contain no OIDs (object identifiers), OIDS=TRUE is not supported anymore.</p>
<p>WITHOUT OIDS</p>
<p>This is backward-compatible syntax for declaring a table WITHOUT OIDS, creating a table WITH OIDS is not supported anymore.</p>
<p>ON COMMIT</p>
<p>The behavior of temporary tables at the end of a transaction block can be controlled using ON COMMIT. The three options are:</p><p>PRESERVE ROWS</p>
<p>No special action is taken at the ends of transactions. This is the default behavior.</p>
<p>DELETE ROWS</p>
<p>All rows in the temporary table will be deleted at the end of each transaction block. Essentially, an automatic <b>TRUNCATE</b> is done at each commit.</p>
<p>DROP</p>
<p>The temporary table will be dropped at the end of the current transaction block.</p> <p>TABLESPACE <i>tablespace_name</i></p>
<p>The <i>tablespace_name</i> is the name of the tablespace in which the new table is to be created. If not specified, default_tablespace is consulted, or temp_tablespaces if the table is temporary.</p>
<p><i>query</i></p>
<p>A <b>SELECT</b>, <b>TABLE</b>, or <b>VALUES</b> command, or an <b>EXECUTE</b> command that runs a prepared <b>SELECT</b>, <b>TABLE</b>, or <b>VALUES</b> query.</p>
<p>WITH [ NO ] DATA</p>
<p>This clause specifies whether or not the data produced by the query should be copied into the new table. If not, only the table structure is copied. The default is to copy the data.</p> <h2>NOTES</h2>
<p>This command is functionally similar to SELECT INTO (<b><a href="/docs/linux/man/7-select_into/">SELECT_INTO</a></b>(7)), but it is preferred since it is less likely to be confused with other uses of the <b>SELECT INTO</b> syntax. Furthermore, <b>CREATE TABLE AS</b> offers a superset of the functionality offered by <b>SELECT INTO</b>.</p> <h2>EXAMPLES</h2>
<p>Create a new table films_recent consisting of only recent entries from the table films:</p>
 <pre>CREATE TABLE films_recent AS
  SELECT * FROM films WHERE date_prod &gt;= '2002-01-01';</pre> <p>To copy a table completely, the short form using the TABLE command can also be used:</p>
 <pre>CREATE TABLE films2 AS
  TABLE films;</pre> <p>Create a new temporary table films_recent, consisting of only recent entries from the table films, using a prepared statement. The new table will be dropped at commit:</p>
 <pre>PREPARE recentfilms(date) AS
  SELECT * FROM films WHERE date_prod &gt; $1;
CREATE TEMP TABLE films_recent ON COMMIT DROP AS
  EXECUTE recentfilms('2002-01-01');</pre> <h2>COMPATIBILITY</h2>
<p><b>CREATE TABLE AS</b> conforms to the SQL standard. The following are nonstandard extensions:</p>

<p>•The standard requires parentheses around the subquery clause; in PostgreSQL, these parentheses are optional.</p>

<p>•In the standard, the WITH [ NO ] DATA clause is required; in PostgreSQL it is optional.</p>

<p>•PostgreSQL handles temporary tables in a way rather different from the standard; see CREATE TABLE (<b><a href="/docs/linux/man/7-create_table/">CREATE_TABLE</a></b>(7)) for details.</p>

<p>•The WITH clause is a PostgreSQL extension; storage parameters are not in the standard.</p>

<p>•The PostgreSQL concept of tablespaces is not part of the standard. Hence, the clause TABLESPACE is an extension.</p> <h2>SEE ALSO</h2>
<p>CREATE MATERIALIZED VIEW (<b>CREATE_MATERIALIZED_VIEW</b>(7)), CREATE TABLE (<b><a href="/docs/linux/man/7-create_table/">CREATE_TABLE</a></b>(7)), <b><a href="/docs/linux/man/7-execute/">EXECUTE</a></b>(7), <b><a href="/docs/linux/man/7-select/">SELECT</a></b>(7), SELECT INTO (<b><a href="/docs/linux/man/7-select_into/">SELECT_INTO</a></b>(7)), <b><a href="/docs/linux/man/7-values/">VALUES</a></b>(7)</p>
