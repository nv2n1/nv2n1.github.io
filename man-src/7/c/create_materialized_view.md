---
title: "CREATE_MATERIALIZED_VIEW(7)"
name: "create_materialized_view"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_materialized_view/"
description: "create_materialized_view – define a new materialized view"
---

<p>CREATE_MATERIALIZED_VIEW – define a new materialized view</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE MATERIALIZED VIEW [ IF NOT EXISTS ] table_name
    [ (column_name [, ...] ) ]
    [ USING method ]
    [ WITH ( storage_parameter [= value] [, ... ] ) ]
    [ TABLESPACE tablespace_name ]
    AS query
    [ WITH [ NO ] DATA ]</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE MATERIALIZED VIEW</b> defines a materialized view of a query. The query is executed and used to populate the view at the time the command is issued (unless <b>WITH NO DATA</b> is used) and may be refreshed later using <b>REFRESH MATERIALIZED VIEW</b>.</p>
<p><b>CREATE MATERIALIZED VIEW</b> is similar to <b>CREATE TABLE AS</b>, except that it also remembers the query used to initialize the view, so that it can be refreshed later upon demand. A materialized view has many of the same properties as a table, but there is no support for temporary materialized views.</p>
<p><b>CREATE MATERIALIZED VIEW</b> requires CREATE privilege on the schema used for the materialized view.</p> <h2>PARAMETERS</h2>
<p>IF NOT EXISTS</p>
<p>Do not throw an error if a materialized view with the same name already exists. A notice is issued in this case. Note that there is no guarantee that the existing materialized view is anything like the one that would have been created.</p>
<p><i>table_name</i></p>
<p>The name (optionally schema-qualified) of the materialized view to be created. The name must be distinct from the name of any other relation (table, sequence, index, view, materialized view, or foreign table) in the same schema.</p>
<p><i>column_name</i></p>
<p>The name of a column in the new materialized view. If column names are not provided, they are taken from the output column names of the query.</p>
<p>USING <i>method</i></p>
<p>This optional clause specifies the table access method to use to store the contents for the new materialized view; the method needs be an access method of type TABLE. See Chapter 62 for more information. If this option is not specified, the default table access method is chosen for the new materialized view. See default_table_access_method for more information.</p>
<p>WITH ( <i>storage_parameter</i> [= <i>value</i>] [, ... ] )</p>
<p>This clause specifies optional storage parameters for the new materialized view; see Storage Parameters in the CREATE TABLE (<b><a href="/docs/linux/man/7-create_table/">CREATE_TABLE</a></b>(7)) documentation for more information. All parameters supported for CREATE TABLE are also supported for CREATE MATERIALIZED VIEW. See CREATE TABLE (<b><a href="/docs/linux/man/7-create_table/">CREATE_TABLE</a></b>(7)) for more information.</p>
<p>TABLESPACE <i>tablespace_name</i></p>
<p>The <i>tablespace_name</i> is the name of the tablespace in which the new materialized view is to be created. If not specified, default_tablespace is consulted.</p>
<p><i>query</i></p>
<p>A <b>SELECT</b>, <b>TABLE</b>, or <b>VALUES</b> command. This query will run within a security-restricted operation; in particular, calls to functions that themselves create temporary tables will fail. Also, while the query is running, the search_path is temporarily changed to pg_catalog, pg_temp.</p>
<p>WITH [ NO ] DATA</p>
<p>This clause specifies whether or not the materialized view should be populated at creation time. If not, the materialized view will be flagged as unscannable and cannot be queried until <b>REFRESH MATERIALIZED VIEW</b> is used.</p> <h2>COMPATIBILITY</h2>
<p><b>CREATE MATERIALIZED VIEW</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>ALTER MATERIALIZED VIEW (<b><a href="/docs/linux/man/7-alter_materialized_view/">ALTER_MATERIALIZED_VIEW</a></b>(7)), CREATE TABLE AS (<b><a href="/docs/linux/man/7-create_table_as/">CREATE_TABLE_AS</a></b>(7)), CREATE VIEW (<b><a href="/docs/linux/man/7-create_view/">CREATE_VIEW</a></b>(7)), DROP MATERIALIZED VIEW (<b><a href="/docs/linux/man/7-drop_materialized_view/">DROP_MATERIALIZED_VIEW</a></b>(7)), REFRESH MATERIALIZED VIEW (<b><a href="/docs/linux/man/7-refresh_materialized_view/">REFRESH_MATERIALIZED_VIEW</a></b>(7))</p>
