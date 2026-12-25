---
title: "alter_conversion(7)"
name: "alter_conversion"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_conversion/"
description: "alter_conversion – change the definition of a conversion"
---

<p>ALTER_CONVERSION – change the definition of a conversion</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER CONVERSION name RENAME TO new_name
ALTER CONVERSION name OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER CONVERSION name SET SCHEMA new_schema</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER CONVERSION</b> changes the definition of a conversion.</p>
<p>You must own the conversion to use <b>ALTER CONVERSION</b>. To alter the owner, you must be able to SET ROLE to the new owning role, and that role must have CREATE privilege on the conversion's schema. (These restrictions enforce that altering the owner doesn't do anything you couldn't do by dropping and recreating the conversion. However, a superuser can alter ownership of any conversion anyway.)</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing conversion.</p>
<p><i>new_name</i></p>
<p>The new name of the conversion.</p>
<p><i>new_owner</i></p>
<p>The new owner of the conversion.</p>
<p><i>new_schema</i></p>
<p>The new schema for the conversion.</p> <h2>EXAMPLES</h2>
<p>To rename the conversion iso_8859_1_to_utf8 to latin1_to_unicode:</p>
 <pre>ALTER CONVERSION iso_8859_1_to_utf8 RENAME TO latin1_to_unicode;</pre> <p>To change the owner of the conversion iso_8859_1_to_utf8 to joe:</p>
 <pre>ALTER CONVERSION iso_8859_1_to_utf8 OWNER TO joe;</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>ALTER CONVERSION</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE CONVERSION (<b><a href="/docs/linux/man/7-create_conversion/">CREATE_CONVERSION</a></b>(7)), DROP CONVERSION (<b><a href="/docs/linux/man/7-drop_conversion/">DROP_CONVERSION</a></b>(7))</p>
