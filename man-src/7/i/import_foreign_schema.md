---
title: "IMPORT_FOREIGN_SCHEMA(7)"
name: "import_foreign_schema"
section: "7"
letter: "i"
url: "/docs/linux/man/7-import_foreign_schema/"
description: "IMPORT_FOREIGN_SCHEMA – import table definitions from a foreign server"
---

<p>IMPORT_FOREIGN_SCHEMA – import table definitions from a foreign server</p> <h2>SYNOPSIS</h2>
<pre><code>IMPORT FOREIGN SCHEMA remote_schema
    [ { LIMIT TO | EXCEPT } ( table_name [, ...] ) ]
    FROM SERVER server_name
    INTO local_schema
    [ OPTIONS ( option 'value' [, ... ] ) ]</code></pre><h2>DESCRIPTION</h2>
<p><b>IMPORT FOREIGN SCHEMA</b> creates foreign tables that represent tables existing on a foreign server. The new foreign tables will be owned by the user issuing the command and are created with the correct column definitions and options to match the remote tables.</p>
<p>By default, all tables and views existing in a particular schema on the foreign server are imported. Optionally, the list of tables can be limited to a specified subset, or specific tables can be excluded. The new foreign tables are all created in the target schema, which must already exist.</p>
<p>To use <b>IMPORT FOREIGN SCHEMA</b>, the user must have USAGE privilege on the foreign server, as well as CREATE privilege on the target schema.</p> <h2>PARAMETERS</h2>
<p><i>remote_schema</i></p>
<p>The remote schema to import from. The specific meaning of a remote schema depends on the foreign data wrapper in use.</p>
<p>LIMIT TO ( <i>table_name</i> [, ...] )</p>
<p>Import only foreign tables matching one of the given table names. Other tables existing in the foreign schema will be ignored.</p>
<p>EXCEPT ( <i>table_name</i> [, ...] )</p>
<p>Exclude specified foreign tables from the import. All tables existing in the foreign schema will be imported except the ones listed here.</p>
<p><i>server_name</i></p>
<p>The foreign server to import from.</p>
<p><i>local_schema</i></p>
<p>The schema in which the imported foreign tables will be created.</p>
<p>OPTIONS ( <i>option</i> '<i>value</i>' [, ...] )</p>
<p>Options to be used during the import. The allowed option names and values are specific to each foreign data wrapper.</p> <h2>EXAMPLES</h2>
<p>Import table definitions from a remote schema foreign_films on server film_server, creating the foreign tables in local schema films:</p>
 <pre>IMPORT FOREIGN SCHEMA foreign_films
    FROM SERVER film_server INTO films;</pre> <p>As above, but import only the two tables actors and directors (if they exist):</p>
 <pre>IMPORT FOREIGN SCHEMA foreign_films LIMIT TO (actors, directors)
    FROM SERVER film_server INTO films;</pre> <h2>COMPATIBILITY</h2>
<p>The <b>IMPORT FOREIGN SCHEMA</b> command conforms to the SQL standard, except that the OPTIONS clause is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE FOREIGN TABLE (<b><a href="/docs/linux/man/7-create_foreign_table/">CREATE_FOREIGN_TABLE</a></b>(7)), CREATE SERVER (<b><a href="/docs/linux/man/7-create_server/">CREATE_SERVER</a></b>(7))</p>
