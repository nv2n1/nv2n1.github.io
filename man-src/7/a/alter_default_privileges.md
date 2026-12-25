---
title: "alter_default_privileges(7)"
name: "alter_default_privileges"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_default_privileges/"
description: "alter_default_privileges – define default access privileges"
---

<p>ALTER_DEFAULT_PRIVILEGES – define default access privileges</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER DEFAULT PRIVILEGES
    [ FOR { ROLE | USER } target_role [, ...] ]
    [ IN SCHEMA schema_name [, ...] ]
    abbreviated_grant_or_revoke
where abbreviated_grant_or_revoke is one of:
GRANT { { SELECT | INSERT | UPDATE | DELETE | TRUNCATE | REFERENCES | TRIGGER | MAINTAIN }
    [, ...] | ALL [ PRIVILEGES ] }
    ON TABLES
    TO { [ GROUP ] role_name | PUBLIC } [, ...] [ WITH GRANT OPTION ]
GRANT { { USAGE | SELECT | UPDATE }
    [, ...] | ALL [ PRIVILEGES ] }
    ON SEQUENCES
    TO { [ GROUP ] role_name | PUBLIC } [, ...] [ WITH GRANT OPTION ]
GRANT { EXECUTE | ALL [ PRIVILEGES ] }
    ON { FUNCTIONS | ROUTINES }
    TO { [ GROUP ] role_name | PUBLIC } [, ...] [ WITH GRANT OPTION ]
GRANT { USAGE | ALL [ PRIVILEGES ] }
    ON TYPES
    TO { [ GROUP ] role_name | PUBLIC } [, ...] [ WITH GRANT OPTION ]
GRANT { { USAGE | CREATE }
    [, ...] | ALL [ PRIVILEGES ] }
    ON SCHEMAS
    TO { [ GROUP ] role_name | PUBLIC } [, ...] [ WITH GRANT OPTION ]
GRANT { { SELECT | UPDATE }
    [, ...] | ALL [ PRIVILEGES ] }
    ON LARGE OBJECTS
    TO { [ GROUP ] role_name | PUBLIC } [, ...] [ WITH GRANT OPTION ]
REVOKE [ GRANT OPTION FOR ]
    { { SELECT | INSERT | UPDATE | DELETE | TRUNCATE | REFERENCES | TRIGGER | MAINTAIN }
    [, ...] | ALL [ PRIVILEGES ] }
    ON TABLES
    FROM { [ GROUP ] role_name | PUBLIC } [, ...]
    [ CASCADE | RESTRICT ]
REVOKE [ GRANT OPTION FOR ]
    { { USAGE | SELECT | UPDATE }
    [, ...] | ALL [ PRIVILEGES ] }
    ON SEQUENCES
    FROM { [ GROUP ] role_name | PUBLIC } [, ...]
    [ CASCADE | RESTRICT ]
REVOKE [ GRANT OPTION FOR ]
    { EXECUTE | ALL [ PRIVILEGES ] }
    ON { FUNCTIONS | ROUTINES }
    FROM { [ GROUP ] role_name | PUBLIC } [, ...]
    [ CASCADE | RESTRICT ]
REVOKE [ GRANT OPTION FOR ]
    { USAGE | ALL [ PRIVILEGES ] }
    ON TYPES
    FROM { [ GROUP ] role_name | PUBLIC } [, ...]
    [ CASCADE | RESTRICT ]
REVOKE [ GRANT OPTION FOR ]
    { { USAGE | CREATE }
    [, ...] | ALL [ PRIVILEGES ] }
    ON SCHEMAS
    FROM { [ GROUP ] role_name | PUBLIC } [, ...]
    [ CASCADE | RESTRICT ]
REVOKE [ GRANT OPTION FOR ]
    { { SELECT | UPDATE }
    [, ...] | ALL [ PRIVILEGES ] }
    ON LARGE OBJECTS
    FROM { [ GROUP ] role_name | PUBLIC } [, ...]
    [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER DEFAULT PRIVILEGES</b> allows you to set the privileges that will be applied to objects created in the future. (It does not affect privileges assigned to already-existing objects.) Privileges can be set globally (i.e., for all objects created in the current database), or just for objects created in specified schemas.</p>
<p>While you can change your own default privileges and the defaults of roles that you are a member of, at object creation time, new object permissions are only affected by the default privileges of the current role, and are not inherited from any roles in which the current role is a member.</p>
<p>As explained in Section 5.8, the default privileges for any object type normally grant all grantable permissions to the object owner, and may grant some privileges to PUBLIC as well. However, this behavior can be changed by altering the global default privileges with <b>ALTER DEFAULT PRIVILEGES</b>.</p>
<p>Currently, only the privileges for schemas, tables (including views and foreign tables), sequences, functions, types (including domains), and large objects can be altered. For this command, functions include aggregates and procedures. The words FUNCTIONS and ROUTINES are equivalent in this command. (ROUTINES is preferred going forward as the standard term for functions and procedures taken together. In earlier PostgreSQL releases, only the word FUNCTIONS was allowed. It is not possible to set default privileges for functions and procedures separately.)</p>
<p>Default privileges that are specified per-schema are added to whatever the global default privileges are for the particular object type. This means you cannot revoke privileges per-schema if they are granted globally (either by default, or according to a previous <b>ALTER DEFAULT PRIVILEGES</b> command that did not specify a schema). Per-schema REVOKE is only useful to reverse the effects of a previous per-schema GRANT.</p> <h3>Parameters</h3>
<p><i>target_role</i></p>
<p>Change default privileges for objects created by the <i>target_role</i>, or the current role if unspecified.</p>
<p><i>schema_name</i></p>
<p>The name of an existing schema. If specified, the default privileges are altered for objects later created in that schema. If IN SCHEMA is omitted, the global default privileges are altered. IN SCHEMA is not allowed when setting privileges for schemas and large objects, since schemas can't be nested and large objects don't belong to a schema.</p>
<p><i>role_name</i></p>
<p>The name of an existing role to grant or revoke privileges for. This parameter, and all the other parameters in <i>abbreviated_grant_or_revoke</i>, act as described under <b><a href="/docs/linux/man/7-grant/">GRANT</a></b>(7) or <b><a href="/docs/linux/man/7-revoke/">REVOKE</a></b>(7), except that one is setting permissions for a whole class of objects rather than specific named objects.</p> <h2>NOTES</h2>
<p>Use <b><a href="/docs/linux/man/1-psql/">psql</a></b>(1)'s <b>\ddp</b> command to obtain information about existing assignments of default privileges. The meaning of the privilege display is the same as explained for <b>\dp</b> in Section 5.8.</p>
<p>If you wish to drop a role for which the default privileges have been altered, it is necessary to reverse the changes in its default privileges or use <b>DROP OWNED BY</b> to get rid of the default privileges entry for the role.</p> <h2>EXAMPLES</h2>
<p>Grant SELECT privilege to everyone for all tables (and views) you subsequently create in schema myschema, and allow role webuser to INSERT into them too:</p>
 <pre>ALTER DEFAULT PRIVILEGES IN SCHEMA myschema GRANT SELECT ON TABLES TO PUBLIC;
ALTER DEFAULT PRIVILEGES IN SCHEMA myschema GRANT INSERT ON TABLES TO webuser;</pre> <p>Undo the above, so that subsequently-created tables won't have any more permissions than normal:</p>
 <pre>ALTER DEFAULT PRIVILEGES IN SCHEMA myschema REVOKE SELECT ON TABLES FROM PUBLIC;
ALTER DEFAULT PRIVILEGES IN SCHEMA myschema REVOKE INSERT ON TABLES FROM webuser;</pre> <p>Remove the public EXECUTE permission that is normally granted on functions, for all functions subsequently created by role admin:</p>
 <pre>ALTER DEFAULT PRIVILEGES FOR ROLE admin REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;</pre> <p>Note however that you <i>cannot</i> accomplish that effect with a command limited to a single schema. This command has no effect, unless it is undoing a matching GRANT:</p>
 <pre>ALTER DEFAULT PRIVILEGES IN SCHEMA public REVOKE EXECUTE ON FUNCTIONS FROM PUBLIC;</pre> <p>That's because per-schema default privileges can only add privileges to the global setting, not remove privileges granted by it.</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>ALTER DEFAULT PRIVILEGES</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-grant/">GRANT</a></b>(7), <b><a href="/docs/linux/man/7-revoke/">REVOKE</a></b>(7)</p>
