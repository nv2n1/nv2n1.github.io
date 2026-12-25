---
title: "create_server(7)"
name: "create_server"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_server/"
description: "create_server – define a new foreign server"
---

<p>CREATE_SERVER – define a new foreign server</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE SERVER [ IF NOT EXISTS ] server_name [ TYPE 'server_type' ] [ VERSION 'server_version' ]
    FOREIGN DATA WRAPPER fdw_name
    [ OPTIONS ( option 'value' [, ... ] ) ]</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE SERVER</b> defines a new foreign server. The user who defines the server becomes its owner.</p>
<p>A foreign server typically encapsulates connection information that a foreign-data wrapper uses to access an external data resource. Additional user-specific connection information may be specified by means of user mappings.</p>
<p>The server name must be unique within the database.</p>
<p>Creating a server requires USAGE privilege on the foreign-data wrapper being used.</p> <h2>PARAMETERS</h2>
<p>IF NOT EXISTS</p>
<p>Do not throw an error if a server with the same name already exists. A notice is issued in this case. Note that there is no guarantee that the existing server is anything like the one that would have been created.</p>
<p><i>server_name</i></p>
<p>The name of the foreign server to be created.</p>
<p><i>server_type</i></p>
<p>Optional server type, potentially useful to foreign-data wrappers.</p>
<p><i>server_version</i></p>
<p>Optional server version, potentially useful to foreign-data wrappers.</p>
<p><i>fdw_name</i></p>
<p>The name of the foreign-data wrapper that manages the server.</p>
<p>OPTIONS ( <i>option</i> '<i>value</i>' [, ... ] )</p>
<p>This clause specifies the options for the server. The options typically define the connection details of the server, but the actual names and values are dependent on the server's foreign-data wrapper.</p> <h2>NOTES</h2>
<p>When using the dblink module, a foreign server's name can be used as an argument of the <b><a href="/docs/linux/man/3-dblink_connect/">dblink_connect</a></b>(3) function to indicate the connection parameters. It is necessary to have the USAGE privilege on the foreign server to be able to use it in this way.</p>
<p>If the foreign server supports sort pushdown, it is necessary for it to have the same sort ordering as the local server.</p> <h2>EXAMPLES</h2>
<p>Create a server myserver that uses the foreign-data wrapper postgres_fdw:</p>
 <pre>CREATE SERVER myserver FOREIGN DATA WRAPPER postgres_fdw OPTIONS (host 'foo', dbname 'foodb', port '5432');</pre> <p>See postgres_fdw for more details.</p> <h2>COMPATIBILITY</h2>
<p><b>CREATE SERVER</b> conforms to ISO/IEC 9075-9 (SQL/MED).</p> <h2>SEE ALSO</h2>
<p>ALTER SERVER (<b><a href="/docs/linux/man/7-alter_server/">ALTER_SERVER</a></b>(7)), DROP SERVER (<b><a href="/docs/linux/man/7-drop_server/">DROP_SERVER</a></b>(7)), CREATE FOREIGN DATA WRAPPER (<b><a href="/docs/linux/man/7-create_foreign_data_wrapper/">CREATE_FOREIGN_DATA_WRAPPER</a></b>(7)), CREATE FOREIGN TABLE (<b><a href="/docs/linux/man/7-create_foreign_table/">CREATE_FOREIGN_TABLE</a></b>(7)), CREATE USER MAPPING (<b><a href="/docs/linux/man/7-create_user_mapping/">CREATE_USER_MAPPING</a></b>(7))</p>
