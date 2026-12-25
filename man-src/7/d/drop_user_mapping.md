---
title: "drop_user_mapping(7)"
name: "drop_user_mapping"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_user_mapping/"
description: "drop_user_mapping – remove a user mapping for a foreign server"
---

<p>DROP_USER_MAPPING – remove a user mapping for a foreign server</p> <h2>SYNOPSIS</h2>
<pre><code>DROP USER MAPPING [ IF EXISTS ] FOR { user_name | USER | CURRENT_ROLE | CURRENT_USER | PUBLIC } SERVER server_name</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP USER MAPPING</b> removes an existing user mapping from foreign server.</p>
<p>The owner of a foreign server can drop user mappings for that server for any user. Also, a user can drop a user mapping for their own user name if USAGE privilege on the server has been granted to the user.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the user mapping does not exist. A notice is issued in this case.</p>
<p><i>user_name</i></p>
<p>User name of the mapping. CURRENT_ROLE, CURRENT_USER, and USER match the name of the current user. PUBLIC is used to match all present and future user names in the system.</p>
<p><i>server_name</i></p>
<p>Server name of the user mapping.</p> <h2>EXAMPLES</h2>
<p>Drop a user mapping bob, server foo if it exists:</p>
 <pre>DROP USER MAPPING IF EXISTS FOR bob SERVER foo;</pre> <h2>COMPATIBILITY</h2>
<p><b>DROP USER MAPPING</b> conforms to ISO/IEC 9075-9 (SQL/MED). The IF EXISTS clause is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE USER MAPPING (<b><a href="/docs/linux/man/7-create_user_mapping/">CREATE_USER_MAPPING</a></b>(7)), ALTER USER MAPPING (<b><a href="/docs/linux/man/7-alter_user_mapping/">ALTER_USER_MAPPING</a></b>(7))</p>
