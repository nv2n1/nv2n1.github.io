---
title: "create_user_mapping(7)"
name: "create_user_mapping"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_user_mapping/"
description: "create_user_mapping – define a new mapping of a user to a foreign server"
---

<p>CREATE_USER_MAPPING – define a new mapping of a user to a foreign server</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE USER MAPPING [ IF NOT EXISTS ] FOR { user_name | USER | CURRENT_ROLE | CURRENT_USER | PUBLIC }
    SERVER server_name
    [ OPTIONS ( option 'value' [ , ... ] ) ]</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE USER MAPPING</b> defines a mapping of a user to a foreign server. A user mapping typically encapsulates connection information that a foreign-data wrapper uses together with the information encapsulated by a foreign server to access an external data resource.</p>
<p>The owner of a foreign server can create user mappings for that server for any user. Also, a user can create a user mapping for their own user name if USAGE privilege on the server has been granted to the user.</p> <h2>PARAMETERS</h2>
<p>IF NOT EXISTS</p>
<p>Do not throw an error if a mapping of the given user to the given foreign server already exists. A notice is issued in this case. Note that there is no guarantee that the existing user mapping is anything like the one that would have been created.</p>
<p><i>user_name</i></p>
<p>The name of an existing user that is mapped to foreign server. CURRENT_ROLE, CURRENT_USER, and USER match the name of the current user. When PUBLIC is specified, a so-called public mapping is created that is used when no user-specific mapping is applicable.</p>
<p><i>server_name</i></p>
<p>The name of an existing server for which the user mapping is to be created.</p>
<p>OPTIONS ( <i>option</i> '<i>value</i>' [, ... ] )</p>
<p>This clause specifies the options of the user mapping. The options typically define the actual user name and password of the mapping. Option names must be unique. The allowed option names and values are specific to the server's foreign-data wrapper.</p> <h2>EXAMPLES</h2>
<p>Create a user mapping for user bob, server foo:</p>
 <pre>CREATE USER MAPPING FOR bob SERVER foo OPTIONS (user 'bob', password 'secret');</pre> <h2>COMPATIBILITY</h2>
<p><b>CREATE USER MAPPING</b> conforms to ISO/IEC 9075-9 (SQL/MED).</p> <h2>SEE ALSO</h2>
<p>ALTER USER MAPPING (<b><a href="/docs/linux/man/7-alter_user_mapping/">ALTER_USER_MAPPING</a></b>(7)), DROP USER MAPPING (<b><a href="/docs/linux/man/7-drop_user_mapping/">DROP_USER_MAPPING</a></b>(7)), CREATE FOREIGN DATA WRAPPER (<b><a href="/docs/linux/man/7-create_foreign_data_wrapper/">CREATE_FOREIGN_DATA_WRAPPER</a></b>(7)), CREATE SERVER (<b><a href="/docs/linux/man/7-create_server/">CREATE_SERVER</a></b>(7))</p>
