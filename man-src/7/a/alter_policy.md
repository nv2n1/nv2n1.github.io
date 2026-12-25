---
title: "ALTER_POLICY(7)"
name: "alter_policy"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_policy/"
description: "alter_policy – change the definition of a row-level security policy"
---

<p>ALTER_POLICY – change the definition of a row-level security policy</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER POLICY name ON table_name RENAME TO new_name
ALTER POLICY name ON table_name
    [ TO { role_name | PUBLIC | CURRENT_ROLE | CURRENT_USER | SESSION_USER } [, ...] ]
    [ USING ( using_expression ) ]
    [ WITH CHECK ( check_expression ) ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER POLICY</b> changes the definition of an existing row-level security policy. Note that <b>ALTER POLICY</b> only allows the set of roles to which the policy applies and the USING and WITH CHECK expressions to be modified. To change other properties of a policy, such as the command to which it applies or whether it is permissive or restrictive, the policy must be dropped and recreated.</p>
<p>To use <b>ALTER POLICY</b>, you must own the table that the policy applies to.</p>
<p>In the second form of <b>ALTER POLICY</b>, the role list, <i>using_expression</i>, and <i>check_expression</i> are replaced independently if specified. When one of those clauses is omitted, the corresponding part of the policy is unchanged.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of an existing policy to alter.</p>
<p><i>table_name</i></p>
<p>The name (optionally schema-qualified) of the table that the policy is on.</p>
<p><i>new_name</i></p>
<p>The new name for the policy.</p>
<p><i>role_name</i></p>
<p>The role(s) to which the policy applies. Multiple roles can be specified at one time. To apply the policy to all roles, use PUBLIC.</p>
<p><i>using_expression</i></p>
<p>The USING expression for the policy. See CREATE POLICY (<b><a href="/docs/linux/man/7-create_policy/">CREATE_POLICY</a></b>(7)) for details.</p>
<p><i>check_expression</i></p>
<p>The WITH CHECK expression for the policy. See CREATE POLICY (<b><a href="/docs/linux/man/7-create_policy/">CREATE_POLICY</a></b>(7)) for details.</p> <h2>COMPATIBILITY</h2>
<p><b>ALTER POLICY</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE POLICY (<b><a href="/docs/linux/man/7-create_policy/">CREATE_POLICY</a></b>(7)), DROP POLICY (<b><a href="/docs/linux/man/7-drop_policy/">DROP_POLICY</a></b>(7))</p>
