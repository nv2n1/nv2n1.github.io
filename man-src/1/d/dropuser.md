---

title: "dropuser(1)"
name: "dropuser"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dropuser/"
description: "dropuser – remove a PostgreSQL user account"
---

<p>dropuser – remove a PostgreSQL user account</p> <h2>SYNOPSIS</h2>
<pre><code>dropuser [connection-option...]
    [option...] [username]</code></pre><h2>DESCRIPTION</h2>
<p>dropuser removes an existing PostgreSQL user. Superusers can use this command to remove any role; otherwise, only non-superuser roles can be removed, and only by a user who possesses the CREATEROLE privilege and has been granted ADMIN OPTION on the target role.</p>
<p>dropuser is a wrapper around the SQL command <b>DROP ROLE</b>. There is no effective difference between dropping users via this utility and via other methods for accessing the server.</p> <h2>OPTIONS</h2>
<p>dropuser accepts the following command-line arguments:</p>
<p><i>username</i></p>
<p>Specifies the name of the PostgreSQL user to be removed. You will be prompted for a name if none is specified on the command line and the <b>-i</b>/<b>--interactive</b> option is used.</p>
<p><b>-e</b> <br/> <b>--echo</b></p>
<p>Echo the commands that dropuser generates and sends to the server.</p>
<p><b>-i</b> <br/> <b>--interactive</b></p>
<p>Prompt for confirmation before actually removing the user, and prompt for the user name if none is specified on the command line.</p>
<p><b>-V</b> <br/> <b>--version</b></p>
<p>Print the dropuser version and exit.</p>
<p><b>--if-exists</b></p>
<p>Do not throw an error if the user does not exist. A notice is issued in this case.</p>
<p><b>-?</b> <br/> <b>--help</b></p>
<p>Show help about dropuser command line arguments, and exit.</p>
<p>dropuser also accepts the following command-line arguments for connection parameters:</p>
<p><b>-h </b><b></b><i>host</i> <br/> <b>--host=</b><b></b><i>host</i></p>
<p>Specifies the host name of the machine on which the server is running. If the value begins with a slash, it is used as the directory for the Unix domain socket.</p>
<p><b>-p </b><b></b><i>port</i> <br/> <b>--port=</b><b></b><i>port</i></p>
<p>Specifies the TCP port or local Unix domain socket file extension on which the server is listening for connections.</p>
<p><b>-U </b><b></b><i>username</i> <br/> <b>--username=</b><b></b><i>username</i></p>
<p>User name to connect as (not the user name to drop).</p>
<p><b>-w</b> <br/> <b>--no-password</b></p>
<p>Never issue a password prompt. If the server requires password authentication and a password is not available by other means such as a .pgpass file, the connection attempt will fail. This option can be useful in batch jobs and scripts where no user is present to enter a password.</p>
<p><b>-W</b> <br/> <b>--password</b></p>
<p>Force dropuser to prompt for a password before connecting to a database.</p><p>This option is never essential, since dropuser will automatically prompt for a password if the server demands password authentication. However, dropuser will waste a connection attempt finding out that the server wants a password. In some cases it is worth typing <b>-W</b> to avoid the extra connection attempt.</p> <h2>ENVIRONMENT</h2>
<p><b>PGHOST</b> <br/> <b>PGPORT</b> <br/> <b>PGUSER</b></p>
<p>Default connection parameters</p>
<p><b>PG_COLOR</b></p>
<p>Specifies whether to use color in diagnostic messages. Possible values are always, auto and never.</p>
<p>This utility, like most other PostgreSQL utilities, also uses the environment variables supported by libpq (see Section 32.15).</p> <h2>DIAGNOSTICS</h2>
<p>In case of difficulty, see DROP ROLE (<b><a href="/docs/linux/man/7-drop_role/">DROP_ROLE</a></b>(7)) and <b><a href="/docs/linux/man/1-psql/">psql</a></b>(1) for discussions of potential problems and error messages. The database server must be running at the targeted host. Also, any default connection settings and environment variables used by the libpq front-end library will apply.</p> <h2>EXAMPLES</h2>
<p>To remove user joe from the default database server:</p>
 <pre>$ <b>dropuser joe</b></pre> <p>To remove user joe using the server on host eden, port 5000, with verification and a peek at the underlying command:</p>
 <pre>$ <b>dropuser -p 5000 -h eden -i -e joe</b>
Role &quot;joe&quot; will be permanently removed.
Are you sure? (y/n) <b>y</b>
DROP ROLE joe;</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-createuser/">createuser</a></b>(1), DROP ROLE (<b><a href="/docs/linux/man/7-drop_role/">DROP_ROLE</a></b>(7))</p>
