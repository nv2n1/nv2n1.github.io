---
title: "drop_schema(7)"
name: "drop_schema"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_schema/"
description: "drop_schema – remove a schema"
---

<p>DROP_SCHEMA – remove a schema</p> <h2>SYNOPSIS</h2>
<pre><code>DROP SCHEMA [ IF EXISTS ] name [, ...] [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP SCHEMA</b> removes schemas from the database.</p>
<p>A schema can only be dropped by its owner or a superuser. Note that the owner can drop the schema (and thereby all contained objects) even if they do not own some of the objects within the schema.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the schema does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name of a schema.</p>
<p>CASCADE</p>
<p>Automatically drop objects (tables, functions, etc.) that are contained in the schema, and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the schema if it contains any objects. This is the default.</p> <h2>NOTES</h2>
<p>Using the CASCADE option might make the command remove objects in other schemas besides the one(s) named.</p> <h2>EXAMPLES</h2>
<p>To remove schema mystuff from the database, along with everything it contains:</p>
 <pre>DROP SCHEMA mystuff CASCADE;</pre> <h2>COMPATIBILITY</h2>
<p><b>DROP SCHEMA</b> is fully conforming with the SQL standard, except that the standard only allows one schema to be dropped per command, and apart from the IF EXISTS option, which is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>ALTER SCHEMA (<b><a href="/docs/linux/man/7-alter_schema/">ALTER_SCHEMA</a></b>(7)), CREATE SCHEMA (<b><a href="/docs/linux/man/7-create_schema/">CREATE_SCHEMA</a></b>(7))</p>
