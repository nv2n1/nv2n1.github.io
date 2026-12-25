---
title: "drop_view(7)"
name: "drop_view"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_view/"
description: "drop_view – remove a view"
---

<p>DROP_VIEW – remove a view</p> <h2>SYNOPSIS</h2>
<pre><code>DROP VIEW [ IF EXISTS ] name [, ...] [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP VIEW</b> drops an existing view. To execute this command you must be the owner of the view.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the view does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of the view to remove.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the view (such as other views), and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the view if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>This command will remove the view called kinds:</p>
 <pre>DROP VIEW kinds;</pre> <h2>COMPATIBILITY</h2>
<p>This command conforms to the SQL standard, except that the standard only allows one view to be dropped per command, and apart from the IF EXISTS option, which is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>ALTER VIEW (<b><a href="/docs/linux/man/7-alter_view/">ALTER_VIEW</a></b>(7)), CREATE VIEW (<b><a href="/docs/linux/man/7-create_view/">CREATE_VIEW</a></b>(7))</p>
