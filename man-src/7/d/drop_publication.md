---
title: "DROP_PUBLICATION(7)"
name: "drop_publication"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_publication/"
description: "drop_publication – remove a publication"
---

<p>DROP_PUBLICATION – remove a publication</p> <h2>SYNOPSIS</h2>
<pre><code>DROP PUBLICATION [ IF EXISTS ] name [, ...] [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP PUBLICATION</b> removes an existing publication from the database.</p>
<p>A publication can only be dropped by its owner or a superuser.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the publication does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name of an existing publication.</p>
<p>CASCADE <br/> RESTRICT</p>
<p>These key words do not have any effect, since there are no dependencies on publications.</p> <h2>EXAMPLES</h2>
<p>Drop a publication:</p>
 <pre>DROP PUBLICATION mypublication;</pre> <h2>COMPATIBILITY</h2>
<p><b>DROP PUBLICATION</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE PUBLICATION (<b><a href="/docs/linux/man/7-create_publication/">CREATE_PUBLICATION</a></b>(7)), ALTER PUBLICATION (<b><a href="/docs/linux/man/7-alter_publication/">ALTER_PUBLICATION</a></b>(7))</p>
