---
title: "alter_role(7)"
name: "alter_role"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_role/"
description: "alter_role – change a database role"
---

<p>ALTER_ROLE – change a database role</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER ROLE role_specification [ WITH ] option [ ... ]
where option can be:
      SUPERUSER | NOSUPERUSER
    | CREATEDB | NOCREATEDB
    | CREATEROLE | NOCREATEROLE
    | INHERIT | NOINHERIT
    | LOGIN | NOLOGIN
    | REPLICATION | NOREPLICATION
    | BYPASSRLS | NOBYPASSRLS
    | CONNECTION LIMIT connlimit
    | [ ENCRYPTED ] PASSWORD 'password' | PASSWORD NULL
    | VALID UNTIL 'timestamp'
ALTER ROLE name RENAME TO new_name
ALTER ROLE { role_specification | ALL } [ IN DATABASE database_name ] SET configuration_parameter { TO | = } { value | DEFAULT }
ALTER ROLE { role_specification | ALL } [ IN DATABASE database_name ] SET configuration_parameter FROM CURRENT
ALTER ROLE { role_specification | ALL } [ IN DATABASE database_name ] RESET configuration_parameter
ALTER ROLE { role_specification | ALL } [ IN DATABASE database_name ] RESET ALL
where role_specification can be:
    role_name
  | CURRENT_ROLE
  | CURRENT_USER
  | SESSION_USER</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER ROLE</b> changes the attributes of a PostgreSQL role.</p>
<p>The first variant of this command listed in the synopsis can change many of the role attributes that can be specified in <b>CREATE ROLE</b>. (All the possible attributes are covered, except that there are no options for adding or removing memberships; use <b>GRANT</b> and <b>REVOKE</b> for that.) Attributes not mentioned in the command retain their previous settings. Database superusers can change any of these settings for any role, except for changing the SUPERUSER property for the bootstrap superuser. Non-superuser roles having CREATEROLE privilege can change most of these properties, but only for non-superuser and non-replication roles for which they have been granted ADMIN OPTION. Non-superusers cannot change the SUPERUSER property and can change the CREATEDB, REPLICATION, and BYPASSRLS properties only if they possess the corresponding property themselves. Ordinary roles can only change their own password.</p>
<p>The second variant changes the name of the role. Database superusers can rename any role. Roles having CREATEROLE privilege can rename non-superuser roles for which they have been granted ADMIN OPTION. The current session user cannot be renamed. (Connect as a different user if you need to do that.) Because MD5-encrypted passwords use the role name as cryptographic salt, renaming a role clears its password if the password is MD5-encrypted.</p>
<p>The remaining variants change a role's session default for a configuration variable, either for all databases or, when the IN DATABASE clause is specified, only for sessions in the named database. If ALL is specified instead of a role name, this changes the setting for all roles. Using ALL with IN DATABASE is effectively the same as using the command ALTER DATABASE ... SET ....</p>
<p>Whenever the role subsequently starts a new session, the specified value becomes the session default, overriding whatever setting is present in postgresql.conf or has been received from the <b>postgres</b> command line. This only happens at login time; executing <b>SET ROLE</b> or <b>SET SESSION AUTHORIZATION</b> does not cause new configuration values to be set. Settings set for all databases are overridden by database-specific settings attached to a role. Settings for specific databases or specific roles override settings for all roles.</p>
<p>Superusers can change anyone's session defaults. Roles having CREATEROLE privilege can change defaults for non-superuser roles for which they have been granted ADMIN OPTION. Ordinary roles can only set defaults for themselves. Certain configuration variables cannot be set this way, or can only be set if a superuser issues the command. Only superusers can change a setting for all roles in all databases.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of the role whose attributes are to be altered.</p>
<p>CURRENT_ROLE <br/> CURRENT_USER</p>
<p>Alter the current user instead of an explicitly identified role.</p>
<p>SESSION_USER</p>
<p>Alter the current session user instead of an explicitly identified role.</p>
<p>SUPERUSER <br/> NOSUPERUSER <br/> CREATEDB <br/> NOCREATEDB <br/> CREATEROLE <br/> NOCREATEROLE <br/> INHERIT <br/> NOINHERIT <br/> LOGIN <br/> NOLOGIN <br/> REPLICATION <br/> NOREPLICATION <br/> BYPASSRLS <br/> NOBYPASSRLS <br/> CONNECTION LIMIT <i>connlimit</i> <br/> [ ENCRYPTED ] PASSWORD '<i>password</i>' <br/> PASSWORD NULL <br/> VALID UNTIL '<i>timestamp</i>'</p>
<p>These clauses alter attributes originally set by <b>CREATE ROLE</b>. For more information, see the <b>CREATE ROLE</b> reference page.</p>
<p><i>new_name</i></p>
<p>The new name of the role.</p>
<p><i>database_name</i></p>
<p>The name of the database the configuration variable should be set in.</p>
<p><i>configuration_parameter</i> <br/> <i>value</i></p>
<p>Set this role's session default for the specified configuration parameter to the given value. If <i>value</i> is DEFAULT or, equivalently, RESET is used, the role-specific variable setting is removed, so the role will inherit the system-wide default setting in new sessions. Use RESET ALL to clear all role-specific settings. SET FROM CURRENT saves the session's current value of the parameter as the role-specific value. If IN DATABASE is specified, the configuration parameter is set or removed for the given role and database only.</p><p>Role-specific variable settings take effect only at login; <b>SET ROLE</b> and <b>SET SESSION AUTHORIZATION</b> do not process role-specific variable settings.</p>
<p>See <b><a href="/docs/linux/man/7-set/">SET</a></b>(7) and Chapter 19 for more information about allowed parameter names and values.</p> <h2>NOTES</h2>
<p>Use <b>CREATE ROLE</b> to add new roles, and <b>DROP ROLE</b> to remove a role.</p>
<p><b>ALTER ROLE</b> cannot change a role's memberships. Use <b>GRANT</b> and <b>REVOKE</b> to do that.</p>
<p>Caution must be exercised when specifying an unencrypted password with this command. The password will be transmitted to the server in cleartext, and it might also be logged in the client's command history or the server log. <b><a href="/docs/linux/man/1-psql/">psql</a></b>(1) contains a command <b>\password</b> that can be used to change a role's password without exposing the cleartext password.</p>
<p>It is also possible to tie a session default to a specific database rather than to a role; see ALTER DATABASE (<b><a href="/docs/linux/man/7-alter_database/">ALTER_DATABASE</a></b>(7)). If there is a conflict, database-role-specific settings override role-specific ones, which in turn override database-specific ones.</p> <h2>EXAMPLES</h2>
<p>Change a role's password:</p>
 <pre>ALTER ROLE davide WITH PASSWORD 'hu8jmn3';</pre> <p>Remove a role's password:</p>
 <pre>ALTER ROLE davide WITH PASSWORD NULL;</pre> <p>Change a password expiration date, specifying that the password should expire at midday on 4th May 2015 using the time zone which is one hour ahead of UTC:</p>
 <pre>ALTER ROLE chris VALID UNTIL 'May 4 12:00:00 2015 +1';</pre> <p>Make a password valid forever:</p>
 <pre>ALTER ROLE fred VALID UNTIL 'infinity';</pre> <p>Give a role the ability to manage other roles and create new databases:</p>
 <pre>ALTER ROLE miriam CREATEROLE CREATEDB;</pre> <p>Give a role a non-default setting of the maintenance_work_mem parameter:</p>
 <pre>ALTER ROLE worker_bee SET maintenance_work_mem = 100000;</pre> <p>Give a role a non-default, database-specific setting of the client_min_messages parameter:</p>
 <pre>ALTER ROLE fred IN DATABASE devel SET client_min_messages = DEBUG;</pre> <h2>COMPATIBILITY</h2>
<p>The <b>ALTER ROLE</b> statement is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>CREATE ROLE (<b><a href="/docs/linux/man/7-create_role/">CREATE_ROLE</a></b>(7)), DROP ROLE (<b><a href="/docs/linux/man/7-drop_role/">DROP_ROLE</a></b>(7)), ALTER DATABASE (<b><a href="/docs/linux/man/7-alter_database/">ALTER_DATABASE</a></b>(7)), <b><a href="/docs/linux/man/7-set/">SET</a></b>(7)</p>
