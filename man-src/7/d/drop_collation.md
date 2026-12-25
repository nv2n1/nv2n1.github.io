---
title: "drop_collation(7)"
name: "drop_collation"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_collation/"
description: "drop_collation – remove a collation"
---

<p>DROP_COLLATION – remove a collation</p> <h2>SYNOPSIS</h2>
<pre><code>DROP COLLATION [ IF EXISTS ] name [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP COLLATION</b> removes a previously defined collation. To be able to drop a collation, you must own the collation.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the collation does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name of the collation. The collation name can be schema-qualified.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the collation, and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the collation if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>To drop the collation named german:</p>
 <pre>DROP COLLATION german;</pre> <h2>COMPATIBILITY</h2>
<p>The <b>DROP COLLATION</b> command conforms to the SQL standard, apart from the IF EXISTS option, which is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>ALTER COLLATION (<b><a href="/docs/linux/man/7-alter_collation/">ALTER_COLLATION</a></b>(7)), CREATE COLLATION (<b><a href="/docs/linux/man/7-create_collation/">CREATE_COLLATION</a></b>(7))</p>
