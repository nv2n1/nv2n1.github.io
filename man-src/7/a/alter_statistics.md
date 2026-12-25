---
title: "ALTER_STATISTICS(7)"
name: "alter_statistics"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_statistics/"
description: "alter_statistics – change the definition of an extended statistics object"
---

<p>ALTER_STATISTICS – change the definition of an extended statistics object</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER STATISTICS name OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER STATISTICS name RENAME TO new_name
ALTER STATISTICS name SET SCHEMA new_schema
ALTER STATISTICS name SET STATISTICS { new_target | DEFAULT }</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER STATISTICS</b> changes the parameters of an existing extended statistics object. Any parameters not specifically set in the <b>ALTER STATISTICS</b> command retain their prior settings.</p>
<p>You must own the statistics object to use <b>ALTER STATISTICS</b>. To change a statistics object's schema, you must also have CREATE privilege on the new schema. To alter the owner, you must be able to SET ROLE to the new owning role, and that role must have CREATE privilege on the statistics object's schema. (These restrictions enforce that altering the owner doesn't do anything you couldn't do by dropping and recreating the statistics object. However, a superuser can alter ownership of any statistics object anyway.)</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of the statistics object to be altered.</p>
<p><i>new_owner</i></p>
<p>The user name of the new owner of the statistics object.</p>
<p><i>new_name</i></p>
<p>The new name for the statistics object.</p>
<p><i>new_schema</i></p>
<p>The new schema for the statistics object.</p>
<p><i>new_target</i></p>
<p>The statistic-gathering target for this statistics object for subsequent <b>ANALYZE</b> operations. The target can be set in the range 0 to 10000. Set it to DEFAULT to revert to using the system default statistics target (default_statistics_target). (Setting to a value of -1 is an obsolete way spelling to get the same outcome.) For more information on the use of statistics by the PostgreSQL query planner, refer to Section 14.2.</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>ALTER STATISTICS</b> command in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE STATISTICS (<b><a href="/docs/linux/man/7-create_statistics/">CREATE_STATISTICS</a></b>(7)), DROP STATISTICS (<b><a href="/docs/linux/man/7-drop_statistics/">DROP_STATISTICS</a></b>(7))</p>
