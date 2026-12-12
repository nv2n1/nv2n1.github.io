---

title: "createlang(1)"
name: "createlang"
section: "1"
letter: "c"
url: "/docs/linux/man/1-createlang/"
description: "createlang – install a PostgreSQL procedural language"
---

<p> createlang &#8211; install a PostgreSQL procedural language </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>createlang</code> [<i>connection-option</i>&#8230;] <i>langname</i> [<i>dbname</i>]</dt>
<dt> <code>createlang</code> [<i>connection-option</i>&#8230;] <code>--list</code> | <code>-l</code> [<i>dbname</i>]</dt></dl>
<h2>DESCRIPTION</h2>
<dd>createlang is a utility for adding a procedural language to a PostgreSQL database. </dd>
<p> createlang is just a wrapper around the CREATE EXTENSION (<code><a href="/docs/linux/man/7-create_extension/">CREATE_EXTENSION</a></code>(7)) SQL command. </p>
<dl>
<dd>
  <code>Caution</code>  </dd>
<p> createlang is deprecated and may be removed in a future PostgreSQL release. Direct use of the <code>CREATE EXTENSION</code> command is recommended instead. </p>
</dl>
<h2>OPTIONS</h2>
<p> createlang accepts the following command-line arguments: </p>
<p> <i>langname</i></p>
<dl>
<dd> Specifies the name of the procedural language to be installed. (This name is lower-cased.)</dd></dl>
<p> <code>[-d]</code><i>dbname</i>, <code>[--dbname=]</code><i>dbname</i></p>
<dl>
<dd> Specifies the database to which the language should be added. The default is to use the database with the same name as the current system user.</dd></dl>
<p> <code>-e</code>, <code>--echo</code></p>
<dl>
<dd> Display SQL commands as they are executed.</dd></dl>
<p> <code>-l</code>, <code>--list</code></p>
<dl>
<dd> Show a list of already installed languages in the target database.</dd></dl>
<p> <code>-V</code>, <code>--version</code></p>
<dl>
<dd> Print the createlang version and exit.</dd></dl>
<p> <code>-?</code>, <code>--help</code></p>
<dl>
<dd> Show help about createlang command line arguments, and exit.</dd></dl>
<p> createlang also accepts the following command-line arguments for connection parameters: </p>
<p> <code>-h </code><i>host</i>, <code>--host=</code><i>host</i></p>
<dl>
<dd> Specifies the host name of the machine on which the server is running. If the value begins with a slash, it is used as the directory for the Unix domain socket.</dd></dl>
<p> <code>-p </code><i>port</i>, <code>--port=</code><i>port</i></p>
<dl>
<dd> Specifies the TCP port or local Unix domain socket file extension on which the server is listening for connections.</dd></dl>
<p> <code>-U </code><i>username</i>, <code>--username=</code><i>username</i></p>
<dl>
<dd> User name to connect as.</dd></dl>
<p> <code>-w</code>, <code>--no-password</code></p>
<dl>
<dd> Never issue a password prompt. If the server requires password authentication and a password is not available by other means such as a .pgpass file, the connection attempt will fail. This option can be useful in batch jobs and scripts where no user is present to enter a password.</dd></dl>
<p> <code>-W</code>, <code>--password</code></p>
<dl>
<dd> Force createlang to prompt for a password before connecting to a database. </dd>
<p> This option is never essential, since createlang will automatically prompt for a password if the server demands password authentication. However, createlang will waste a connection attempt finding out that the server wants a password. In some cases it is worth typing <code>-W</code> to avoid the extra connection attempt.</dl>
<h2>ENVIRONMENT</h2>
<p> <code>PGDATABASE</code>, <code>PGHOST</code>, <code>PGPORT</code>, <code>PGUSER</code></p>
<dl>
<dd> Default connection parameters</dd></dl>
<p> This utility, like most other PostgreSQL utilities, also uses the environment variables supported by libpq (see Section 31.14, &#8220;Environment Variables&#8221;, in the documentation).</p>
<h2>DIAGNOSTICS</h2>
<p> Most error messages are self-explanatory. If not, run createlang with the <code>--echo</code> option and see the respective SQL command for details. Also, any default connection settings and environment variables used by the libpq front-end library will apply.</p>
<h2>NOTES</h2>
<p> Use <code><a href="/docs/linux/man/1-droplang/">droplang</a></code>(1) to remove a language.</p>
<h2>EXAMPLES</h2>
<p> To install the language pltcl into the database template1: </p>
<dl>
<dd>
<pre>
$ <code>createlang pltcl template1</code>
</pre>
</dd></dl>
<p> Note that installing the language into template1 will cause it to be automatically installed into subsequently-created databases as well.</p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-droplang/">droplang</a></code>(1), CREATE EXTENSION (<code><a href="/docs/linux/man/7-create_extension/">CREATE_EXTENSION</a></code>(7)), CREATE LANGUAGE (<code><a href="/docs/linux/man/7-create_language/">CREATE_LANGUAGE</a></code>(7)) </p>
