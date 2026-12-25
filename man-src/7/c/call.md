---
title: "CALL(7)"
name: "call"
section: "7"
letter: "c"
url: "/docs/linux/man/7-call/"
description: "call – invoke a procedure"
---

<p>CALL – invoke a procedure</p> <h2>SYNOPSIS</h2>
<pre><code>CALL name ( [ argument ] [, ...] )</code></pre><h2>DESCRIPTION</h2>
<p><b>CALL</b> executes a procedure.</p>
<p>If the procedure has any output parameters, then a result row will be returned, containing the values of those parameters.</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name (optionally schema-qualified) of the procedure.</p>
<p><i>argument</i></p>
<p>An argument expression for the procedure call.</p><p>Arguments can include parameter names, using the syntax <i>name</i> =&gt; <i>value</i>. This works the same as in ordinary function calls; see Section 4.3 for details.</p>
<p>Arguments must be supplied for all procedure parameters that lack defaults, including OUT parameters. However, arguments matching OUT parameters are not evaluated, so it's customary to just write NULL for them. (Writing something else for an OUT parameter might cause compatibility problems with future PostgreSQL versions.)</p> <h2>NOTES</h2>
<p>The user must have EXECUTE privilege on the procedure in order to be allowed to invoke it.</p>
<p>To call a function (not a procedure), use <b>SELECT</b> instead.</p>
<p>If <b>CALL</b> is executed in a transaction block, then the called procedure cannot execute transaction control statements. Transaction control statements are only allowed if <b>CALL</b> is executed in its own transaction.</p>
<p>PL/pgSQL handles output parameters in <b>CALL</b> commands differently; see Section 41.6.3.</p> <h2>EXAMPLES</h2> <pre>CALL do_db_maintenance();</pre> <h2>COMPATIBILITY</h2>
<p><b>CALL</b> conforms to the SQL standard, except for the handling of output parameters. The standard says that users should write variables to receive the values of output parameters.</p> <h2>SEE ALSO</h2>
<p>CREATE PROCEDURE (<b><a href="/docs/linux/man/7-create_procedure/">CREATE_PROCEDURE</a></b>(7))</p>
