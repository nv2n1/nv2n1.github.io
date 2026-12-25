---
title: "drop_tablespace(7)"
name: "drop_tablespace"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_tablespace/"
description: "drop_tablespace – remove a tablespace"
---

<p>DROP_TABLESPACE – remove a tablespace</p> <h2>SYNOPSIS</h2>
<pre><code>DROP TABLESPACE [ IF EXISTS ] name</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP TABLESPACE</b> removes a tablespace from the system.</p>
<p>A tablespace can only be dropped by its owner or a superuser. The tablespace must be empty of all database objects before it can be dropped. It is possible that objects in other databases might still reside in the tablespace even if no objects in the current database are using the tablespace. Also, if the tablespace is listed in the temp_tablespaces setting of any active session, the <b>DROP</b> might fail due to temporary files residing in the tablespace.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the tablespace does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name of a tablespace.</p> <h2>NOTES</h2>
<p><b>DROP TABLESPACE</b> cannot be executed inside a transaction block.</p> <h2>EXAMPLES</h2>
<p>To remove tablespace mystuff from the system:</p>
 <pre>DROP TABLESPACE mystuff;</pre> <h2>COMPATIBILITY</h2>
<p><b>DROP TABLESPACE</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE TABLESPACE (<b><a href="/docs/linux/man/7-create_tablespace/">CREATE_TABLESPACE</a></b>(7)), ALTER TABLESPACE (<b><a href="/docs/linux/man/7-alter_tablespace/">ALTER_TABLESPACE</a></b>(7))</p>
