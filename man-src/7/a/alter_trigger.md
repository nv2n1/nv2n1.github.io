---
title: "alter_trigger(7)"
name: "alter_trigger"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_trigger/"
description: "alter_trigger – change the definition of a trigger"
---

<p>ALTER_TRIGGER – change the definition of a trigger</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER TRIGGER name ON table_name RENAME TO new_name
ALTER TRIGGER name ON table_name [ NO ] DEPENDS ON EXTENSION extension_name</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER TRIGGER</b> changes properties of an existing trigger.</p>
<p>The RENAME clause changes the name of the given trigger without otherwise changing the trigger definition. If the table that the trigger is on is a partitioned table, then corresponding clone triggers in the partitions are renamed too.</p>
<p>The DEPENDS ON EXTENSION clause marks the trigger as dependent on an extension, such that if the extension is dropped, the trigger will automatically be dropped as well.</p>
<p>You must own the table on which the trigger acts to be allowed to change its properties.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of an existing trigger to alter.</p>
<p><i>table_name</i></p>
<p>The name of the table on which this trigger acts.</p>
<p><i>new_name</i></p>
<p>The new name for the trigger.</p>
<p><i>extension_name</i></p>
<p>The name of the extension that the trigger is to depend on (or no longer dependent on, if NO is specified). A trigger that's marked as dependent on an extension is automatically dropped when the extension is dropped.</p> <h2>NOTES</h2>
<p>The ability to temporarily enable or disable a trigger is provided by <b>ALTER TABLE</b>, not by <b>ALTER TRIGGER</b>, because <b>ALTER TRIGGER</b> has no convenient way to express the option of enabling or disabling all of a table's triggers at once.</p> <h2>EXAMPLES</h2>
<p>To rename an existing trigger:</p>
 <pre>ALTER TRIGGER emp_stamp ON emp RENAME TO emp_track_chgs;</pre> <p>To mark a trigger as being dependent on an extension:</p>
 <pre>ALTER TRIGGER emp_stamp ON emp DEPENDS ON EXTENSION emplib;</pre> <h2>COMPATIBILITY</h2>
<p><b>ALTER TRIGGER</b> is a PostgreSQL extension of the SQL standard.</p> <h2>SEE ALSO</h2>
<p>ALTER TABLE (<b><a href="/docs/linux/man/7-alter_table/">ALTER_TABLE</a></b>(7))</p>
