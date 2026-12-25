---
title: "drop_cast(7)"
name: "drop_cast"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_cast/"
description: "drop_cast – remove a cast"
---

<p>DROP_CAST – remove a cast</p> <h2>SYNOPSIS</h2>
<pre><code>DROP CAST [ IF EXISTS ] (source_type AS target_type) [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP CAST</b> removes a previously defined cast.</p>
<p>To be able to drop a cast, you must own the source or the target data type. These are the same privileges that are required to create a cast.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the cast does not exist. A notice is issued in this case.</p>
<p><i>source_type</i></p>
<p>The name of the source data type of the cast.</p>
<p><i>target_type</i></p>
<p>The name of the target data type of the cast.</p>
<p>CASCADE <br/> RESTRICT</p>
<p>These key words do not have any effect, since there are no dependencies on casts.</p> <h2>EXAMPLES</h2>
<p>To drop the cast from type text to type int:</p>
 <pre>DROP CAST (text AS int);</pre> <h2>COMPATIBILITY</h2>
<p>The <b>DROP CAST</b> command conforms to the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE CAST (<b><a href="/docs/linux/man/7-create_cast/">CREATE_CAST</a></b>(7))</p>
