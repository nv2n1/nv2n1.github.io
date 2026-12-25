---
title: "ALTER_ROUTINE(7)"
name: "alter_routine"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_routine/"
description: "alter_routine – change the definition of a routine"
---

<p>ALTER_ROUTINE – change the definition of a routine</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER ROUTINE name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ]
    action [ ... ] [ RESTRICT ]
ALTER ROUTINE name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ]
    RENAME TO new_name
ALTER ROUTINE name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ]
    OWNER TO { new_owner | CURRENT_ROLE | CURRENT_USER | SESSION_USER }
ALTER ROUTINE name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ]
    SET SCHEMA new_schema
ALTER ROUTINE name [ ( [ [ argmode ] [ argname ] argtype [, ...] ] ) ]
    [ NO ] DEPENDS ON EXTENSION extension_name
where action is one of:
    IMMUTABLE | STABLE | VOLATILE
    [ NOT ] LEAKPROOF
    [ EXTERNAL ] SECURITY INVOKER | [ EXTERNAL ] SECURITY DEFINER
    PARALLEL { UNSAFE | RESTRICTED | SAFE }
    COST execution_cost
    ROWS result_rows
    SET configuration_parameter { TO | = } { value | DEFAULT }
    SET configuration_parameter FROM CURRENT
    RESET configuration_parameter
    RESET ALL</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER ROUTINE</b> changes the definition of a routine, which can be an aggregate function, a normal function, or a procedure. See under ALTER AGGREGATE (<b><a href="/docs/linux/man/7-alter_aggregate/">ALTER_AGGREGATE</a></b>(7)), ALTER FUNCTION (<b><a href="/docs/linux/man/7-alter_function/">ALTER_FUNCTION</a></b>(7)), and ALTER PROCEDURE (<b><a href="/docs/linux/man/7-alter_procedure/">ALTER_PROCEDURE</a></b>(7)) for the description of the parameters, more examples, and further details.</p> <h2>EXAMPLES</h2>
<p>To rename the routine foo for type integer to foobar:</p>
 <pre>ALTER ROUTINE foo(integer) RENAME TO foobar;</pre> <p>This command will work independent of whether foo is an aggregate, function, or procedure.</p> <h2>COMPATIBILITY</h2>
<p>This statement is partially compatible with the <b>ALTER ROUTINE</b> statement in the SQL standard. See under ALTER FUNCTION (<b><a href="/docs/linux/man/7-alter_function/">ALTER_FUNCTION</a></b>(7)) and ALTER PROCEDURE (<b><a href="/docs/linux/man/7-alter_procedure/">ALTER_PROCEDURE</a></b>(7)) for more details. Allowing routine names to refer to aggregate functions is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>ALTER AGGREGATE (<b><a href="/docs/linux/man/7-alter_aggregate/">ALTER_AGGREGATE</a></b>(7)), ALTER FUNCTION (<b><a href="/docs/linux/man/7-alter_function/">ALTER_FUNCTION</a></b>(7)), ALTER PROCEDURE (<b><a href="/docs/linux/man/7-alter_procedure/">ALTER_PROCEDURE</a></b>(7)), DROP ROUTINE (<b><a href="/docs/linux/man/7-drop_routine/">DROP_ROUTINE</a></b>(7))</p>
<p>Note that there is no CREATE ROUTINE command.</p>
