---
title: "drop_extension(7)"
name: "drop_extension"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_extension/"
description: "drop_extension – remove an extension"
---

<p>DROP_EXTENSION – remove an extension</p> <h2>SYNOPSIS</h2>
<pre><code>DROP EXTENSION [ IF EXISTS ] name [, ...] [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP EXTENSION</b> removes extensions from the database. Dropping an extension causes its member objects, and other explicitly dependent routines (see ALTER ROUTINE (<b>ALTER_ROUTINE</b>(7)), the DEPENDS ON EXTENSION <i>extension_name</i> action), to be dropped as well.</p>
<p>You must own the extension to use <b>DROP EXTENSION</b>.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the extension does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name of an installed extension.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the extension, and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>This option prevents the specified extensions from being dropped if other objects, besides these extensions, their members, and their explicitly dependent routines, depend on them. This is the default.</p> <h2>EXAMPLES</h2>
<p>To remove the extension hstore from the current database:</p>
 <pre>DROP EXTENSION hstore;</pre> <p>This command will fail if any of hstore's objects are in use in the database, for example if any tables have columns of the hstore type. Add the CASCADE option to forcibly remove those dependent objects as well.</p> <h2>COMPATIBILITY</h2>
<p><b>DROP EXTENSION</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE EXTENSION (<b><a href="/docs/linux/man/7-create_extension/">CREATE_EXTENSION</a></b>(7)), ALTER EXTENSION (<b><a href="/docs/linux/man/7-alter_extension/">ALTER_EXTENSION</a></b>(7))</p>
