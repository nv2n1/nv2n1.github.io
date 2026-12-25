---
title: "set_role(7)"
name: "set_role"
section: "7"
letter: "s"
url: "/docs/linux/man/7-set_role/"
description: "set_role – set the current user identifier of the current session"
---

<p>SET_ROLE – set the current user identifier of the current session</p> <h2>SYNOPSIS</h2>
<pre><code>SET [ SESSION | LOCAL ] ROLE role_name
SET [ SESSION | LOCAL ] ROLE NONE
RESET ROLE</code></pre><h2>DESCRIPTION</h2>
<p>This command sets the current user identifier of the current SQL session to be <i>role_name</i>. The role name can be written as either an identifier or a string literal. After <b>SET ROLE</b>, permissions checking for SQL commands is carried out as though the named role were the one that had logged in originally. Note that <b>SET ROLE</b> and <b>SET SESSION AUTHORIZATION</b> are exceptions; permissions checks for those continue to use the current session user and the initial session user (the authenticated user), respectively.</p>
<p>The current session user must have the SET option for the specified <i>role_name</i>, either directly or indirectly via a chain of memberships with the SET option. (If the session user is a superuser, any role can be selected.)</p>
<p>The SESSION and LOCAL modifiers act the same as for the regular <b>SET</b> command.</p>
<p>SET ROLE NONE sets the current user identifier to the current session user identifier, as returned by <b>session_user</b>. RESET ROLE sets the current user identifier to the connection-time setting specified by the command-line options, <b>ALTER ROLE</b>, or <b>ALTER DATABASE</b>, if any such settings exist. Otherwise, RESET ROLE sets the current user identifier to the current session user identifier. These forms can be executed by any user.</p> <h2>NOTES</h2>
<p>Using this command, it is possible to either add privileges or restrict one's privileges. If the session user role has been granted memberships WITH INHERIT TRUE, it automatically has all the privileges of every such role. In this case, <b>SET ROLE</b> effectively drops all the privileges except for those which the target role directly possesses or inherits. On the other hand, if the session user role has been granted memberships WITH INHERIT FALSE, the privileges of the granted roles can't be accessed by default. However, if the role was granted WITH SET TRUE, the session user can use <b>SET ROLE</b> to drop the privileges assigned directly to the session user and instead acquire the privileges available to the named role. If the role was granted WITH INHERIT FALSE, SET FALSE then the privileges of that role cannot be exercised either with or without SET ROLE.</p>
<p><b>SET ROLE</b> has effects comparable to <b>SET SESSION AUTHORIZATION</b>, but the privilege checks involved are quite different. Also, <b>SET SESSION AUTHORIZATION</b> determines which roles are allowable for later <b>SET ROLE</b> commands, whereas changing roles with <b>SET ROLE</b> does not change the set of roles allowed to a later <b>SET ROLE</b>.</p>
<p><b>SET ROLE</b> does not process session variables as specified by the role's <b>ALTER ROLE</b> settings; this only happens during login.</p>
<p><b>SET ROLE</b> cannot be used within a SECURITY DEFINER function.</p> <h2>EXAMPLES</h2> <pre>SELECT SESSION_USER, CURRENT_USER;
 session_user | current_user
--------------+--------------
 peter        | peter
SET ROLE 'paul';
SELECT SESSION_USER, CURRENT_USER;
 session_user | current_user
--------------+--------------
 peter        | paul</pre> <h2>COMPATIBILITY</h2>
<p>PostgreSQL allows identifier syntax (&quot;<i>rolename</i>&quot;), while the SQL standard requires the role name to be written as a string literal. SQL does not allow this command during a transaction; PostgreSQL does not make this restriction because there is no reason to. The SESSION and LOCAL modifiers are a PostgreSQL extension, as is the RESET syntax.</p> <h2>SEE ALSO</h2>
<p>SET SESSION AUTHORIZATION (<b><a href="/docs/linux/man/7-set_session_authorization/">SET_SESSION_AUTHORIZATION</a></b>(7))</p>
