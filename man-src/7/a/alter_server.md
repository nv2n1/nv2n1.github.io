---
title: "alter_server(7)"
name: "alter_server"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_server/"
description: "alter_server – change the definition of a foreign server"
---

<p>ALTER_SERVER – change the definition of a foreign server</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER SERVER name [ VERSION 'new_version' ]
    [ OPTIONS ( [ ADD | SET | DROP ] option ['value'] [, ... ] ) ]
ALTER SERVER name OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER SERVER name RENAME TO new_name</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER SERVER</b> changes the definition of a foreign server. The first form changes the server version string or the generic options of the server (at least one clause is required). The second form changes the owner of the server.</p>
<p>To alter the server you must be the owner of the server. Additionally to alter the owner, you must be able to SET ROLE to the new owning role, and you must have USAGE privilege on the server's foreign-data wrapper. (Note that superusers satisfy all these criteria automatically.)</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of an existing server.</p>
<p><i>new_version</i></p>
<p>New server version.</p>
<p>OPTIONS ( [ ADD | SET | DROP ] <i>option</i> ['<i>value</i>'] [, ... ] )</p>
<p>Change options for the server. ADD, SET, and DROP specify the action to be performed. ADD is assumed if no operation is explicitly specified. Option names must be unique; names and values are also validated using the server's foreign-data wrapper library.</p>
<p><i>new_owner</i></p>
<p>The user name of the new owner of the foreign server.</p>
<p><i>new_name</i></p>
<p>The new name for the foreign server.</p> <h2>EXAMPLES</h2>
<p>Alter server foo, add connection options:</p>
 <pre>ALTER SERVER foo OPTIONS (host 'foo', dbname 'foodb');</pre> <p>Alter server foo, change version, change host option:</p>
 <pre>ALTER SERVER foo VERSION '8.4' OPTIONS (SET host 'baz');</pre> <h2>COMPATIBILITY</h2>
<p><b>ALTER SERVER</b> conforms to ISO/IEC 9075-9 (SQL/MED). The OWNER TO and RENAME forms are PostgreSQL extensions.</p> <h2>SEE ALSO</h2>
<p>CREATE SERVER (<b><a href="/docs/linux/man/7-create_server/">CREATE_SERVER</a></b>(7)), DROP SERVER (<b><a href="/docs/linux/man/7-drop_server/">DROP_SERVER</a></b>(7))</p>
