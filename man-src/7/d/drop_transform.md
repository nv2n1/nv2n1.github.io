---
title: "DROP_TRANSFORM(7)"
name: "drop_transform"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_transform/"
description: "drop_transform – remove a transform"
---

<p>DROP_TRANSFORM – remove a transform</p> <h2>SYNOPSIS</h2>
<pre><code>DROP TRANSFORM [ IF EXISTS ] FOR type_name LANGUAGE lang_name [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP TRANSFORM</b> removes a previously defined transform.</p>
<p>To be able to drop a transform, you must own the type and the language. These are the same privileges that are required to create a transform.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the transform does not exist. A notice is issued in this case.</p>
<p><i>type_name</i></p>
<p>The name of the data type of the transform.</p>
<p><i>lang_name</i></p>
<p>The name of the language of the transform.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the transform, and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the transform if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>To drop the transform for type hstore and language plpython3u:</p>
 <pre>DROP TRANSFORM FOR hstore LANGUAGE plpython3u;</pre> <h2>COMPATIBILITY</h2>
<p>This form of <b>DROP TRANSFORM</b> is a PostgreSQL extension. See CREATE TRANSFORM (<b><a href="/docs/linux/man/7-create_transform/">CREATE_TRANSFORM</a></b>(7)) for details.</p> <h2>SEE ALSO</h2>
<p>CREATE TRANSFORM (<b><a href="/docs/linux/man/7-create_transform/">CREATE_TRANSFORM</a></b>(7))</p>
