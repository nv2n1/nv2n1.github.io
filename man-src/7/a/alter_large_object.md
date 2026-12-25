---
title: "alter_large_object(7)"
name: "alter_large_object"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_large_object/"
description: "alter_large_object – change the definition of a large object"
---

<p>ALTER_LARGE_OBJECT – change the definition of a large object</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER LARGE OBJECT large_object_oid OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER LARGE OBJECT</b> changes the definition of a large object.</p>
<p>You must own the large object to use <b>ALTER LARGE OBJECT</b>. To alter the owner, you must also be able to SET ROLE to the new owning role. (However, a superuser can alter any large object anyway.) Currently, the only functionality is to assign a new owner, so both restrictions always apply.</p> <h2>PARAMETERS</h2>
<p><i>large_object_oid</i></p>
<p>OID of the large object to be altered</p>
<p><i>new_owner</i></p>
<p>The new owner of the large object</p> <h2>COMPATIBILITY</h2>
<p>There is no <b>ALTER LARGE OBJECT</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>Chapter 33</p>
