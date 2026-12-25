---
title: "drop_server(7)"
name: "drop_server"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_server/"
description: "drop_server – remove a foreign server descriptor"
---

<p>DROP_SERVER – remove a foreign server descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>DROP SERVER [ IF EXISTS ] name [, ...] [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP SERVER</b> removes an existing foreign server descriptor. To execute this command, the current user must be the owner of the server.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the server does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name of an existing server.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the server (such as user mappings), and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the server if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>Drop a server foo if it exists:</p>
 <pre>DROP SERVER IF EXISTS foo;</pre> <h2>COMPATIBILITY</h2>
<p><b>DROP SERVER</b> conforms to ISO/IEC 9075-9 (SQL/MED). The IF EXISTS clause is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE SERVER (<b><a href="/docs/linux/man/7-create_server/">CREATE_SERVER</a></b>(7)), ALTER SERVER (<b><a href="/docs/linux/man/7-alter_server/">ALTER_SERVER</a></b>(7))</p>
