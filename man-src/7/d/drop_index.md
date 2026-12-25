---
title: "drop_index(7)"
name: "drop_index"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_index/"
description: "drop_index – remove an index"
---

<p>DROP_INDEX – remove an index</p> <h2>SYNOPSIS</h2>
<pre><code>DROP INDEX [ CONCURRENTLY ] [ IF EXISTS ] name [, ...] [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP INDEX</b> drops an existing index from the database system. To execute this command you must be the owner of the index.</p> <h2>PARAMETERS</h2>
<p>CONCURRENTLY</p>
<p>Drop the index without locking out concurrent selects, inserts, updates, and deletes on the index's table. A normal <b>DROP INDEX</b> acquires an ACCESS EXCLUSIVE lock on the table, blocking other accesses until the index drop can be completed. With this option, the command instead waits until conflicting transactions have completed.</p><p>There are several caveats to be aware of when using this option. Only one index name can be specified, and the CASCADE option is not supported. (Thus, an index that supports a UNIQUE or PRIMARY KEY constraint cannot be dropped this way.) Also, regular <b>DROP INDEX</b> commands can be performed within a transaction block, but <b>DROP INDEX CONCURRENTLY</b> cannot. Lastly, indexes on partitioned tables cannot be dropped using this option.</p>
<p>For temporary tables, <b>DROP INDEX</b> is always non-concurrent, as no other session can access them, and non-concurrent index drop is cheaper.</p> <p>IF EXISTS</p>
<p>Do not throw an error if the index does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an index to remove.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the index, and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the index if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>This command will remove the index title_idx:</p>
 <pre>DROP INDEX title_idx;</pre> <h2>COMPATIBILITY</h2>
<p><b>DROP INDEX</b> is a PostgreSQL language extension. There are no provisions for indexes in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE INDEX (<b><a href="/docs/linux/man/7-create_index/">CREATE_INDEX</a></b>(7))</p>
