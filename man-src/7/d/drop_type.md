---
title: "drop_type(7)"
name: "drop_type"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_type/"
description: "drop_type – remove a data type"
---

<p>DROP_TYPE – remove a data type</p> <h2>SYNOPSIS</h2>
<pre><code>DROP TYPE [ IF EXISTS ] name [, ...] [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP TYPE</b> removes a user-defined data type. Only the owner of a type can remove it.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the type does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of the data type to remove.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the type (such as table columns, functions, and operators), and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the type if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>To remove the data type box:</p>
 <pre>DROP TYPE box;</pre> <h2>COMPATIBILITY</h2>
<p>This command is similar to the corresponding command in the SQL standard, apart from the IF EXISTS option, which is a PostgreSQL extension. But note that much of the <b>CREATE TYPE</b> command and the data type extension mechanisms in PostgreSQL differ from the SQL standard.</p> <h2>SEE ALSO</h2>
<p>ALTER TYPE (<b><a href="/docs/linux/man/7-alter_type/">ALTER_TYPE</a></b>(7)), CREATE TYPE (<b><a href="/docs/linux/man/7-create_type/">CREATE_TYPE</a></b>(7))</p>
