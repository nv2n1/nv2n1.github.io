---
title: "alter_schema(7)"
name: "alter_schema"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_schema/"
description: "alter_schema – change the definition of a schema"
---

<p>ALTER_SCHEMA – change the definition of a schema</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER SCHEMA name RENAME TO new_name
ALTER SCHEMA name OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER SCHEMA</b> changes the definition of a schema.</p>
<p>You must own the schema to use <b>ALTER SCHEMA</b>. To rename a schema you must also have the CREATE privilege for the database. To alter the owner, you must be able to SET ROLE to the new owning role, and that role must have the CREATE privilege for the database. (Note that superusers have all these privileges automatically.)</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of an existing schema.</p>
<p><i>new_name</i></p>
<p>The new name of the schema. The new name cannot begin with pg_, as such names are reserved for system schemas.</p>
<p><i>new_owner</i></p>
<p>The new owner of the schema.</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>ALTER SCHEMA</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE SCHEMA (<b><a href="/docs/linux/man/7-create_schema/">CREATE_SCHEMA</a></b>(7)), DROP SCHEMA (<b><a href="/docs/linux/man/7-drop_schema/">DROP_SCHEMA</a></b>(7))</p>
