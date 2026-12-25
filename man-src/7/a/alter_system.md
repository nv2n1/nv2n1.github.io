---
title: "ALTER_SYSTEM(7)"
name: "alter_system"
section: "7"
letter: "a"
url: "/docs/linux/man/7-alter_system/"
description: "ALTER_SYSTEM – change a server configuration parameter"
---

<p>ALTER_SYSTEM – change a server configuration parameter</p> <h2>SYNOPSIS</h2>
<pre><code>ALTER SYSTEM SET configuration_parameter { TO | = } { value [, ...] | DEFAULT }
ALTER SYSTEM RESET configuration_parameter
ALTER SYSTEM RESET ALL</code></pre><h2>DESCRIPTION</h2>
<p><b>ALTER SYSTEM</b> is used for changing server configuration parameters across the entire database cluster. It can be more convenient than the traditional method of manually editing the postgresql.conf file. <b>ALTER SYSTEM</b> writes the given parameter setting to the postgresql.auto.conf file, which is read in addition to postgresql.conf. Setting a parameter to DEFAULT, or using the <b>RESET</b> variant, removes that configuration entry from the postgresql.auto.conf file. Use RESET ALL to remove all such configuration entries.</p>
<p>Values set with <b>ALTER SYSTEM</b> will be effective after the next server configuration reload, or after the next server restart in the case of parameters that can only be changed at server start. A server configuration reload can be commanded by calling the SQL function <b>pg_reload_conf()</b>, running pg_ctl reload, or sending a SIGHUP signal to the main server process.</p>
<p>Only superusers and users granted ALTER SYSTEM privilege on a parameter can change it using <b>ALTER SYSTEM</b>. Also, since this command acts directly on the file system and cannot be rolled back, it is not allowed inside a transaction block or function.</p> <h2>PARAMETERS</h2>
<p><i>configuration_parameter</i></p>
<p>Name of a settable configuration parameter. Available parameters are documented in Chapter 19.</p>
<p><i>value</i></p>
<p>New value of the parameter. Values can be specified as string constants, identifiers, numbers, or comma-separated lists of these, as appropriate for the particular parameter. Values that are neither numbers nor valid identifiers must be quoted. DEFAULT can be written to specify removing the parameter and its value from postgresql.auto.conf.</p><p>For some list-accepting parameters, quoted values will produce double-quoted output to preserve whitespace and commas; for others, double-quotes must be used inside single-quoted strings to get this effect.</p> <h2>NOTES</h2>
<p>This command can't be used to set data_directory, allow_alter_system, nor parameters that are not allowed in postgresql.conf (e.g., preset options).</p>
<p>See Section 19.1 for other ways to set the parameters.</p>
<p>ALTER SYSTEM can be disabled by setting allow_alter_system to off, but this is not a security mechanism (as explained in detail in the documentation for this parameter).</p> <h2>EXAMPLES</h2>
<p>Set the wal_level:</p>
 <pre>ALTER SYSTEM SET wal_level = replica;</pre> <p>Undo that, restoring whatever setting was effective in postgresql.conf:</p>
 <pre>ALTER SYSTEM RESET wal_level;</pre> <h2>COMPATIBILITY</h2>
<p>The <b>ALTER SYSTEM</b> statement is a PostgreSQL extension.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-set/">SET</a></b>(7), <b><a href="/docs/linux/man/7-show/">SHOW</a></b>(7)</p>
