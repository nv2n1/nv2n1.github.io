---
title: "DROP_STATISTICS(7)"
name: "drop_statistics"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_statistics/"
description: "drop_statistics – remove extended statistics"
---

<p>DROP_STATISTICS – remove extended statistics</p> <h2>SYNOPSIS</h2>
<pre><code>DROP STATISTICS [ IF EXISTS ] name [, ...] [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP STATISTICS</b> removes statistics object(s) from the database. Only the statistics object's owner, the schema owner, or a superuser can drop a statistics object.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the statistics object does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of the statistics object to drop.</p>
<p>CASCADE <br/> RESTRICT</p>
<p>These key words do not have any effect, since there are no dependencies on statistics.</p> <h2>EXAMPLES</h2>
<p>To destroy two statistics objects in different schemas, without failing if they don't exist:</p>
 <pre>DROP STATISTICS IF EXISTS
    accounting.users_uid_creation,
    public.grants_user_role;</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>DROP STATISTICS</b> command in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>ALTER STATISTICS (<b><a href="/docs/linux/man/7-alter_statistics/">ALTER_STATISTICS</a></b>(7)), CREATE STATISTICS (<b><a href="/docs/linux/man/7-create_statistics/">CREATE_STATISTICS</a></b>(7))</p>
