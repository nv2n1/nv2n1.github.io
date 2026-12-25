---
title: "create_language(7)"
name: "create_language"
section: "7"
letter: "c"
url: "/docs/linux/man/7-create_language/"
description: "create_language – define a new procedural language"
---

<p>CREATE_LANGUAGE – define a new procedural language</p> <h2>SYNOPSIS</h2>
<pre><code>CREATE [ OR REPLACE ] [ TRUSTED ] [ PROCEDURAL ] LANGUAGE name
    HANDLER call_handler [ INLINE inline_handler ] [ VALIDATOR valfunction ]
CREATE [ OR REPLACE ] [ TRUSTED ] [ PROCEDURAL ] LANGUAGE name</code></pre><h2>DESCRIPTION</h2>
<p><b>CREATE LANGUAGE</b> registers a new procedural language with a PostgreSQL database. Subsequently, functions and procedures can be defined in this new language.</p>
<p><b>CREATE LANGUAGE</b> effectively associates the language name with handler function(s) that are responsible for executing functions written in the language. Refer to Chapter 57 for more information about language handlers.</p>
<p><b>CREATE OR REPLACE LANGUAGE</b> will either create a new language, or replace an existing definition. If the language already exists, its parameters are updated according to the command, but the language's ownership and permissions settings do not change, and any existing functions written in the language are assumed to still be valid.</p>
<p>One must have the PostgreSQL superuser privilege to register a new language or change an existing language's parameters. However, once the language is created it is valid to assign ownership of it to a non-superuser, who may then drop it, change its permissions, rename it, or assign it to a new owner. (Do not, however, assign ownership of the underlying C functions to a non-superuser; that would create a privilege escalation path for that user.)</p>
<p>The form of <b>CREATE LANGUAGE</b> that does not supply any handler function is obsolete. For backwards compatibility with old dump files, it is interpreted as <b>CREATE EXTENSION</b>. That will work if the language has been packaged into an extension of the same name, which is the conventional way to set up procedural languages.</p> <h2>PARAMETERS</h2>
<p>TRUSTED</p>
<p>TRUSTED specifies that the language does not grant access to data that the user would not otherwise have. If this key word is omitted when registering the language, only users with the PostgreSQL superuser privilege can use this language to create new functions.</p>
<p>PROCEDURAL</p>
<p>This is a noise word.</p>
<p><i>name</i></p>
<p>The name of the new procedural language. The name must be unique among the languages in the database.</p>
<p>HANDLER <i>call_handler</i></p>
<p><i>call_handler</i> is the name of a previously registered function that will be called to execute the procedural language's functions. The call handler for a procedural language must be written in a compiled language such as C with version 1 call convention and registered with PostgreSQL as a function taking no arguments and returning the language_handler type, a placeholder type that is simply used to identify the function as a call handler.</p>
<p>INLINE <i>inline_handler</i></p>
<p><i>inline_handler</i> is the name of a previously registered function that will be called to execute an anonymous code block (<b>DO</b> command) in this language. If no <i>inline_handler</i> function is specified, the language does not support anonymous code blocks. The handler function must take one argument of type internal, which will be the <b>DO</b> command's internal representation, and it will typically return void. The return value of the handler is ignored.</p>
<p>VALIDATOR <i>valfunction</i></p>
<p><i>valfunction</i> is the name of a previously registered function that will be called when a new function in the language is created, to validate the new function. If no validator function is specified, then a new function will not be checked when it is created. The validator function must take one argument of type oid, which will be the OID of the to-be-created function, and will typically return void.</p><p>A validator function would typically inspect the function body for syntactical correctness, but it can also look at other properties of the function, for example if the language cannot handle certain argument types. To signal an error, the validator function should use the <b>ereport()</b> function. The return value of the function is ignored.</p> <h2>NOTES</h2>
<p>Use <b>DROP LANGUAGE</b> to drop procedural languages.</p>
<p>The system catalog pg_language (see Section 52.29) records information about the currently installed languages. Also, the psql command <b>\dL</b> lists the installed languages.</p>
<p>To create functions in a procedural language, a user must have the USAGE privilege for the language. By default, USAGE is granted to PUBLIC (i.e., everyone) for trusted languages. This can be revoked if desired.</p>
<p>Procedural languages are local to individual databases. However, a language can be installed into the template1 database, which will cause it to be available automatically in all subsequently-created databases.</p> <h2>EXAMPLES</h2>
<p>A minimal sequence for creating a new procedural language is:</p>
 <pre>CREATE FUNCTION plsample_call_handler() RETURNS language_handler
    AS '$libdir/plsample'
    LANGUAGE C;
CREATE LANGUAGE plsample
    HANDLER plsample_call_handler;</pre> <p>Typically that would be written in an extension's creation script, and users would do this to install the extension:</p>
 <pre>CREATE EXTENSION plsample;</pre> <h2>COMPATIBILITY</h2>
<p><b>CREATE LANGUAGE</b> is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p>ALTER LANGUAGE (<b><a href="/docs/linux/man/7-alter_language/">ALTER_LANGUAGE</a></b>(7)), CREATE FUNCTION (<b><a href="/docs/linux/man/7-create_function/">CREATE_FUNCTION</a></b>(7)), DROP LANGUAGE (<b><a href="/docs/linux/man/7-drop_language/">DROP_LANGUAGE</a></b>(7)), <b><a href="/docs/linux/man/7-grant/">GRANT</a></b>(7), <b><a href="/docs/linux/man/7-revoke/">REVOKE</a></b>(7)</p>
