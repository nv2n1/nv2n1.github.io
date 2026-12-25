---
title: "DROP_ROUTINE(7)"
name: "drop_routine"
section: "7"
letter: "d"
url: "/docs/linux/man/7-drop_routine/"
description: "drop_routine – remove a routine"
---

<p>DROP_ROUTINE – remove a routine</p> <h2>SYNOPSIS</h2>
<pre><code>DROP ROUTINE [ IF EXISTS ] name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ] [, ...]
    [ CASCADE | RESTRICT ]</code></pre><h2>DESCRIPTION</h2>
<p><b>DROP ROUTINE</b> removes the definition of one or more existing routines. The term “routine” includes aggregate functions, normal functions, and procedures. See under DROP AGGREGATE (<b><a href="/docs/linux/man/7-drop_aggregate/">DROP_AGGREGATE</a></b>(7)), DROP FUNCTION (<b><a href="/docs/linux/man/7-drop_function/">DROP_FUNCTION</a></b>(7)), and DROP PROCEDURE (<b><a href="/docs/linux/man/7-drop_procedure/">DROP_PROCEDURE</a></b>(7)) for the description of the parameters, more examples, and further details.</p> <h2>NOTES</h2>
<p>The lookup rules used by <b>DROP ROUTINE</b> are fundamentally the same as for <b>DROP PROCEDURE</b>; in particular, <b>DROP ROUTINE</b> shares that command's behavior of considering an argument list that has no <i>argmode</i> markers to be possibly using the SQL standard's definition that OUT arguments are included in the list. (<b>DROP AGGREGATE</b> and <b>DROP FUNCTION</b> do not do that.)</p>
<p>In some cases where the same name is shared by routines of different kinds, it is possible for <b>DROP ROUTINE</b> to fail with an ambiguity error when a more specific command (<b>DROP FUNCTION</b>, etc.) would work. Specifying the argument type list more carefully will also resolve such problems.</p>
<p>These lookup rules are also used by other commands that act on existing routines, such as <b>ALTER ROUTINE</b> and <b>COMMENT ON ROUTINE</b>.</p> <h2>EXAMPLES</h2>
<p>To drop the routine foo for type integer:</p>
 <pre>DROP ROUTINE foo(integer);</pre> <p>This command will work independent of whether foo is an aggregate, function, or procedure.</p> <h2>COMPATIBILITY</h2>
<p>This command conforms to the SQL standard, with these PostgreSQL extensions:</p>

<p>•The standard only allows one routine to be dropped per command.</p>

<p>•The IF EXISTS option is an extension.</p>

<p>•The ability to specify argument modes and names is an extension, and the lookup rules differ when modes are given.</p>

<p>•User-definable aggregate functions are an extension.</p> <h2>SEE ALSO</h2>
<p>DROP AGGREGATE (<b><a href="/docs/linux/man/7-drop_aggregate/">DROP_AGGREGATE</a></b>(7)), DROP FUNCTION (<b><a href="/docs/linux/man/7-drop_function/">DROP_FUNCTION</a></b>(7)), DROP PROCEDURE (<b><a href="/docs/linux/man/7-drop_procedure/">DROP_PROCEDURE</a></b>(7)), ALTER ROUTINE (<b><a href="/docs/linux/man/7-alter_routine/">ALTER_ROUTINE</a></b>(7))</p>
<p>Note that there is no CREATE ROUTINE command.</p>
