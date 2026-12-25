---
title: "alter_aggregate(7)"
name: "alter_aggregate"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_aggregate/"
description: "alter_aggregate – change the definition of an aggregate function"
---

<p>ALTER_AGGREGATE – change the definition of an aggregate function</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER AGGREGATE name ( aggregate_signature ) RENAME TO new_name
ALTER AGGREGATE name ( aggregate_signature )
                OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER AGGREGATE name ( aggregate_signature ) SET SCHEMA new_schema
where aggregate_signature is:
* |
[ argmode ] [ argname ] argtype [ , ... ] |
[ [ argmode ] [ argname ] argtype [ , ... ] ] ORDER BY [ argmode ] [ argname ] argtype [ , ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER AGGREGATE</b> changes the definition of an aggregate function.</p>
<p>You must own the aggregate function to use <b>ALTER AGGREGATE</b>. To change the schema of an aggregate function, you must also have CREATE privilege on the new schema. To alter the owner, you must be able to SET ROLE to the new owning role, and that role must have CREATE privilege on the aggregate function's schema. (These restrictions enforce that altering the owner doesn't do anything you couldn't do by dropping and recreating the aggregate function. However, a superuser can alter ownership of any aggregate function anyway.)</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing aggregate function.</p>
<p><i>argmode</i></p>
<p>The mode of an argument: IN or VARIADIC. If omitted, the default is IN.</p>
<p><i>argname</i></p>
<p>The name of an argument. Note that <b>ALTER AGGREGATE</b> does not actually pay any attention to argument names, since only the argument data types are needed to determine the aggregate function's identity.</p>
<p><i>argtype</i></p>
<p>An input data type on which the aggregate function operates. To reference a zero-argument aggregate function, write * in place of the list of argument specifications. To reference an ordered-set aggregate function, write ORDER BY between the direct and aggregated argument specifications.</p>
<p><i>new_name</i></p>
<p>The new name of the aggregate function.</p>
<p><i>new_owner</i></p>
<p>The new owner of the aggregate function.</p>
<p><i>new_schema</i></p>
<p>The new schema for the aggregate function.</p> <h2>NOTES</h2>
<p>The recommended syntax for referencing an ordered-set aggregate is to write ORDER BY between the direct and aggregated argument specifications, in the same style as in <b>CREATE AGGREGATE</b>. However, it will also work to omit ORDER BY and just run the direct and aggregated argument specifications into a single list. In this abbreviated form, if VARIADIC &quot;any&quot; was used in both the direct and aggregated argument lists, write VARIADIC &quot;any&quot; only once.</p> <h2>EXAMPLES</h2>
<p>To rename the aggregate function myavg for type integer to my_average:</p>
 <pre>ALTER AGGREGATE myavg(integer) RENAME TO my_average;</pre> <p>To change the owner of the aggregate function myavg for type integer to joe:</p>
 <pre>ALTER AGGREGATE myavg(integer) OWNER TO joe;</pre> <p>To move the ordered-set aggregate mypercentile with direct argument of type float8 and aggregated argument of type integer into schema myschema:</p>
 <pre>ALTER AGGREGATE mypercentile(float8 ORDER BY integer) SET SCHEMA myschema;</pre> <p>This will work too:</p>
 <pre>ALTER AGGREGATE mypercentile(float8, integer) SET SCHEMA myschema;</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>ALTER AGGREGATE</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE AGGREGATE (<b><a href="/docs/linux/man/7-create_aggregate/">CREATE_AGGREGATE</a></b>(7)), DROP AGGREGATE (<b><a href="/docs/linux/man/7-drop_aggregate/">DROP_AGGREGATE</a></b>(7))</p>
