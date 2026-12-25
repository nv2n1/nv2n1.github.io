---
title: "DROP_POLICY(7)"
name: "drop_policy"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_policy/"
description: "drop_policy – remove a row-level security policy from a table"
---

<p>DROP_POLICY – remove a row-level security policy from a table</p> <h2>SYNOPSIS</h2>
<pre><code>DROP POLICY [ IF EXISTS ] name ON table_name [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP POLICY</b> removes the specified policy from the table. Note that if the last policy is removed for a table and the table still has row-level security enabled via <b>ALTER TABLE</b>, then the default-deny policy will be used. ALTER TABLE ... DISABLE ROW LEVEL SECURITY can be used to disable row-level security for a table, whether policies for the table exist or not.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the policy does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name of the policy to drop.</p>
<p><i>table_name</i></p>
<p>The name (optionally schema-qualified) of the table that the policy is on.</p>
<p>CASCADE <br/> RESTRICT</p>
<p>These key words do not have any effect, since there are no dependencies on policies.</p> <h2>EXAMPLES</h2>
<p>To drop the policy called p1 on the table named my_table:</p>
 <pre>DROP POLICY p1 ON my_table;</pre> <h2>COMPATIBILITY</h2>
<p><b>DROP POLICY</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE POLICY (<b><a href="/docs/linux/man/7-create_policy/">CREATE_POLICY</a></b>(7)), ALTER POLICY (<b><a href="/docs/linux/man/7-alter_policy/">ALTER_POLICY</a></b>(7))</p>
