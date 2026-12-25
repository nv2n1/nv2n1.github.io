---
title: "drop_trigger(7)"
name: "drop_trigger"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_trigger/"
description: "drop_trigger – remove a trigger"
---

<p>DROP_TRIGGER – remove a trigger</p> <h2>SYNOPSIS</h2>
<pre><code>DROP TRIGGER [ IF EXISTS ] name ON table_name [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP TRIGGER</b> removes an existing trigger definition. To execute this command, the current user must be the owner of the table for which the trigger is defined.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the trigger does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name of the trigger to remove.</p>
<p><i>table_name</i></p>
<p>The name (optionally schema-qualified) of the table for which the trigger is defined.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the trigger, and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the trigger if any objects depend on it. This is the default.</p> <h2>EXAMPLES</h2>
<p>Destroy the trigger if_dist_exists on the table films:</p>
 <pre>DROP TRIGGER if_dist_exists ON films;</pre> <h2>COMPATIBILITY</h2>
<p>The <b>DROP TRIGGER</b> statement in PostgreSQL is incompatible with the SQL standard. In the SQL standard, trigger names are not local to tables, so the command is simply DROP TRIGGER <i>name</i>.</p> <h2>SEE ALSO</h2>
<p>CREATE TRIGGER (<b><a href="/docs/linux/man/7-create_trigger/">CREATE_TRIGGER</a></b>(7))</p>
