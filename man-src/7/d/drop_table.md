---
title: "drop_table(7)"
name: "drop_table"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_table/"
description: "drop_table – remove a table"
---

<p>DROP_TABLE – remove a table</p> <h2>SYNOPSIS</h2>
<pre><code>DROP TABLE [ IF EXISTS ] name [, ...] [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP TABLE</b> removes tables from the database. Only the table owner, the schema owner, and superuser can drop a table. To empty a table of rows without destroying the table, use <b>DELETE</b> or <b>TRUNCATE</b>.</p>
<p><b>DROP TABLE</b> always removes any indexes, rules, triggers, and constraints that exist for the target table. However, to drop a table that is referenced by a view or a foreign-key constraint of another table, CASCADE must be specified. (CASCADE will remove a dependent view entirely, but in the foreign-key case it will only remove the foreign-key constraint, not the other table entirely.)</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the table does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of the table to drop.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the table (such as views), and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the table if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>To destroy two tables, films and distributors:</p>
 <pre>DROP TABLE films, distributors;</pre> <h2>COMPATIBILITY</h2>
<p>This command conforms to the SQL standard, except that the standard only allows one table to be dropped per command, and apart from the IF EXISTS option, which is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>ALTER TABLE (<b><a href="/docs/linux/man/7-alter_table/">ALTER_TABLE</a></b>(7)), CREATE TABLE (<b><a href="/docs/linux/man/7-create_table/">CREATE_TABLE</a></b>(7))</p>
