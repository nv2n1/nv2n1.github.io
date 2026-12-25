---
title: "create_schema(7)"
name: "create_schema"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_schema/"
description: "create_schema – define a new schema"
---

<p>CREATE_SCHEMA – define a new schema</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE SCHEMA schema_name [ AUTHORIZATION role_specification ] [ schema_element [ ... ] ]
CREATE SCHEMA AUTHORIZATION role_specification [ schema_element [ ... ] ]
CREATE SCHEMA IF NOT EXISTS schema_name [ AUTHORIZATION role_specification ]
CREATE SCHEMA IF NOT EXISTS AUTHORIZATION role_specification
where role_specification can be:
    user_name
  | CURRENT_ROLE
  | CURRENT_USER
  | SESSION_USER</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE SCHEMA</b> enters a new schema into the current database. The schema name must be distinct from the name of any existing schema in the current database.</p>
<p>A schema is essentially a namespace: it contains named objects (tables, data types, functions, and operators) whose names can duplicate those of other objects existing in other schemas. Named objects are accessed either by “qualifying” their names with the schema name as a prefix, or by setting a search path that includes the desired schema(s). A CREATE command specifying an unqualified object name creates the object in the current schema (the one at the front of the search path, which can be determined with the function <b>current_schema</b>).</p>
<p>Optionally, <b>CREATE SCHEMA</b> can include subcommands to create objects within the new schema. The subcommands are treated essentially the same as separate commands issued after creating the schema, except that if the AUTHORIZATION clause is used, all the created objects will be owned by that user.</p> <h2>PARAMETERS</h2>
<p><i>schema_name</i></p>
<p>The name of a schema to be created. If this is omitted, the <i>user_name</i> is used as the schema name. The name cannot begin with pg_, as such names are reserved for system schemas.</p>
<p><i>user_name</i></p>
<p>The role name of the user who will own the new schema. If omitted, defaults to the user executing the command. To create a schema owned by another role, you must be able to SET ROLE to that role.</p>
<p><i>schema_element</i></p>
<p>An SQL statement defining an object to be created within the schema. Currently, only <b>CREATE TABLE</b>, <b>CREATE VIEW</b>, <b>CREATE INDEX</b>, <b>CREATE SEQUENCE</b>, <b>CREATE TRIGGER</b> and <b>GRANT</b> are accepted as clauses within <b>CREATE SCHEMA</b>. Other kinds of objects may be created in separate commands after the schema is created.</p>
<p>IF NOT EXISTS</p>
<p>Do nothing (except issuing a notice) if a schema with the same name already exists. <i>schema_element</i> subcommands cannot be included when this option is used.</p> <h2>NOTES</h2>
<p>To create a schema, the invoking user must have the CREATE privilege for the current database. (Of course, superusers bypass this check.)</p> <h2>EXAMPLES</h2>
<p>Create a schema:</p>
 <pre>CREATE SCHEMA myschema;</pre> <p>Create a schema for user joe; the schema will also be named joe:</p>
 <pre>CREATE SCHEMA AUTHORIZATION joe;</pre> <p>Create a schema named test that will be owned by user joe, unless there already is a schema named test. (It does not matter whether joe owns the pre-existing schema.)</p>
 <pre>CREATE SCHEMA IF NOT EXISTS test AUTHORIZATION joe;</pre> <p>Create a schema and create a table and view within it:</p>
 <pre>CREATE SCHEMA hollywood
    CREATE TABLE films (title text, release date, awards text[])
    CREATE VIEW winners AS
        SELECT title, release FROM films WHERE awards IS NOT NULL;</pre> <p>Notice that the individual subcommands do not end with semicolons.</p>
<p>The following is an equivalent way of accomplishing the same result:</p>
 <pre>CREATE SCHEMA hollywood;
CREATE TABLE hollywood.films (title text, release date, awards text[]);
CREATE VIEW hollywood.winners AS
    SELECT title, release FROM hollywood.films WHERE awards IS NOT NULL;</pre> <h2>COMPATIBILITY</h2>
<p>The SQL standard allows a DEFAULT CHARACTER SET clause in <b>CREATE SCHEMA</b>, as well as more subcommand types than are presently accepted by PostgreSQL.</p>
<p>The SQL standard specifies that the subcommands in <b>CREATE SCHEMA</b> can appear in any order. The present PostgreSQL implementation does not handle all cases of forward references in subcommands; it might sometimes be necessary to reorder the subcommands in order to avoid forward references.</p>
<p>According to the SQL standard, the owner of a schema always owns all objects within it. PostgreSQL allows schemas to contain objects owned by users other than the schema owner. This can happen only if the schema owner grants the CREATE privilege on their schema to someone else, or a superuser chooses to create objects in it.</p>
<p>The IF NOT EXISTS option is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>ALTER SCHEMA (<b><a href="/docs/linux/man/7-alter_schema/">ALTER_SCHEMA</a></b>(7)), DROP SCHEMA (<b><a href="/docs/linux/man/7-drop_schema/">DROP_SCHEMA</a></b>(7))</p>
