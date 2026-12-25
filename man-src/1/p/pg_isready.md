---
title: "pg_isready(1)"
name: "pg_isready"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_isready/"
description: "pg_isready – check the connection status of a PostgreSQL server"
---

<p>pg_isready – check the connection status of a PostgreSQL server</p> <h2>SYNOPSIS</h2>
<pre><code>pg_isready [connection-option...]
    [option...]</code></pre><h2>DESCRIPTION</h2>
<p>pg_isready is a utility for checking the connection status of a PostgreSQL database server. The exit status specifies the result of the connection check.</p> <h2>OPTIONS</h2>
<p><b>-d </b><b></b><i>dbname</i> <br/> <b>--dbname=</b><b></b><i>dbname</i></p>
<p>Specifies the name of the database to connect to. The <i>dbname</i> can be a connection string. If so, connection string parameters will override any conflicting command line options.</p>
<p><b>-h </b><b></b><i>hostname</i> <br/> <b>--host=</b><b></b><i>hostname</i></p>
<p>Specifies the host name of the machine on which the server is running. If the value begins with a slash, it is used as the directory for the Unix-domain socket.</p>
<p><b>-p </b><b></b><i>port</i> <br/> <b>--port=</b><b></b><i>port</i></p>
<p>Specifies the TCP port or the local Unix-domain socket file extension on which the server is listening for connections. Defaults to the value of the <b>PGPORT</b> environment variable or, if not set, to the port specified at compile time, usually 5432.</p>
<p><b>-q</b> <br/> <b>--quiet</b></p>
<p>Do not display status message. This is useful when scripting.</p>
<p><b>-t </b><b></b><i>seconds</i> <br/> <b>--timeout=</b><b></b><i>seconds</i></p>
<p>The maximum number of seconds to wait when attempting connection before returning that the server is not responding. Setting to 0 disables. The default is 3 seconds.</p>
<p><b>-U </b><b></b><i>username</i> <br/> <b>--username=</b><b></b><i>username</i></p>
<p>Connect to the database as the user <i>username</i> instead of the default.</p>
<p><b>-V</b> <br/> <b>--version</b></p>
<p>Print the pg_isready version and exit.</p>
<p><b>-?</b> <br/> <b>--help</b></p>
<p>Show help about pg_isready command line arguments, and exit.</p> <h2>EXIT STATUS</h2>
<p>pg_isready returns 0 to the shell if the server is accepting connections normally, 1 if the server is rejecting connections (for example during startup), 2 if there was no response to the connection attempt, and 3 if no attempt was made (for example due to invalid parameters).</p> <h2>ENVIRONMENT</h2>
<p><b>pg_isready</b>, like most other PostgreSQL utilities, also uses the environment variables supported by libpq (see Section 32.15).</p>
<p>The environment variable <b>PG_COLOR</b> specifies whether to use color in diagnostic messages. Possible values are always, auto and never.</p> <h2>NOTES</h2>
<p>It is not necessary to supply correct user name, password, or database name values to obtain the server status; however, if incorrect values are provided, the server will log a failed connection attempt.</p> <h2>EXAMPLES</h2>
<p>Standard Usage:</p>
 <pre>$ <b>pg_isready</b>
/tmp:5432 - accepting connections
$ <b>echo $?</b>
0</pre> <p>Running with connection parameters to a PostgreSQL cluster in startup:</p>
 <pre>$ <b>pg_isready -h localhost -p 5433</b>
localhost:5433 - rejecting connections
$ <b>echo $?</b>
1</pre> <p>Running with connection parameters to a non-responsive PostgreSQL cluster:</p>
 <pre>$ <b>pg_isready -h someremotehost</b>
someremotehost:5432 - no response
$ <b>echo $?</b>
2</pre>
