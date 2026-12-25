---
title: "reassign_owned(7)"
name: "reassign_owned"
section: "7"
letter: "r"
url: "/docs/linux/man/7-reassign_owned/"
description: "reassign_owned – change the ownership of database objects owned by a database role"
---

<p>REASSIGN_OWNED – change the ownership of database objects owned by a database role</p> <h2>SYNOPSIS</h2>
<pre><code>REASSIGN OWNED BY { old_role | CURRENT_ROLE | CURRENT_USER | SESSION_USER } [, ...]
               TO { new_role | CURRENT_ROLE | CURRENT_USER | SESSION_USER }</code></pre><h2>DESCRIPTION</h2>
<p><b>REASSIGN OWNED</b> instructs the system to change the ownership of database objects owned by any of the <i>old_roles</i> to <i>new_role</i>.</p> <h2>PARAMETERS</h2>
<p><i>old_role</i></p>
<p>The name of a role. The ownership of all the objects within the current database, and of all shared objects (databases, tablespaces), owned by this role will be reassigned to <i>new_role</i>.</p>
<p><i>new_role</i></p>
<p>The name of the role that will be made the new owner of the affected objects.</p> <h2>NOTES</h2>
<p><b>REASSIGN OWNED</b> is often used to prepare for the removal of one or more roles. Because <b>REASSIGN OWNED</b> does not affect objects within other databases, it is usually necessary to execute this command in each database that contains objects owned by a role that is to be removed.</p>
<p>You must have every privilege that an individual ALTER ... OWNER TO would require you to have. Unlike ALTER TABLE ... OWNER TO, ALTER TYPE ... OWNER TO, and other relation and type ownership changes, this does not require the target role to have CREATE privilege on the containing schema.</p>
<p>The <b>DROP OWNED</b> command is an alternative that simply drops all the database objects owned by one or more roles.</p>
<p>The <b>REASSIGN OWNED</b> command does not affect any privileges granted to the <i>old_roles</i> on objects that are not owned by them. Likewise, it does not affect default privileges created with <b>ALTER DEFAULT PRIVILEGES</b>. Use <b>DROP OWNED</b> to revoke such privileges.</p>
<p>See Section 21.4 for more discussion.</p> <h2>COMPATIBILITY</h2>
<p>The <b>REASSIGN OWNED</b> command is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>DROP OWNED (<b><a href="/docs/linux/man/7-drop_owned/">DROP_OWNED</a></b>(7)), DROP ROLE (<b><a href="/docs/linux/man/7-drop_role/">DROP_ROLE</a></b>(7)), ALTER DATABASE (<b><a href="/docs/linux/man/7-alter_database/">ALTER_DATABASE</a></b>(7))</p>
