---

title: "vacuumdb(1)"
name: "vacuumdb"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vacuumdb/"
description: "vacuumdb – garbage-collect and analyze a PostgreSQL database"
---

<p>vacuumdb – garbage-collect and analyze a PostgreSQL database</p> <h2>SYNOPSIS</h2>
<p>vacuumdb [connection-option...] [option...] [ -t | --table table [( column [,...] )] ]... [dbname | -a | --all]</p><p>vacuumdb [connection-option...] [option...] [ -n | --schema schema ]... [dbname | -a | --all]</p><p>vacuumdb [connection-option...] [option...] [ -N | --exclude-schema schema ]... [dbname | -a | --all]</p><h2>DESCRIPTION</h2>
<p>vacuumdb is a utility for cleaning a PostgreSQL database. vacuumdb will also generate internal statistics used by the PostgreSQL query optimizer.</p>
<p>vacuumdb is a wrapper around the SQL command <b>VACUUM</b>. There is no effective difference between vacuuming and analyzing databases via this utility and via other methods for accessing the server.</p> <h2>OPTIONS</h2>
<p>vacuumdb accepts the following command-line arguments:</p>
<p><b>-a</b> <br/> <b>--all</b></p>
<p>Vacuum all databases.</p>
<p><b>--buffer-usage-limit </b><b></b><i>size</i></p>
<p>Specifies the Buffer Access Strategy ring buffer size for a given invocation of vacuumdb. This size is used to calculate the number of shared buffers which will be reused as part of this strategy. See <b><a href="/docs/linux/man/7-vacuum/">VACUUM</a></b>(7).</p>
<p><b>[-d]</b><b> </b><b></b><i>dbname</i> <br/> <b>[--dbname=]</b><b></b><i>dbname</i></p>
<p>Specifies the name of the database to be cleaned or analyzed, when <b>-a</b>/<b>--all</b> is not used. If this is not specified, the database name is read from the environment variable <b>PGDATABASE</b>. If that is not set, the user name specified for the connection is used. The <i>dbname</i> can be a connection string. If so, connection string parameters will override any conflicting command line options.</p>
<p><b>--disable-page-skipping</b></p>
<p>Disable skipping pages based on the contents of the visibility map.</p>
<p><b>-e</b> <br/> <b>--echo</b></p>
<p>Echo the commands that vacuumdb generates and sends to the server.</p>
<p><b>-f</b> <br/> <b>--full</b></p>
<p>Perform “full” vacuuming.</p>
<p><b>-F</b> <br/> <b>--freeze</b></p>
<p>Aggressively “freeze” tuples.</p>
<p><b>--force-index-cleanup</b></p>
<p>Always remove index entries pointing to dead tuples.</p>
<p><b>-j </b><b></b><i>njobs</i> <br/> <b>--jobs=</b><b></b><i>njobs</i></p>
<p>Execute the vacuum or analyze commands in parallel by running <i>njobs</i> commands simultaneously. This option may reduce the processing time but it also increases the load on the database server.</p><p>vacuumdb will open <i>njobs</i> connections to the database, so make sure your max_connections setting is high enough to accommodate all connections.</p>
<p>Note that using this mode together with the <b>-f</b> (FULL) option might cause deadlock failures if certain system catalogs are processed in parallel.</p> <p><b>--min-mxid-age </b><b></b><i>mxid_age</i></p>
<p>Only execute the vacuum or analyze commands on tables with a multixact ID age of at least <i>mxid_age</i>. This setting is useful for prioritizing tables to process to prevent multixact ID wraparound (see Section 24.1.5.1).</p><p>For the purposes of this option, the multixact ID age of a relation is the greatest of the ages of the main relation and its associated TOAST table, if one exists. Since the commands issued by vacuumdb will also process the TOAST table for the relation if necessary, it does not need to be considered separately.</p> <p><b>--min-xid-age </b><b></b><i>xid_age</i></p>
<p>Only execute the vacuum or analyze commands on tables with a transaction ID age of at least <i>xid_age</i>. This setting is useful for prioritizing tables to process to prevent transaction ID wraparound (see Section 24.1.5).</p><p>For the purposes of this option, the transaction ID age of a relation is the greatest of the ages of the main relation and its associated TOAST table, if one exists. Since the commands issued by vacuumdb will also process the TOAST table for the relation if necessary, it does not need to be considered separately.</p> <p><b>--missing-stats-only</b></p>
<p>Only analyze relations that are missing statistics for a column, index expression, or extended statistics object. When used with <b>--analyze-in-stages</b>, this option prevents vacuumdb from temporarily replacing existing statistics with ones generated with lower statistics targets, thus avoiding transiently worse query optimizer choices.</p><p>This option can only be used in conjunction with <b>--analyze-only</b> or <b>--analyze-in-stages</b>.</p>
<p>Note that <b>--missing-stats-only</b> requires SELECT privileges on pg_statistic and pg_statistic_ext_data, which are restricted to superusers by default.</p> <p><b>-n </b><b></b><i>schema</i> <br/> <b>--schema=</b><b></b><i>schema</i></p>
<p>Clean or analyze all tables in <i>schema</i> only. Multiple schemas can be vacuumed by writing multiple <b>-n</b> switches.</p>
<p><b>-N </b><b></b><i>schema</i> <br/> <b>--exclude-schema=</b><b></b><i>schema</i></p>
<p>Do not clean or analyze any tables in <i>schema</i>. Multiple schemas can be excluded by writing multiple <b>-N</b> switches.</p>
<p><b>--no-index-cleanup</b></p>
<p>Do not remove index entries pointing to dead tuples.</p>
<p><b>--no-process-main</b></p>
<p>Skip the main relation.</p>
<p><b>--no-process-toast</b></p>
<p>Skip the TOAST table associated with the table to vacuum, if any.</p>
<p><b>--no-truncate</b></p>
<p>Do not truncate empty pages at the end of the table.</p>
<p><b>-P </b><b></b><i>parallel_workers</i> <br/> <b>--parallel=</b><b></b><i>parallel_workers</i></p>
<p>Specify the number of parallel workers for parallel vacuum. This allows the vacuum to leverage multiple CPUs to process indexes. See <b><a href="/docs/linux/man/7-vacuum/">VACUUM</a></b>(7).</p>
<p><b>-q</b> <br/> <b>--quiet</b></p>
<p>Do not display progress messages.</p>
<p><b>--skip-locked</b></p>
<p>Skip relations that cannot be immediately locked for processing.</p>
<p><b>-t </b><b></b><i>table</i><b> [ (</b><b></b><i>column</i><b> [,...]) ]</b> <br/> <b>--table=</b><b></b><i>table</i><b> [ (</b><b></b><i>column</i><b> [,...]) ]</b></p>
<p>Clean or analyze <i>table</i> only. Column names can be specified only in conjunction with the <b>--analyze</b> or <b>--analyze-only</b> options. Multiple tables can be vacuumed by writing multiple <b>-t</b> switches.</p>
<p><br/>
<b>Tip</b>
<br/>
If you specify columns, you probably have to escape the parentheses from the shell. (See examples below.)</p> <p><b>-v</b> <br/> <b>--verbose</b></p>
<p>Print detailed information during processing.</p>
<p><b>-V</b> <br/> <b>--version</b></p>
<p>Print the vacuumdb version and exit.</p>
<p><b>-z</b> <br/> <b>--analyze</b></p>
<p>Also calculate statistics for use by the optimizer.</p>
<p><b>-Z</b> <br/> <b>--analyze-only</b></p>
<p>Only calculate statistics for use by the optimizer (no vacuum).</p>
<p><b>--analyze-in-stages</b></p>
<p>Only calculate statistics for use by the optimizer (no vacuum), like <b>--analyze-only</b>. Run three stages of analyze; the first stage uses the lowest possible statistics target (see default_statistics_target) to produce usable statistics faster, and subsequent stages build the full statistics.</p><p>This option is only useful to analyze a database that currently has no statistics or has wholly incorrect ones, such as if it is newly populated from a restored dump or by <b>pg_upgrade</b>. Be aware that running with this option in a database with existing statistics may cause the query optimizer choices to become transiently worse due to the low statistics targets of the early stages.</p> <p><b>-?</b> <br/> <b>--help</b></p>
<p>Show help about vacuumdb command line arguments, and exit.</p>
<p>vacuumdb also accepts the following command-line arguments for connection parameters:</p>
<p><b>-h </b><b></b><i>host</i> <br/> <b>--host=</b><b></b><i>host</i></p>
<p>Specifies the host name of the machine on which the server is running. If the value begins with a slash, it is used as the directory for the Unix domain socket.</p>
<p><b>-p </b><b></b><i>port</i> <br/> <b>--port=</b><b></b><i>port</i></p>
<p>Specifies the TCP port or local Unix domain socket file extension on which the server is listening for connections.</p>
<p><b>-U </b><b></b><i>username</i> <br/> <b>--username=</b><b></b><i>username</i></p>
<p>User name to connect as.</p>
<p><b>-w</b> <br/> <b>--no-password</b></p>
<p>Never issue a password prompt. If the server requires password authentication and a password is not available by other means such as a .pgpass file, the connection attempt will fail. This option can be useful in batch jobs and scripts where no user is present to enter a password.</p>
<p><b>-W</b> <br/> <b>--password</b></p>
<p>Force vacuumdb to prompt for a password before connecting to a database.</p><p>This option is never essential, since vacuumdb will automatically prompt for a password if the server demands password authentication. However, vacuumdb will waste a connection attempt finding out that the server wants a password. In some cases it is worth typing <b>-W</b> to avoid the extra connection attempt.</p> <p><b>--maintenance-db=</b><b></b><i>dbname</i></p>
<p>When the <b>-a</b>/<b>--all</b> is used, connect to this database to gather the list of databases to vacuum. If not specified, the postgres database will be used, or if that does not exist, template1 will be used. This can be a connection string. If so, connection string parameters will override any conflicting command line options. Also, connection string parameters other than the database name itself will be re-used when connecting to other databases.</p> <h2>ENVIRONMENT</h2>
<p><b>PGDATABASE</b> <br/> <b>PGHOST</b> <br/> <b>PGPORT</b> <br/> <b>PGUSER</b></p>
<p>Default connection parameters</p>
<p><b>PG_COLOR</b></p>
<p>Specifies whether to use color in diagnostic messages. Possible values are always, auto and never.</p>
<p>This utility, like most other PostgreSQL utilities, also uses the environment variables supported by libpq (see Section 32.15).</p> <h2>DIAGNOSTICS</h2>
<p>In case of difficulty, see <b><a href="/docs/linux/man/7-vacuum/">VACUUM</a></b>(7) and <b><a href="/docs/linux/man/1-psql/">psql</a></b>(1) for discussions of potential problems and error messages. The database server must be running at the targeted host. Also, any default connection settings and environment variables used by the libpq front-end library will apply.</p> <h2>EXAMPLES</h2>
<p>To clean the database test:</p>
 <pre>$ <b>vacuumdb test</b></pre> <p>To clean and analyze for the optimizer a database named bigdb:</p>
 <pre>$ <b>vacuumdb --analyze bigdb</b></pre> <p>To clean a single table foo in a database named xyzzy, and analyze a single column bar of the table for the optimizer:</p>
 <pre>$ <b>vacuumdb --analyze --verbose --table='foo(bar)' xyzzy</b></pre> <p>To clean all tables in the foo and bar schemas in a database named xyzzy:</p>
 <pre>$ <b>vacuumdb --schema='foo' --schema='bar' xyzzy</b></pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-vacuum/">VACUUM</a></b>(7)</p>
