---
title: "drop_role(7)"
name: "drop_role"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_role/"
description: "drop_role – remove a database role"
---

<p>DROP_ROLE – remove a database role</p> <h2>SYNOPSIS</h2>
<pre><code>DROP ROLE [ IF EXISTS ] name [, ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP ROLE</b> removes the specified role(s). To drop a superuser role, you must be a superuser yourself; to drop non-superuser roles, you must have CREATEROLE privilege and have been granted ADMIN OPTION on the role.</p>
<p>A role cannot be removed if it is still referenced in any database of the cluster; an error will be raised if so. Before dropping the role, you must drop all the objects it owns (or reassign their ownership) and revoke any privileges the role has been granted on other objects. The <b>REASSIGN OWNED</b> and <b>DROP OWNED</b> commands can be useful for this purpose; see Section 21.4 for more discussion.</p>
<p>However, it is not necessary to remove role memberships involving the role; <b>DROP ROLE</b> automatically revokes any memberships of the target role in other roles, and of other roles in the target role. The other roles are not dropped nor otherwise affected.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the role does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name of the role to remove.</p> <h2>NOTES</h2>
<p>PostgreSQL includes a program <b><a href="/docs/linux/man/1-dropuser/">dropuser</a></b>(1) that has the same functionality as this command (in fact, it calls this command) but can be run from the command shell.</p> <h2>EXAMPLES</h2>
<p>To drop a role:</p>
 <pre>DROP ROLE jonathan;</pre> <h2>COMPATIBILITY</h2>
<p>The SQL standard defines <b>DROP ROLE</b>, but it allows only one role to be dropped at a time, and it specifies different privilege requirements than PostgreSQL uses.</p> <h2>SEE ALSO</h2>
<p>CREATE ROLE (<b><a href="/docs/linux/man/7-create_role/">CREATE_ROLE</a></b>(7)), ALTER ROLE (<b><a href="/docs/linux/man/7-alter_role/">ALTER_ROLE</a></b>(7)), SET ROLE (<b><a href="/docs/linux/man/7-set_role/">SET_ROLE</a></b>(7))</p>
