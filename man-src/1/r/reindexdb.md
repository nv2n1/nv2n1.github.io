---

title: "reindexdb(1)"
name: "reindexdb"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reindexdb/"
description: "reindexdb – reindex a PostgreSQL database"
---

<p>reindexdb – reindex a PostgreSQL database</p> <h2>SYNOPSIS</h2>
<pre><code>reindexdb [connection-option...]
    [option...]
    [ -S | --schema schema ]...
    [ -t | --table table ]...
    [ -i | --index index ]...
    [ -s | --system ]
    [dbname | -a | --all]</code></pre><h2>DESCRIPTION</h2>
<p>reindexdb is a utility for rebuilding indexes in a PostgreSQL database.</p>
<p>reindexdb is a wrapper around the SQL command <b>REINDEX</b>. There is no effective difference between reindexing databases via this utility and via other methods for accessing the server.</p> <h2>OPTIONS</h2>
<p>reindexdb accepts the following command-line arguments:</p>
<p><b>-a</b> <br/> <b>--all</b></p>
<p>Reindex all databases.</p>
<p><b>--concurrently</b></p>
<p>Use the CONCURRENTLY option. See <b><a href="/docs/linux/man/7-reindex/">REINDEX</a></b>(7), where all the caveats of this option are explained in detail.</p>
<p><b>[-d]</b><b> </b><b></b><i>dbname</i> <br/> <b>[--dbname=]</b><b></b><i>dbname</i></p>
<p>Specifies the name of the database to be reindexed, when <b>-a</b>/<b>--all</b> is not used. If this is not specified, the database name is read from the environment variable <b>PGDATABASE</b>. If that is not set, the user name specified for the connection is used. The <i>dbname</i> can be a connection string. If so, connection string parameters will override any conflicting command line options.</p>
<p><b>-e</b> <br/> <b>--echo</b></p>
<p>Echo the commands that reindexdb generates and sends to the server.</p>
<p><b>-i </b><b></b><i>index</i> <br/> <b>--index=</b><b></b><i>index</i></p>
<p>Recreate <i>index</i> only. Multiple indexes can be recreated by writing multiple <b>-i</b> switches.</p>
<p><b>-j </b><b></b><i>njobs</i> <br/> <b>--jobs=</b><b></b><i>njobs</i></p>
<p>Execute the reindex commands in parallel by running <i>njobs</i> commands simultaneously. This option may reduce the processing time but it also increases the load on the database server.</p><p>reindexdb will open <i>njobs</i> connections to the database, so make sure your max_connections setting is high enough to accommodate all connections.</p>
<p>Note that this option is incompatible with the <b>--system</b> option.</p> <p><b>-q</b> <br/> <b>--quiet</b></p>
<p>Do not display progress messages.</p>
<p><b>-s</b> <br/> <b>--system</b></p>
<p>Reindex database's system catalogs only.</p>
<p><b>-S </b><b></b><i>schema</i> <br/> <b>--schema=</b><b></b><i>schema</i></p>
<p>Reindex <i>schema</i> only. Multiple schemas can be reindexed by writing multiple <b>-S</b> switches.</p>
<p><b>-t </b><b></b><i>table</i> <br/> <b>--table=</b><b></b><i>table</i></p>
<p>Reindex <i>table</i> only. Multiple tables can be reindexed by writing multiple <b>-t</b> switches.</p>
<p><b>--tablespace=</b><b></b><i>tablespace</i></p>
<p>Specifies the tablespace where indexes are rebuilt. (This name is processed as a double-quoted identifier.)</p>
<p><b>-v</b> <br/> <b>--verbose</b></p>
<p>Print detailed information during processing.</p>
<p><b>-V</b> <br/> <b>--version</b></p>
<p>Print the reindexdb version and exit.</p>
<p><b>-?</b> <br/> <b>--help</b></p>
<p>Show help about reindexdb command line arguments, and exit.</p>
<p>reindexdb also accepts the following command-line arguments for connection parameters:</p>
<p><b>-h </b><b></b><i>host</i> <br/> <b>--host=</b><b></b><i>host</i></p>
<p>Specifies the host name of the machine on which the server is running. If the value begins with a slash, it is used as the directory for the Unix domain socket.</p>
<p><b>-p </b><b></b><i>port</i> <br/> <b>--port=</b><b></b><i>port</i></p>
<p>Specifies the TCP port or local Unix domain socket file extension on which the server is listening for connections.</p>
<p><b>-U </b><b></b><i>username</i> <br/> <b>--username=</b><b></b><i>username</i></p>
<p>User name to connect as.</p>
<p><b>-w</b> <br/> <b>--no-password</b></p>
<p>Never issue a password prompt. If the server requires password authentication and a password is not available by other means such as a .pgpass file, the connection attempt will fail. This option can be useful in batch jobs and scripts where no user is present to enter a password.</p>
<p><b>-W</b> <br/> <b>--password</b></p>
<p>Force reindexdb to prompt for a password before connecting to a database.</p><p>This option is never essential, since reindexdb will automatically prompt for a password if the server demands password authentication. However, reindexdb will waste a connection attempt finding out that the server wants a password. In some cases it is worth typing <b>-W</b> to avoid the extra connection attempt.</p> <p><b>--maintenance-db=</b><b></b><i>dbname</i></p>
<p>When the <b>-a</b>/<b>--all</b> is used, connect to this database to gather the list of databases to reindex. If not specified, the postgres database will be used, or if that does not exist, template1 will be used. This can be a connection string. If so, connection string parameters will override any conflicting command line options. Also, connection string parameters other than the database name itself will be re-used when connecting to other databases.</p> <h2>ENVIRONMENT</h2>
<p><b>PGDATABASE</b> <br/> <b>PGHOST</b> <br/> <b>PGPORT</b> <br/> <b>PGUSER</b></p>
<p>Default connection parameters</p>
<p><b>PG_COLOR</b></p>
<p>Specifies whether to use color in diagnostic messages. Possible values are always, auto and never.</p>
<p>This utility, like most other PostgreSQL utilities, also uses the environment variables supported by libpq (see Section 32.15).</p> <h2>DIAGNOSTICS</h2>
<p>In case of difficulty, see <b><a href="/docs/linux/man/7-reindex/">REINDEX</a></b>(7) and <b><a href="/docs/linux/man/1-psql/">psql</a></b>(1) for discussions of potential problems and error messages. The database server must be running at the targeted host. Also, any default connection settings and environment variables used by the libpq front-end library will apply.</p> <h2>EXAMPLES</h2>
<p>To reindex the database test:</p>
 <pre>$ <b>reindexdb test</b></pre> <p>To reindex the table foo and the index bar in a database named abcd:</p>
 <pre>$ <b>reindexdb --table=foo --index=bar abcd</b></pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-reindex/">REINDEX</a></b>(7)</p>
