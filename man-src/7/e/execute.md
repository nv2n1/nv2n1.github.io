---
title: "execute(7)"
name: "execute"
section: "7"
letter: "e"
url: "/docs/linux/man/7-execute/"
description: "execute – execute a prepared statement"
---

<p>EXECUTE – execute a prepared statement</p> <h2>SYNOPSIS</h2>
<pre><code>EXECUTE name [ ( parameter [, ...] ) ]</code></pre><h2>DESCRIPTION</h2>
<p><b>EXECUTE</b> is used to execute a previously prepared statement. Since prepared statements only exist for the duration of a session, the prepared statement must have been created by a <b>PREPARE</b> statement executed earlier in the current session.</p>
<p>If the <b>PREPARE</b> statement that created the statement specified some parameters, a compatible set of parameters must be passed to the <b>EXECUTE</b> statement, or else an error is raised. Note that (unlike functions) prepared statements are not overloaded based on the type or number of their parameters; the name of a prepared statement must be unique within a database session.</p>
<p>For more information on the creation and usage of prepared statements, see <b><a href="/docs/linux/man/7-prepare/">PREPARE</a></b>(7).</p> <h2>PARAMETERS</h2>
<p><i>name</i></p>
<p>The name of the prepared statement to execute.</p>
<p><i>parameter</i></p>
<p>The actual value of a parameter to the prepared statement. This must be an expression yielding a value that is compatible with the data type of this parameter, as was determined when the prepared statement was created.</p> <h2>OUTPUTS</h2>
<p>The command tag returned by <b>EXECUTE</b> is that of the prepared statement, and not EXECUTE.</p> <h2>EXAMPLES</h2>
<p>Examples are given in Examples in the <b><a href="/docs/linux/man/7-prepare/">PREPARE</a></b>(7) documentation.</p> <h2>COMPATIBILITY</h2>
<p>The SQL standard includes an <b>EXECUTE</b> statement, but it is only for use in embedded SQL. This version of the <b>EXECUTE</b> statement also uses a somewhat different syntax.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-deallocate/">DEALLOCATE</a></b>(7), <b><a href="/docs/linux/man/7-prepare/">PREPARE</a></b>(7)</p>
