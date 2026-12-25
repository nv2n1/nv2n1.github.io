---
title: "drop_owned(7)"
name: "drop_owned"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_owned/"
description: "drop_owned – remove database objects owned by a database role"
---

<p>DROP_OWNED – remove database objects owned by a database role</p> <h2>SYNOPSIS</h2>
<pre><code>DROP OWNED BY { name | CURRENT_ROLE | CURRENT_USER | SESSION_USER } [, ...] [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP OWNED</b> drops all the objects within the current database that are owned by one of the specified roles. Any privileges granted to the given roles on objects in the current database or on shared objects (databases, tablespaces, configuration parameters) will also be revoked.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of a role whose objects will be dropped, and whose privileges will be revoked.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the affected objects, and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the objects owned by a role if any other database objects depend on one of the affected objects. This is the default.</p> <h2>NOTES</h2>
<p><b>DROP OWNED</b> is often used to prepare for the removal of one or more roles. Because <b>DROP OWNED</b> only affects the objects in the current database, it is usually necessary to execute this command in each database that contains objects owned by a role that is to be removed.</p>
<p>Using the CASCADE option might make the command recurse to objects owned by other users.</p>
<p>The <b>REASSIGN OWNED</b> command is an alternative that reassigns the ownership of all the database objects owned by one or more roles. However, <b>REASSIGN OWNED</b> does not deal with privileges for other objects.</p>
<p>Databases and tablespaces owned by the role(s) will not be removed.</p>
<p>See Section 21.4 for more discussion.</p> <h2>COMPATIBILITY</h2>
<p>The <b>DROP OWNED</b> command is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>REASSIGN OWNED (<b><a href="/docs/linux/man/7-reassign_owned/">REASSIGN_OWNED</a></b>(7)), DROP ROLE (<b><a href="/docs/linux/man/7-drop_role/">DROP_ROLE</a></b>(7))</p>
