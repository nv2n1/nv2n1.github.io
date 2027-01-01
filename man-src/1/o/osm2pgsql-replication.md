---
title: "osm2pgsql-replication(1)"
name: "osm2pgsql-replication"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osm2pgsql-replication/"
description: "osm2pgsql-replication – osm2pgsql database updater"
---

<p>osm2pgsql-replication – osm2pgsql database updater</p> <h2>SYNOPSIS</h2>
<pre><code>osm2pgsql-replication [-h] {init,update,status} ...</code></pre><h2>DESCRIPTION</h2>
<p>Update an osm2pgsql database with changes from an OSM replication server.</p>
<p>This tool initialises the updating process by looking at the import file or the newest object in the database. The state is then saved in a table in the database. Subsequent runs download newly available data and apply it to the database.</p>
<p>See the help of the ’init’ and ’update’ command for more information on how to use osm2pgsql-replication.</p>
 <h2>AVAILABLE COMMANDS</h2>
<dl> 
<dt><b>osm2pgsql-replication</b> <i>init</i></dt> 
<dd>Initialise the replication process.</dd> 
<dt><b>osm2pgsql-replication</b> <i>update</i></dt> 
<dd>Download newly available data and apply it to the database.</dd> 
<dt><b>osm2pgsql-replication</b> <i>status</i></dt> 
<dd>Print information about the current replication status, optionally as JSON.  </dd>
</dl> <h2>COMMAND <i>'osm2pgsql-replication</i> <i>init'</i></h2>
<p>usage: osm2pgsql-replication init [-h] [-q] [-v] [-d DB] [-U NAME] [-H HOST] <br/> [-P PORT] [-p PREFIX] <br/> [--middle-schema SCHEMA] [--schema SCHEMA] <br/> [--osm-file FILE | --server URL] <br/> [--start-at TIME]</p>
<p>Initialise the replication process.</p>
<p>This function sets the replication service to use and determines from which date to apply updates. You must call this function at least once to set up the replication process. It can safely be called again later to change the replication servers or to roll back the update process and reapply updates.</p>
<p>There are different methods available for initialisation. When no additional parameters are given, the data is initialised from the data in the database. If the data was imported from a file with replication information and the properties table is available (for osm2pgsql &gt;= 1.9) then the replication from the file is used. Otherwise the minutely update service from openstreetmap.org is used as the default replication service. The start date is either taken from the database timestamp (for osm2pgsql &gt;= 1.9) or determined from the newest way in the database by querying the OSM API about its creation date.</p>
<p>The replication service can be changed with the ’--server’ parameter. To use a different start date, add ’--start-at’ with an absolute ISO timestamp (e.g. 2007-08-20T12:21:53Z). When the program determines the start date from the database timestamp or way creation date, then it subtracts another 3 hours by default to ensure that all new changes are available. To change this rollback period, use ’--start-at’ with the number of minutes to rollback. This rollback mode can also be used to force initialisation to use the database date and ignore the date from the replication information in the file.</p>
<p>The initialisation process can also use replication information from an OSM file directly and ignore all other date information. Use the command ’osm2pgsql-replication --osm-file &lt;filename&gt;’ for this.</p>
 <h2>DEFAULT ARGUMENTS <i>'osm2pgsql-replication</i> <i>init'</i></h2>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Print only error messages  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase verboseness of output  </dd>
</dl> <h2>DATABASE ARGUMENTS <i>'osm2pgsql-replication</i> <i>init'</i></h2>
<p>The following arguments can be used to set the connection parameters to the osm2pgsql database. You may also use libpq environment variables to set connection parameters, see https://www.postgresql.org/docs/current/libpq-envars.html. If your database connection requires a password, use a pgpass file, see https://www.postgresql.org/docs/current/libpq-pgpass.html.</p>

<dl> 
<dt><b>-d</b> <i>DB</i>, <b>--database</b> <i>DB</i></dt> 
<dd>Name of PostgreSQL database to connect to or conninfo string  </dd> 
<dt><b>-U</b> <i>NAME</i>, <b>--username</b> <i>NAME</i>, <b>--user</b> <i>NAME</i></dt> 
<dd>PostgreSQL user name  </dd> 
<dt><b>-H</b> <i>HOST</i>, <b>--host</b> <i>HOST</i></dt> 
<dd>Database server host name or socket location  </dd> 
<dt><b>-P</b> <i>PORT</i>, <b>--port</b> <i>PORT</i></dt> 
<dd>Database server port  </dd> 
<dt><b>-p</b> <i>PREFIX</i>, <b>--prefix</b> <i>PREFIX</i></dt> 
<dd>Prefix for table names (default 'planet_osm')  </dd> 
<dt><b>--middle-schema</b> <i>SCHEMA</i></dt> 
<dd>Name of the schema to store the table for the replication state in  </dd> 
<dt><b>--schema</b> <i>SCHEMA</i></dt> 
<dd>Name of the schema for the database  </dd>
</dl> <h2>REPLICATION SOURCE ARGUMENTS <i>'osm2pgsql-replication</i> <i>init'</i></h2>
<dl> 
<dt><b>--osm-file</b> <i>FILE</i></dt> 
<dd>Get replication information from the given file.  </dd> 
<dt><b>--server</b> <i>URL</i></dt> 
<dd>Use replication server at the given URL  </dd> 
<dt><b>--start-at</b> <i>TIME</i></dt> 
<dd>Time when to start replication. When an absolute timestamp (in ISO format) is given, it will be used. If a number is given, then replication starts the number of minutes before the known date of the database.  </dd>
</dl> <h2>COMMAND <i>'osm2pgsql-replication</i> <i>update'</i></h2>
<p>usage: osm2pgsql-replication update update [options] [-- param [param ...]]</p>
<p>Download newly available data and apply it to the database.</p>
<p>The data is downloaded in chunks of ’--max-diff-size’ MB. Each chunk is saved in a temporary file and imported with osm2pgsql from there. The temporary file is normally deleted afterwards unless you state an explicit location with ’--diff-file’. Once the database is up to date with the replication source, the update process exits with 0.</p>
<p>Any additional arguments to osm2pgsql need to be given after ’--’. Database and the prefix parameter are handed through to osm2pgsql. They do not need to be repeated. ’--append’ and ’--slim’ will always be added as well.</p>
<p>Use the ’--post-processing’ parameter to execute a script after osm2pgsql has run successfully. If the updates consists of multiple runs because the maximum size of downloaded data was reached, then the script is executed each time that osm2pgsql has run. When the post-processing fails, then the entire update run is considered a failure and the replication information is not updated. That means that when 'update' is run the next time it will recommence with downloading the diffs again and reapplying them to the database. This is usually safe. The script receives two parameters: the sequence ID and timestamp of the last successful run. The timestamp may be missing in the rare case that the replication service stops responding after the updates have been downloaded.</p>

<dl> 
<dt><b>param</b></dt> 
<dd>Extra parameters to hand in to osm2pgsql.  </dd>
</dl> <h2>OPTIONS <i>'osm2pgsql-replication</i> <i>update'</i></h2>
<dl> 
<dt><b>--diff-file</b> <i>FILE</i></dt> 
<dd>File to save changes before they are applied to osm2pgsql.  </dd> 
<dt><b>--max-diff-size</b> <i>MAX_DIFF_SIZE</i></dt> 
<dd>Maximum data to load in MB (default: 500MB)  </dd> 
<dt><b>--osm2pgsql-cmd</b> <i>OSM2PGSQL_CMD</i></dt> 
<dd>Path to osm2pgsql command  </dd> 
<dt><b>--once</b></dt> 
<dd>Run updates only once, even when more data is available.  </dd> 
<dt><b>--post-processing</b> <i>SCRIPT</i></dt> 
<dd>Post-processing script to run after each execution of osm2pgsql.  </dd>
</dl> <h2>DEFAULT ARGUMENTS <i>'osm2pgsql-replication</i> <i>update'</i></h2>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Print only error messages  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase verboseness of output  </dd>
</dl> <h2>DATABASE ARGUMENTS <i>'osm2pgsql-replication</i> <i>update'</i></h2>
<p>The following arguments can be used to set the connection parameters to the osm2pgsql database. You may also use libpq environment variables to set connection parameters, see https://www.postgresql.org/docs/current/libpq-envars.html. If your database connection requires a password, use a pgpass file, see https://www.postgresql.org/docs/current/libpq-pgpass.html.</p>

<dl> 
<dt><b>-d</b> <i>DB</i>, <b>--database</b> <i>DB</i></dt> 
<dd>Name of PostgreSQL database to connect to or conninfo string  </dd> 
<dt><b>-U</b> <i>NAME</i>, <b>--username</b> <i>NAME</i>, <b>--user</b> <i>NAME</i></dt> 
<dd>PostgreSQL user name  </dd> 
<dt><b>-H</b> <i>HOST</i>, <b>--host</b> <i>HOST</i></dt> 
<dd>Database server host name or socket location  </dd> 
<dt><b>-P</b> <i>PORT</i>, <b>--port</b> <i>PORT</i></dt> 
<dd>Database server port  </dd> 
<dt><b>-p</b> <i>PREFIX</i>, <b>--prefix</b> <i>PREFIX</i></dt> 
<dd>Prefix for table names (default 'planet_osm')  </dd> 
<dt><b>--middle-schema</b> <i>SCHEMA</i></dt> 
<dd>Name of the schema to store the table for the replication state in  </dd> 
<dt><b>--schema</b> <i>SCHEMA</i></dt> 
<dd>Name of the schema for the database  </dd>
</dl> <h2>COMMAND <i>'osm2pgsql-replication</i> <i>status'</i></h2>
<p>usage: osm2pgsql-replication status [-h] [-q] [-v] [-d DB] [-U NAME] [-H HOST] <br/> [-P PORT] [-p PREFIX] <br/> [--middle-schema SCHEMA] [--schema SCHEMA] <br/> [--json]</p>
<p>Print information about the current replication status, optionally as JSON.</p>
<p>Sample output:</p>
<p> <br/> 2021-08-17 15:20:28 [INFO]: Using replication service 'https://planet.openstreetmap.org/replication/minute', which is at sequence 4675115 ( 2021-08-17T13:19:43Z ) <br/> 2021-08-17 15:20:28 [INFO]: Replication server's most recent data is &lt;1 minute old <br/> 2021-08-17 15:20:28 [INFO]: Local database is 8288 sequences behind the server, i.e. 5 day(s) 20 hour(s) 58 minute(s) <br/> 2021-08-17 15:20:28 [INFO]: Local database's most recent data is 5 day(s) 20 hour(s) 59 minute(s) old</p>

<p>With the ’--json’ option, the status is printed as a json object.</p>
<p> <br/> { <br/> &quot;server&quot;: { <br/> &quot;base_url&quot;: &quot;https://planet.openstreetmap.org/replication/minute&quot;, <br/> &quot;sequence&quot;: 4675116, <br/> &quot;timestamp&quot;: &quot;2021-08-17T13:20:43Z&quot;, <br/> &quot;age_sec&quot;: 27 <br/> }, <br/> &quot;local&quot;: { <br/> &quot;sequence&quot;: 4666827, <br/> &quot;timestamp&quot;: &quot;2021-08-11T16:21:09Z&quot;, <br/> &quot;age_sec&quot;: 507601 <br/> }, <br/> &quot;status&quot;: 0 <br/> }</p>

<p>’status’ is 0 if there were no problems getting the status. 1 &amp; 2 for improperly set up replication. 3 for network issues. If status is greater 0, then the ’error’ key is an error message (as string). ’status’ is used as the exit code.</p>
<p>’server’ is the replication server's current status. ’sequence’ is its sequence number, ’timestamp’ the time of that, and 'age_sec' the age of the data in seconds.</p>
<p>’local’ is the status of your server.</p>
 <h2>OPTIONS <i>'osm2pgsql-replication</i> <i>status'</i></h2>
<dl> 
<dt><b>--json</b></dt> 
<dd>Output status as json.  </dd>
</dl> <h2>DEFAULT ARGUMENTS <i>'osm2pgsql-replication</i> <i>status'</i></h2>
<dl> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Print only error messages  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase verboseness of output  </dd>
</dl> <h2>DATABASE ARGUMENTS <i>'osm2pgsql-replication</i> <i>status'</i></h2>
<p>The following arguments can be used to set the connection parameters to the osm2pgsql database. You may also use libpq environment variables to set connection parameters, see https://www.postgresql.org/docs/current/libpq-envars.html. If your database connection requires a password, use a pgpass file, see https://www.postgresql.org/docs/current/libpq-pgpass.html.</p>

<dl> 
<dt><b>-d</b> <i>DB</i>, <b>--database</b> <i>DB</i></dt> 
<dd>Name of PostgreSQL database to connect to or conninfo string  </dd> 
<dt><b>-U</b> <i>NAME</i>, <b>--username</b> <i>NAME</i>, <b>--user</b> <i>NAME</i></dt> 
<dd>PostgreSQL user name  </dd> 
<dt><b>-H</b> <i>HOST</i>, <b>--host</b> <i>HOST</i></dt> 
<dd>Database server host name or socket location  </dd> 
<dt><b>-P</b> <i>PORT</i>, <b>--port</b> <i>PORT</i></dt> 
<dd>Database server port  </dd> 
<dt><b>-p</b> <i>PREFIX</i>, <b>--prefix</b> <i>PREFIX</i></dt> 
<dd>Prefix for table names (default 'planet_osm')  </dd> 
<dt><b>--middle-schema</b> <i>SCHEMA</i></dt> 
<dd>Name of the schema to store the table for the replication state in  </dd> 
<dt><b>--schema</b> <i>SCHEMA</i></dt> 
<dd>Name of the schema for the database</dd>
</dl> <h2>SEE ALSO</h2>
<p>* osm2pgsql website (https://osm2pgsql.org) * osm2pgsql manual (https://osm2pgsql.org/doc/manual.html)</p>
