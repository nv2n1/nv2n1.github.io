---
title: "drop_aggregate(7)"
name: "drop_aggregate"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_aggregate/"
description: "drop_aggregate – remove an aggregate function"
---

<p>DROP_AGGREGATE – remove an aggregate function</p> <h2>SYNOPSIS</h2>
<pre><code>DROP AGGREGATE [ IF EXISTS ] name ( aggregate_signature ) [, ...] [ CASCADE | RESTRICT ]
where aggregate_signature is:
* |
[ argmode ] [ argname ] argtype [ , ... ] |
[ [ argmode ] [ argname ] argtype [ , ... ] ] ORDER BY [ argmode ] [ argname ] argtype [ , ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP AGGREGATE</b> removes an existing aggregate function. To execute this command the current user must be the owner of the aggregate function.</p> <h2>PARAMETERS</h2>
<p>IF EXISTS</p>
<p>Do not throw an error if the aggregate does not exist. A notice is issued in this case.</p>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of an existing aggregate function.</p>
<p><i>argmode</i></p>
<p>The mode of an argument: IN or VARIADIC. If omitted, the default is IN.</p>
<p><i>argname</i></p>
<p>The name of an argument. Note that <b>DROP AGGREGATE</b> does not actually pay any attention to argument names, since only the argument data types are needed to determine the aggregate function's identity.</p>
<p><i>argtype</i></p>
<p>An input data type on which the aggregate function operates. To reference a zero-argument aggregate function, write * in place of the list of argument specifications. To reference an ordered-set aggregate function, write ORDER BY between the direct and aggregated argument specifications.</p>
<p>CASCADE</p>
<p>Automatically drop objects that depend on the aggregate function (such as views using it), and in turn all objects that depend on those objects (see Section 5.15).</p>
<p>RESTRICT</p>
<p>Refuse to drop the aggregate function if any objects depend on it. This is the default.</p> <h2>NOTES</h2>
<p>Alternative syntaxes for referencing ordered-set aggregates are described under ALTER AGGREGATE (<b><a href="/docs/linux/man/7-alter_aggregate/">ALTER_AGGREGATE</a></b>(7)).</p> <h2>EXAMPLES</h2>
<p>To remove the aggregate function myavg for type integer:</p>
 <pre>DROP AGGREGATE myavg(integer);</pre> <p>To remove the hypothetical-set aggregate function myrank, which takes an arbitrary list of ordering columns and a matching list of direct arguments:</p>
 <pre>DROP AGGREGATE myrank(VARIADIC &quot;any&quot; ORDER BY VARIADIC &quot;any&quot;);</pre> <p>To remove multiple aggregate functions in one command:</p>
 <pre>DROP AGGREGATE myavg(integer), myavg(bigint);</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>DROP AGGREGATE</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>ALTER AGGREGATE (<b><a href="/docs/linux/man/7-alter_aggregate/">ALTER_AGGREGATE</a></b>(7)), CREATE AGGREGATE (<b><a href="/docs/linux/man/7-create_aggregate/">CREATE_AGGREGATE</a></b>(7))</p>
