---
title: "alter_group(7)"
name: "alter_group"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_group/"
description: "alter_group – change role name or membership"
---

<p>ALTER_GROUP – change role name or membership</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER GROUP role_specification ADD USER user_name [, ... ]
ALTER GROUP role_specification DROP USER user_name [, ... ]
where role_specification can be:
    role_name
  | CURRENT_ROLE
  | CURRENT_USER
  | SESSION_USER
ALTER GROUP group_name RENAME TO new_name</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER GROUP</b> changes the attributes of a user group. This is an obsolete command, though still accepted for backwards compatibility, because groups (and users too) have been superseded by the more general concept of roles.</p>
<p>The first two variants add users to a group or remove them from a group. (Any role can play the part of either a “user” or a “group” for this purpose.) These variants are effectively equivalent to granting or revoking membership in the role named as the “group”; so the preferred way to do this is to use <b>GRANT</b> or <b>REVOKE</b>. Note that <b>GRANT</b> and <b>REVOKE</b> have additional options which are not available with this command, such as the ability to grant and revoke ADMIN OPTION, and the ability to specify the grantor.</p>
<p>The third variant changes the name of the group. This is exactly equivalent to renaming the role with <b>ALTER ROLE</b>.</p> <h2>PARAMETERS</h2>
<p><i>group_name</i></p>
<p>The name of the group (role) to modify.</p>
<p><i>user_name</i></p>
<p>Users (roles) that are to be added to or removed from the group. The users must already exist; <b>ALTER GROUP</b> does not create or drop users.</p>
<p><i>new_name</i></p>
<p>The new name of the group.</p> <h2>EXAMPLES</h2>
<p>Add users to a group:</p>
 <pre>ALTER GROUP staff ADD USER karl, john;</pre> <p>Remove a user from a group:</p>
 <pre>ALTER GROUP workers DROP USER beth;</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>ALTER GROUP</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-grant/">GRANT</a></b>(7), <b><a href="/docs/linux/man/7-revoke/">REVOKE</a></b>(7), ALTER ROLE (<b><a href="/docs/linux/man/7-alter_role/">ALTER_ROLE</a></b>(7))</p>
