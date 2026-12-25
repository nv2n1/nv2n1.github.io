---

title: "dropdb(1)"
name: "dropdb"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dropdb/"
description: "dropdb – remove a PostgreSQL database"
---

<p>dropdb – remove a PostgreSQL database</p> <h2>SYNOPSIS</h2>
<pre><code>dropdb [connection-option...] [option...]
    dbname</code></pre><h2>DESCRIPTION</h2>
<p>dropdb destroys an existing PostgreSQL database. The user who executes this command must be a database superuser or the owner of the database.</p>
<p>dropdb is a wrapper around the SQL command <b>DROP DATABASE</b>. There is no effective difference between dropping databases via this utility and via other methods for accessing the server.</p> <h2>OPTIONS</h2>
<p>dropdb accepts the following command-line arguments:</p>
<p><i>dbname</i></p>
<p>Specifies the name of the database to be removed.</p>
<p><b>-e</b> <br/> <b>--echo</b></p>
<p>Echo the commands that dropdb generates and sends to the server.</p>
<p><b>-f</b> <br/> <b>--force</b></p>
<p>Attempt to terminate all existing connections to the target database before dropping it. See DROP DATABASE (<b><a href="/docs/linux/man/7-drop_database/">DROP_DATABASE</a></b>(7)) for more information on this option.</p>
<p><b>-i</b> <br/> <b>--interactive</b></p>
<p>Issues a verification prompt before doing anything destructive.</p>
<p><b>-V</b> <br/> <b>--version</b></p>
<p>Print the dropdb version and exit.</p>
<p><b>--if-exists</b></p>
<p>Do not throw an error if the database does not exist. A notice is issued in this case.</p>
<p><b>-?</b> <br/> <b>--help</b></p>
<p>Show help about dropdb command line arguments, and exit.</p>
<p>dropdb also accepts the following command-line arguments for connection parameters:</p>
<p><b>-h </b><b></b><i>host</i> <br/> <b>--host=</b><b></b><i>host</i></p>
<p>Specifies the host name of the machine on which the server is running. If the value begins with a slash, it is used as the directory for the Unix domain socket.</p>
<p><b>-p </b><b></b><i>port</i> <br/> <b>--port=</b><b></b><i>port</i></p>
<p>Specifies the TCP port or local Unix domain socket file extension on which the server is listening for connections.</p>
<p><b>-U </b><b></b><i>username</i> <br/> <b>--username=</b><b></b><i>username</i></p>
<p>User name to connect as.</p>
<p><b>-w</b> <br/> <b>--no-password</b></p>
<p>Never issue a password prompt. If the server requires password authentication and a password is not available by other means such as a .pgpass file, the connection attempt will fail. This option can be useful in batch jobs and scripts where no user is present to enter a password.</p>
<p><b>-W</b> <br/> <b>--password</b></p>
<p>Force dropdb to prompt for a password before connecting to a database.</p><p>This option is never essential, since dropdb will automatically prompt for a password if the server demands password authentication. However, dropdb will waste a connection attempt finding out that the server wants a password. In some cases it is worth typing <b>-W</b> to avoid the extra connection attempt.</p> <p><b>--maintenance-db=</b><b></b><i>dbname</i></p>
<p>Specifies the name of the database to connect to in order to drop the target database. If not specified, the postgres database will be used; if that does not exist (or is the database being dropped), template1 will be used. This can be a connection string. If so, connection string parameters will override any conflicting command line options.</p> <h2>ENVIRONMENT</h2>
<p><b>PGHOST</b> <br/> <b>PGPORT</b> <br/> <b>PGUSER</b></p>
<p>Default connection parameters</p>
<p><b>PG_COLOR</b></p>
<p>Specifies whether to use color in diagnostic messages. Possible values are always, auto and never.</p>
<p>This utility, like most other PostgreSQL utilities, also uses the environment variables supported by libpq (see Section 32.15).</p> <h2>DIAGNOSTICS</h2>
<p>In case of difficulty, see DROP DATABASE (<b><a href="/docs/linux/man/7-drop_database/">DROP_DATABASE</a></b>(7)) and <b><a href="/docs/linux/man/1-psql/">psql</a></b>(1) for discussions of potential problems and error messages. The database server must be running at the targeted host. Also, any default connection settings and environment variables used by the libpq front-end library will apply.</p> <h2>EXAMPLES</h2>
<p>To destroy the database demo on the default database server:</p>
 <pre>$ <b>dropdb demo</b></pre> <p>To destroy the database demo using the server on host eden, port 5000, with verification and a peek at the underlying command:</p>
 <pre>$ <b>dropdb -p 5000 -h eden -i -e demo</b>
Database &quot;demo&quot; will be permanently deleted.
Are you sure? (y/n) <b>y</b>
DROP DATABASE demo;</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-createdb/">createdb</a></b>(1), DROP DATABASE (<b><a href="/docs/linux/man/7-drop_database/">DROP_DATABASE</a></b>(7))</p>
