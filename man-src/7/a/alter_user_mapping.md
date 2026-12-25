---
title: "alter_user_mapping(7)"
name: "alter_user_mapping"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_user_mapping/"
description: "alter_user_mapping – change the definition of a user mapping"
---

<p>ALTER_USER_MAPPING – change the definition of a user mapping</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER USER MAPPING FOR { user_name | USER | CURRENT_ROLE | CURRENT_USER | SESSION_USER | PUBLIC }
    SERVER server_name
    OPTIONS ( [ ADD | SET | DROP ] option ['value'] [, ... ] )</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER USER MAPPING</b> changes the definition of a user mapping.</p>
<p>The owner of a foreign server can alter user mappings for that server for any user. Also, a user can alter a user mapping for their own user name if USAGE privilege on the server has been granted to the user.</p> <h2>PARAMETERS</h2>
<p><i>user_name</i></p>
<p>User name of the mapping. CURRENT_ROLE, CURRENT_USER, and USER match the name of the current user. PUBLIC is used to match all present and future user names in the system.</p>
<p><i>server_name</i></p>
<p>Server name of the user mapping.</p>
<p>OPTIONS ( [ ADD | SET | DROP ] <i>option</i> ['<i>value</i>'] [, ... ] )</p>
<p>Change options for the user mapping. The new options override any previously specified options. ADD, SET, and DROP specify the action to be performed. ADD is assumed if no operation is explicitly specified. Option names must be unique; options are also validated by the server's foreign-data wrapper.</p> <h2>EXAMPLES</h2>
<p>Change the password for user mapping bob, server foo:</p>
 <pre>ALTER USER MAPPING FOR bob SERVER foo OPTIONS (SET password 'public');</pre> <h2>COMPATIBILITY</h2>
<p><b>ALTER USER MAPPING</b> conforms to ISO/IEC 9075-9 (SQL/MED). There is a subtle syntax issue: The standard omits the FOR key word. Since both CREATE USER MAPPING and DROP USER MAPPING use FOR in analogous positions, and IBM DB2 (being the other major SQL/MED implementation) also requires it for ALTER USER MAPPING, PostgreSQL diverges from the standard here in the interest of consistency and interoperability.</p> <h2>SEE ALSO</h2>
<p>CREATE USER MAPPING (<b><a href="/docs/linux/man/7-create_user_mapping/">CREATE_USER_MAPPING</a></b>(7)), DROP USER MAPPING (<b><a href="/docs/linux/man/7-drop_user_mapping/">DROP_USER_MAPPING</a></b>(7))</p>
