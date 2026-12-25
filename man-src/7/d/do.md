---
title: "do(7)"
name: "do"
section: "7"
letter: "d"
url: "/docs/linux/man/7-do/"
description: "do – execute an anonymous code block"
---

<p>DO – execute an anonymous code block</p> <h2>SYNOPSIS</h2>
<pre><code>DO [ LANGUAGE lang_name ] code</code></pre><h2>DESCRIPTION</h2>
<p><b>DO</b> executes an anonymous code block, or in other words a transient anonymous function in a procedural language.</p>
<p>The code block is treated as though it were the body of a function with no parameters, returning void. It is parsed and executed a single time.</p>
<p>The optional LANGUAGE clause can be written either before or after the code block.</p> <h2>PARAMETERS</h2>
<p><i>code</i></p>
<p>The procedural language code to be executed. This must be specified as a string literal, just as in <b>CREATE FUNCTION</b>. Use of a dollar-quoted literal is recommended.</p>
<p><i>lang_name</i></p>
<p>The name of the procedural language the code is written in. If omitted, the default is plpgsql.</p> <h2>NOTES</h2>
<p>The procedural language to be used must already have been installed into the current database by means of <b>CREATE EXTENSION</b>. plpgsql is installed by default, but other languages are not.</p>
<p>The user must have USAGE privilege for the procedural language, or must be a superuser if the language is untrusted. This is the same privilege requirement as for creating a function in the language.</p>
<p>If <b>DO</b> is executed in a transaction block, then the procedure code cannot execute transaction control statements. Transaction control statements are only allowed if <b>DO</b> is executed in its own transaction.</p> <h2>EXAMPLES</h2>
<p>Grant all privileges on all views in schema public to role webuser:</p>
 <pre>DO $$
DECLARE r record;
BEGIN
    FOR r IN SELECT table_schema, table_name FROM information_schema.tables
             WHERE table_type = 'VIEW' AND table_schema = 'public'
    LOOP
        EXECUTE 'GRANT ALL ON ' || quote_ident(r.table_schema) || '.' || quote_ident(r.table_name) || ' TO webuser';
    END LOOP;
END$$;</pre> <h2>COMPATIBILITY</h2>
<p>There is no <b>DO</b> statement in the SQL standard.</p> <h2>SEE ALSO</h2>
<p>CREATE LANGUAGE (<b><a href="/docs/linux/man/7-create_language/">CREATE_LANGUAGE</a></b>(7))</p>
