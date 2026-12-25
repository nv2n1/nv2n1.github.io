---
title: "alter_collation(7)"
name: "alter_collation"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_collation/"
description: "alter_collation – change the definition of a collation"
---

<p>ALTER_COLLATION – change the definition of a collation</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER COLLATION name REFRESH VERSION
ALTER COLLATION name RENAME TO new_name
ALTER COLLATION name OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER COLLATION name SET SCHEMA new_schema</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER COLLATION</b> changes the definition of a collation.</p>
<p>You must own the collation to use <b>ALTER COLLATION</b>. To alter the owner, you must be able to SET ROLE to the new owning role, and that role must have CREATE privilege on the collation's schema. (These restrictions enforce that altering the owner doesn't do anything you couldn't do by dropping and recreating the collation. However, a superuser can alter ownership of any collation anyway.)</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing collation.</p>
<p><i>new_name</i></p>
<p>The new name of the collation.</p>
<p><i>new_owner</i></p>
<p>The new owner of the collation.</p>
<p><i>new_schema</i></p>
<p>The new schema for the collation.</p>
<p>REFRESH VERSION</p>
<p>Update the collation's version. See Notes below.</p> <h2>NOTES</h2>
<p>When a collation object is created, the provider-specific version of the collation is recorded in the system catalog. When the collation is used, the current version is checked against the recorded version, and a warning is issued when there is a mismatch, for example:</p>
 <pre>WARNING:  collation &quot;xx-x-icu&quot; has version mismatch
DETAIL:  The collation in the database was created using version 1.2.3.4, but the operating system provides version 2.3.4.5.
HINT:  Rebuild all objects affected by this collation and run ALTER COLLATION pg_catalog.&quot;xx-x-icu&quot; REFRESH VERSION, or build PostgreSQL with the right library version.</pre> <p>A change in collation definitions can lead to corrupt indexes and other problems because the database system relies on stored objects having a certain sort order. Generally, this should be avoided, but it can happen in legitimate circumstances, such as when upgrading the operating system to a new major version or when using <b>pg_upgrade</b> to upgrade to server binaries linked with a newer version of ICU. When this happens, all objects depending on the collation should be rebuilt, for example, using <b>REINDEX</b>. When that is done, the collation version can be refreshed using the command ALTER COLLATION ... REFRESH VERSION. This will update the system catalog to record the current collation version and will make the warning go away. Note that this does not actually check whether all affected objects have been rebuilt correctly.</p>
<p>When using collations provided by libc, version information is recorded on systems using the GNU C library (most Linux systems), FreeBSD and Windows. When using collations provided by ICU, the version information is provided by the ICU library and is available on all platforms.</p>

<p><br/>
<b>Note</b>
</p><p>When using the GNU C library for collations, the C library's version is used as a proxy for the collation version. Many Linux distributions change collation definitions only when upgrading the C library, but this approach is imperfect as maintainers are free to back-port newer collation definitions to older C library releases.</p>
<p>When using Windows for collations, version information is only available for collations defined with BCP 47 language tags such as en-US.</p>
 <p>For the database default collation, there is an analogous command ALTER DATABASE ... REFRESH COLLATION VERSION.</p>
<p>The following query can be used to identify all collations in the current database that need to be refreshed and the objects that depend on them:</p>
 <pre>SELECT pg_describe_object(refclassid, refobjid, refobjsubid) AS &quot;Collation&quot;,
       pg_describe_object(classid, objid, objsubid) AS &quot;Object&quot;
  FROM pg_depend d JOIN pg_collation c
       ON refclassid = 'pg_collation'::regclass AND refobjid = c.oid
  WHERE c.collversion &lt;&gt; pg_collation_actual_version(c.oid)
  ORDER BY 1, 2;</pre> <h2>EXAMPLES</h2>
<p>To rename the collation de_DE to german:</p>
 <pre>ALTER COLLATION &quot;de_DE&quot; RENAME TO german;</pre> <p>To change the owner of the collation en_US to joe:</p>
 <pre>ALTER COLLATION &quot;en_US&quot; OWNER TO joe;</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>ALTER COLLATION</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE COLLATION (<b><a href="/docs/linux/man/7-create_collation/">CREATE_COLLATION</a></b>(7)), DROP COLLATION (<b><a href="/docs/linux/man/7-drop_collation/">DROP_COLLATION</a></b>(7))</p>
