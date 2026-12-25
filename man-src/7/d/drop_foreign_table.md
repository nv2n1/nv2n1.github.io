---
title: "drop_foreign_table(7)"
name: "drop_foreign_table"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_foreign_table/"
description: "drop_foreign_table – remove a foreign table"
---

<p>DROP_FOREIGN_TABLE – remove a foreign table</p> <h2>SYNOPSIS</h2>
<pre><code>DROP FOREIGN TABLE [ IF EXISTS ] name [, ...] [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP FOREIGN TABLE</b> removes a foreign table. Only the owner of a foreign table can remove it.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the foreign table does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of the foreign table to drop.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the foreign table (such as views), and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the foreign table if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>To destroy two foreign tables, films and distributors:</p>
 <pre>DROP FOREIGN TABLE films, distributors;</pre> <h2>COMPATIBILITY</h2>
<p>This command conforms to ISO/IEC 9075-9 (SQL/MED), except that the standard only allows one foreign table to be dropped per command, and apart from the IF EXISTS option, which is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>ALTER FOREIGN TABLE (<b><a href="/docs/linux/man/7-alter_foreign_table/">ALTER_FOREIGN_TABLE</a></b>(7)), CREATE FOREIGN TABLE (<b><a href="/docs/linux/man/7-create_foreign_table/">CREATE_FOREIGN_TABLE</a></b>(7))</p>
