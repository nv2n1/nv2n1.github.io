---
title: "alter_database(7)"
name: "alter_database"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_database/"
description: "alter_database – change a database"
---

<p>ALTER_DATABASE – change a database</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER DATABASE name [ [ WITH ] option [ ... ] ]
where option can be:
    ALLOW_CONNECTIONS allowconn
    CONNECTION LIMIT connlimit
    IS_TEMPLATE istemplate
ALTER DATABASE name RENAME TO new_name
ALTER DATABASE name OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER DATABASE name SET TABLESPACE new_tablespace
ALTER DATABASE name REFRESH COLLATION VERSION
ALTER DATABASE name SET configuration_parameter { TO | = } { value | DEFAULT }
ALTER DATABASE name SET configuration_parameter FROM CURRENT
ALTER DATABASE name RESET configuration_parameter
ALTER DATABASE name RESET ALL</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER DATABASE</b> changes the attributes of a database.</p>
<p>The first form changes certain per-database settings. (See below for details.) Only the database owner or a superuser can change these settings.</p>
<p>The second form changes the name of the database. Only the database owner or a superuser can rename a database; non-superuser owners must also have the CREATEDB privilege. The current database cannot be renamed. (Connect to a different database if you need to do that.)</p>
<p>The third form changes the owner of the database. To alter the owner, you must be able to SET ROLE to the new owning role, and you must have the CREATEDB privilege. (Note that superusers have all these privileges automatically.)</p>
<p>The fourth form changes the default tablespace of the database. Only the database owner or a superuser can do this; you must also have create privilege for the new tablespace. This command physically moves any tables or indexes in the database's old default tablespace to the new tablespace. The new default tablespace must be empty for this database, and no one can be connected to the database. Tables and indexes in non-default tablespaces are unaffected. The method used to copy files to the new tablespace is affected by the file_copy_method setting.</p>
<p>The remaining forms change the session default for a run-time configuration variable for a PostgreSQL database. Whenever a new session is subsequently started in that database, the specified value becomes the session default value. The database-specific default overrides whatever setting is present in postgresql.conf or has been received from the <b>postgres</b> command line. Only the database owner or a superuser can change the session defaults for a database. Certain variables cannot be set this way, or can only be set by a superuser.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of the database whose attributes are to be altered.</p>
<p><i>allowconn</i></p>
<p>If false then no one can connect to this database.</p>
<p><i>connlimit</i></p>
<p>How many concurrent connections can be made to this database. -1 means no limit.</p>
<p><i>istemplate</i></p>
<p>If true, then this database can be cloned by any user with CREATEDB privileges; if false, then only superusers or the owner of the database can clone it.</p>
<p><i>new_name</i></p>
<p>The new name of the database.</p>
<p><i>new_owner</i></p>
<p>The new owner of the database.</p>
<p><i>new_tablespace</i></p>
<p>The new default tablespace of the database.</p><p>This form of the command cannot be executed inside a transaction block.</p> <p>REFRESH COLLATION VERSION</p>
<p>Update the database collation version. See Notes for background.</p>
<p><i>configuration_parameter</i> <br/> <i>value</i></p>
<p>Set this database's session default for the specified configuration parameter to the given value. If <i>value</i> is DEFAULT or, equivalently, RESET is used, the database-specific setting is removed, so the system-wide default setting will be inherited in new sessions. Use RESET ALL to clear all database-specific settings. SET FROM CURRENT saves the session's current value of the parameter as the database-specific value.</p><p>See <b><a href="/docs/linux/man/7-set/">SET</a></b>(7) and Chapter 19 for more information about allowed parameter names and values.</p> <h2>NOTES</h2>
<p>It is also possible to tie a session default to a specific role rather than to a database; see ALTER ROLE (<b><a href="/docs/linux/man/7-alter_role/">ALTER_ROLE</a></b>(7)). Role-specific settings override database-specific ones if there is a conflict.</p> <h2>EXAMPLES</h2>
<p>To disable index scans by default in the database test:</p>
 <pre>ALTER DATABASE test SET enable_indexscan TO off;</pre> <h2>COMPATIBILITY</h2>
<p>The <b>ALTER DATABASE</b> statement is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE DATABASE (<b><a href="/docs/linux/man/7-create_database/">CREATE_DATABASE</a></b>(7)), DROP DATABASE (<b><a href="/docs/linux/man/7-drop_database/">DROP_DATABASE</a></b>(7)), <b><a href="/docs/linux/man/7-set/">SET</a></b>(7), CREATE TABLESPACE (<b><a href="/docs/linux/man/7-create_tablespace/">CREATE_TABLESPACE</a></b>(7))</p>
