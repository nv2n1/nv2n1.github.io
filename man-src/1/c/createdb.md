---

title: "createdb(1)"
name: "createdb"
section: "1"
letter: "c"
url: "/docs/linux/man/1-createdb/"
description: "createdb – create a new PostgreSQL database"
---

<p>createdb – create a new PostgreSQL database</p> <h2>SYNOPSIS</h2>
<pre><code>createdb [connection-option...]
    [option...] [dbname [description]]</code></pre><h2>DESCRIPTION</h2>
<p>createdb creates a new PostgreSQL database.</p>
<p>Normally, the database user who executes this command becomes the owner of the new database. However, a different owner can be specified via the <b>-O</b> option, if the executing user has appropriate privileges.</p>
<p>createdb is a wrapper around the SQL command <b>CREATE DATABASE</b>. There is no effective difference between creating databases via this utility and via other methods for accessing the server.</p> <h2>OPTIONS</h2>
<p>createdb accepts the following command-line arguments:</p>
<p><i>dbname</i></p>
<p>Specifies the name of the database to be created. The name must be unique among all PostgreSQL databases in this cluster. The default is to create a database with the same name as the current system user.</p>
<p><i>description</i></p>
<p>Specifies a comment to be associated with the newly created database.</p>
<p><b>-D </b><b></b><i>tablespace</i> <br/> <b>--tablespace=</b><b></b><i>tablespace</i></p>
<p>Specifies the default tablespace for the database. (This name is processed as a double-quoted identifier.)</p>
<p><b>-e</b> <br/> <b>--echo</b></p>
<p>Echo the commands that createdb generates and sends to the server.</p>
<p><b>-E </b><b></b><i>encoding</i> <br/> <b>--encoding=</b><b></b><i>encoding</i></p>
<p>Specifies the character encoding scheme to be used in this database. The character sets supported by the PostgreSQL server are described in Section 23.3.1.</p>
<p><b>-l </b><b></b><i>locale</i> <br/> <b>--locale=</b><b></b><i>locale</i></p>
<p>Specifies the locale to be used in this database. This is equivalent to specifying <b>--lc-collate</b>, <b>--lc-ctype</b>, and <b>--icu-locale</b> to the same value. Some locales are only valid for ICU and must be set with <b>--icu-locale</b>.</p>
<p><b>--lc-collate=</b><b></b><i>locale</i></p>
<p>Specifies the LC_COLLATE setting to be used in this database.</p>
<p><b>--lc-ctype=</b><b></b><i>locale</i></p>
<p>Specifies the LC_CTYPE setting to be used in this database.</p>
<p><b>--builtin-locale=</b><b></b><i>locale</i></p>
<p>Specifies the locale name when the builtin provider is used. Locale support is described in Section 23.1.</p>
<p><b>--icu-locale=</b><b></b><i>locale</i></p>
<p>Specifies the ICU locale ID to be used in this database, if the ICU locale provider is selected.</p>
<p><b>--icu-rules=</b><b></b><i>rules</i></p>
<p>Specifies additional collation rules to customize the behavior of the default collation of this database. This is supported for ICU only.</p>
<p><b>--locale-provider={</b><b>builtin</b><b>|</b><b>libc</b><b>|</b><b>icu</b><b>}</b></p>
<p>Specifies the locale provider for the database's default collation.</p>
<p><b>-O </b><b></b><i>owner</i> <br/> <b>--owner=</b><b></b><i>owner</i></p>
<p>Specifies the database user who will own the new database. (This name is processed as a double-quoted identifier.)</p>
<p><b>-S </b><b></b><i>strategy</i> <br/> <b>--strategy=</b><b></b><i>strategy</i></p>
<p>Specifies the database creation strategy. See CREATE DATABASE STRATEGY for more details.</p>
<p><b>-T </b><b></b><i>template</i> <br/> <b>--template=</b><b></b><i>template</i></p>
<p>Specifies the template database from which to build this database. (This name is processed as a double-quoted identifier.)</p>
<p><b>-V</b> <br/> <b>--version</b></p>
<p>Print the createdb version and exit.</p>
<p><b>-?</b> <br/> <b>--help</b></p>
<p>Show help about createdb command line arguments, and exit.</p>
<p>The options <b>-D</b>, <b>-l</b>, <b>-E</b>, <b>-O</b>, and <b>-T</b> correspond to options of the underlying SQL command <b>CREATE DATABASE</b>; see there for more information about them.</p>
<p>createdb also accepts the following command-line arguments for connection parameters:</p>
<p><b>-h </b><b></b><i>host</i> <br/> <b>--host=</b><b></b><i>host</i></p>
<p>Specifies the host name of the machine on which the server is running. If the value begins with a slash, it is used as the directory for the Unix domain socket.</p>
<p><b>-p </b><b></b><i>port</i> <br/> <b>--port=</b><b></b><i>port</i></p>
<p>Specifies the TCP port or the local Unix domain socket file extension on which the server is listening for connections.</p>
<p><b>-U </b><b></b><i>username</i> <br/> <b>--username=</b><b></b><i>username</i></p>
<p>User name to connect as.</p>
<p><b>-w</b> <br/> <b>--no-password</b></p>
<p>Never issue a password prompt. If the server requires password authentication and a password is not available by other means such as a .pgpass file, the connection attempt will fail. This option can be useful in batch jobs and scripts where no user is present to enter a password.</p>
<p><b>-W</b> <br/> <b>--password</b></p>
<p>Force createdb to prompt for a password before connecting to a database.</p><p>This option is never essential, since createdb will automatically prompt for a password if the server demands password authentication. However, createdb will waste a connection attempt finding out that the server wants a password. In some cases it is worth typing <b>-W</b> to avoid the extra connection attempt.</p> <p><b>--maintenance-db=</b><b></b><i>dbname</i></p>
<p>Specifies the name of the database to connect to when creating the new database. If not specified, the postgres database will be used; if that does not exist (or if it is the name of the new database being created), template1 will be used. This can be a connection string. If so, connection string parameters will override any conflicting command line options.</p> <h2>ENVIRONMENT</h2>
<p><b>PGDATABASE</b></p>
<p>If set, the name of the database to create, unless overridden on the command line.</p>
<p><b>PGHOST</b> <br/> <b>PGPORT</b> <br/> <b>PGUSER</b></p>
<p>Default connection parameters. <b>PGUSER</b> also determines the name of the database to create, if it is not specified on the command line or by <b>PGDATABASE</b>.</p>
<p><b>PG_COLOR</b></p>
<p>Specifies whether to use color in diagnostic messages. Possible values are always, auto and never.</p>
<p>This utility, like most other PostgreSQL utilities, also uses the environment variables supported by libpq (see Section 32.15).</p> <h2>DIAGNOSTICS</h2>
<p>In case of difficulty, see CREATE DATABASE (<b><a href="/docs/linux/man/7-create_database/">CREATE_DATABASE</a></b>(7)) and <b><a href="/docs/linux/man/1-psql/">psql</a></b>(1) for discussions of potential problems and error messages. The database server must be running at the targeted host. Also, any default connection settings and environment variables used by the libpq front-end library will apply.</p> <h2>EXAMPLES</h2>
<p>To create the database demo using the default database server:</p>
 <pre>$ <b>createdb demo</b></pre> <p>To create the database demo using the server on host eden, port 5000, using the template0 template database, here is the command-line command and the underlying SQL command:</p>
 <pre>$ <b>createdb -p 5000 -h eden -T template0 -e demo</b>
CREATE DATABASE demo TEMPLATE template0;</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dropdb/">dropdb</a></b>(1), CREATE DATABASE (<b><a href="/docs/linux/man/7-create_database/">CREATE_DATABASE</a></b>(7))</p>
