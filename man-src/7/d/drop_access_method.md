---
title: "DROP_ACCESS_METHOD(7)"
name: "drop_access_method"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_access_method/"
description: "drop_access_method – remove an access method"
---

<p>DROP_ACCESS_METHOD – remove an access method</p> <h2>SYNOPSIS</h2>
<pre><code>DROP ACCESS METHOD [ IF EXISTS ] name [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP ACCESS METHOD</b> removes an existing access method. Only superusers can drop access methods.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the access method does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name of an existing access method.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the access method (such as operator classes, operator families, and indexes), and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the access method if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>Drop the access method heptree:</p>
 <pre>DROP ACCESS METHOD heptree;</pre> <h2>COMPATIBILITY</h2>
<p><b>DROP ACCESS METHOD</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE ACCESS METHOD (<b><a href="/docs/linux/man/7-create_access_method/">CREATE_ACCESS_METHOD</a></b>(7))</p>
