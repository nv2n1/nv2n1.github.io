---
title: "drop_foreign_data_wrapper(7)"
name: "drop_foreign_data_wrapper"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_foreign_data_wrapper/"
description: "drop_foreign_data_wrapper – remove a foreign-data wrapper"
---

<p>DROP_FOREIGN_DATA_WRAPPER – remove a foreign-data wrapper</p> <h2>SYNOPSIS</h2>
<pre><code>DROP FOREIGN DATA WRAPPER [ IF EXISTS ] name [, ...] [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP FOREIGN DATA WRAPPER</b> removes an existing foreign-data wrapper. To execute this command, the current user must be the owner of the foreign-data wrapper.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the foreign-data wrapper does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name of an existing foreign-data wrapper.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the foreign-data wrapper (such as foreign tables and servers), and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the foreign-data wrapper if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>Drop the foreign-data wrapper dbi:</p>
 <pre>DROP FOREIGN DATA WRAPPER dbi;</pre> <h2>COMPATIBILITY</h2>
<p><b>DROP FOREIGN DATA WRAPPER</b> conforms to ISO/IEC 9075-9 (SQL/MED). The IF EXISTS clause is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE FOREIGN DATA WRAPPER (<b><a href="/docs/linux/man/7-create_foreign_data_wrapper/">CREATE_FOREIGN_DATA_WRAPPER</a></b>(7)), ALTER FOREIGN DATA WRAPPER (<b><a href="/docs/linux/man/7-alter_foreign_data_wrapper/">ALTER_FOREIGN_DATA_WRAPPER</a></b>(7))</p>
