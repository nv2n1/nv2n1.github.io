---
title: "check_postgres_total_relation_size(1)"
name: "check_postgres_total_relation_size"
section: "1"
letter: "c"
url: "/docs/linux/man/1-check_postgres_total_relation_size/"
description: "check_postgres – a Postgres monitoring script for Nagios, MRTG, Cacti, and others"
---

<p>check_postgres – a Postgres monitoring script for Nagios, MRTG, Cacti, and others</p>
<p>This documents describes check_postgres version 2.26.0</p> <h2>SYNOPSIS</h2>
<pre><code>  ## Create all symlinks
  check_postgres --symlinks
  ## Check connection to Postgres database 'pluto':
  check_postgres --action=connection --db=pluto
  ## Same things, but using the symlink
  check_postgres_connection --db=pluto
  ## Warn if &gt; 100 locks, critical if &gt; 200, or &gt; 20 exclusive
  check_postgres_locks --warning=100 --critical="total=200:exclusive=20"
  ## Show the current number of idle connections on port 6543:
  check_postgres_txn_idle --port=6543 --output=simple
  ## There are many other actions and options, please keep reading.
  The latest news and documentation can always be found at:
  https://bucardo.org/check_postgres/</code></pre><h2>DESCRIPTION</h2>
<p>check_postgres is a Perl script that runs many different tests against one or more Postgres databases. It uses the psql program to gather the information, and outputs the results in one of three formats: Nagios, MRTG, or simple.</p> <h3>Output Modes</h3>
<p>The output can be changed by use of the &quot;--output&quot; option. The default output is nagios, although this can be changed at the top of the script if you wish. The current option choices are <b>nagios</b>, <b>mrtg</b>, and <b>simple</b>. To avoid having to enter the output argument each time, the type of output is automatically set if no --output argument is given, and if the current directory has one of the output options in its name. For example, creating a directory named mrtg and populating it with symlinks via the <i>--symlinks</i> argument would ensure that any actions run from that directory will always default to an output of &quot;mrtg&quot; As a shortcut for --output=simple, you can enter --simple, which also overrides the directory naming trick.</p>
<p><i>Nagios output</i></p>
<p>The default output format is for Nagios, which is a single line of information, along with four specific exit codes:</p>
<dl> 
<dt>0 (OK)</dt> 
 
<dt>1 (WARNING)</dt> 
 
<dt>2 (CRITICAL)</dt> 
 
<dt>3 (UNKNOWN)</dt> 

</dl>
<p>The output line is one of the words above, a colon, and then a short description of what was measured. Additional statistics information, as well as the total time the command took, can be output as well: see the documentation on the arguments <i>--showperf</i>, <i>--perflimit</i>, and <i>--showtime</i>.</p>
<p><i>MRTG output</i></p>
<p>The MRTG output is four lines, with the first line always giving a single number of importance. When possible, this number represents an actual value such as a number of bytes, but it may also be a 1 or a 0 for actions that only return &quot;true&quot; or &quot;false&quot;, such as check_postgres_version. The second line is an additional stat and is only used for some actions. The third line indicates an &quot;uptime&quot; and is not used. The fourth line is a description and usually indicates the name of the database the stat from the first line was pulled from, but may be different depending on the action.</p>
<p>Some actions accept an optional <i>--mrtg</i> argument to further control the output.</p>
<p>See the documentation on each action for details on the exact MRTG output for each one.</p>
<p><i>Simple output</i></p>
<p>The simple output is simply a truncated version of the MRTG one, and simply returns the first number and nothing else. This is very useful when you just want to check the state of something, regardless of any threshold. You can transform the numeric output by appending KB, MB, GB, TB, or EB to the output argument, for example:</p>

<pre>  --output=simple,MB
</pre>
<p><i>Cacti output</i></p>
<p>The Cacti output consists of one or more items on the same line, with a simple name, a colon, and then a number. At the moment, the only action with explicit Cacti output is 'dbstats', and using the --output option is not needed in this case, as Cacti is the only output for this action. For many other actions, using --simple is enough to make Cacti happy.</p> <h2>DATABASE CONNECTION OPTIONS</h2>
<p>All actions accept a common set of database options.</p>
<dl> 
<dt><b>-H NAME</b> or <b>--host=NAME</b></dt> 
<dd>Connect to the host indicated by NAME. Can be a comma-separated list of names. Multiple host arguments are allowed. If no host is given, defaults to the &quot;PGHOST&quot; environment variable or no host at all (which indicates using a local Unix socket). You may also use &quot;--dbhost&quot;.</dd> 
<dt><b>-p PORT</b> or <b>--port=PORT</b></dt> 
<dd>Connects using the specified PORT number. Can be a comma-separated list of port numbers, and multiple port arguments are allowed. If no port number is given, defaults to the &quot;PGPORT&quot; environment variable. If that is not set, it defaults to 5432. You may also use &quot;--dbport&quot;</dd> 
<dt><b>-db NAME</b> or <b>--dbname=NAME</b></dt> 
<dd>Specifies which database to connect to. Can be a comma-separated list of names, and multiple dbname arguments are allowed. If no dbname option is provided, defaults to the &quot;PGDATABASE&quot; environment variable. If that is not set, it defaults to 'postgres' if psql is version 8 or greater, and 'template1' otherwise.</dd> 
<dt><b>-u USERNAME</b> or <b>--dbuser=USERNAME</b></dt> 
<dd>The name of the database user to connect as. Can be a comma-separated list of usernames, and multiple dbuser arguments are allowed. If this is not provided, it defaults to the &quot;PGUSER&quot; environment variable, otherwise it defaults to 'postgres'.</dd> 
<dt><b>--dbpass=PASSWORD</b></dt> 
<dd>Provides the password to connect to the database with. Use of this option is highly discouraged. Instead, one should use a .pgpass or pg_service.conf file.</dd> 
<dt><b>--dbservice=NAME</b></dt> 
<dd>The name of a service inside of the pg_service.conf file. Before version 9.0 of Postgres, this is a global file, usually found in <i>/etc/pg_service.conf</i>. If you are using version 9.0 or higher of Postgres, you can use the file &quot;.pg_service.conf&quot; in the home directory of the user running the script, e.g. nagios. <p>This file contains a simple list of connection options. You can also pass additional information when using this option such as --dbservice=&quot;maindatabase sslmode=require&quot;</p> <p>The documentation for this file can be found at &lt;https://www.postgresql.org/docs/current/static/libpq-pgservice.html&gt;</p> </dd> 
<dt><b>--role=ROLE</b></dt> 
<dd>Provides the role to switch to after connecting to the database but before running the given check. This provides the ability to have superuser privileges assigned to a role without LOGIN access for the purposes of audit and other security considerations. Requires a local `psql` version 9.6 or higher.</dd>
</dl>
<p>The database connection options can be grouped: <i>--host=a,b --host=c --port=1234 --port=3344</i> would connect to a-1234, b-1234, and c-3344. Note that once set, an option carries over until it is changed again.</p>
<p>Examples:</p>

<pre>  --host=a,b --port=5433 --db=c
  Connects twice to port 5433, using database c, to hosts a and b: a-5433-c b-5433-c
  --host=a,b --port=5433 --db=c,d
  Connects four times: a-5433-c a-5433-d b-5433-c b-5433-d
  --host=a,b --host=foo --port=1234 --port=5433 --db=e,f
  Connects six times: a-1234-e a-1234-f b-1234-e b-1234-f foo-5433-e foo-5433-f
  --host=a,b --host=x --port=5432,5433 --dbuser=alice --dbuser=bob -db=baz
  Connects three times: a-5432-alice-baz b-5433-alice-baz x-5433-bob-baz
  --dbservice=&quot;foo&quot; --port=5433
  Connects using the named service 'foo' in the pg_service.conf file, but overrides the port
</pre> <h2>OTHER OPTIONS</h2>
<p>Other options include:</p>
<dl> 
<dt><b>--action=NAME</b></dt> 
<dd>States what action we are running. Required unless using a symlinked file, in which case the name of the file is used to figure out the action.</dd> 
<dt><b>--warning=VAL or -w VAL</b></dt> 
<dd>Sets the threshold at which a warning alert is fired. The valid options for this option depends on the action used.</dd> 
<dt><b>--critical=VAL or -c VAL</b></dt> 
<dd>Sets the threshold at which a critical alert is fired. The valid options for this option depends on the action used.</dd> 
<dt><b>-t VAL</b> or <b>--timeout=VAL</b></dt> 
<dd>Sets the timeout in seconds after which the script will abort whatever it is doing and return an UNKNOWN status. The timeout is per Postgres cluster, not for the entire script. The default value is 10; the units are always in seconds.</dd> 
<dt><b>--assume-standby-mode</b></dt> 
<dd>If specified, first the check if server in standby mode will be performed (--datadir is required), if so, all checks that require SQL queries will be ignored and &quot;Server in standby mode&quot; with OK status will be returned instead. <p>Example:</p>  <pre>    postgres@db$./check_postgres --action=version --warning=8.1 --datadir /var/lib/postgresql/8.3/main/ --assume-standby-mode
    POSTGRES_VERSION OK:  Server in standby mode | time=0.00
    </pre> </dd> 
<dt><b>--assume-prod</b></dt> 
<dd>If specified, check if server in production mode is performed (--datadir is required). The option is only relevant for (&quot;symlink: check_postgres_checkpoint&quot;). <p>Example:</p>  <pre>    postgres@db$./check_postgres --action=checkpoint --datadir /var/lib/postgresql/8.3/main/ --assume-prod
    POSTGRES_CHECKPOINT OK: Last checkpoint was 72 seconds ago | age=72;;300 mode=MASTER
    </pre> </dd> 
<dt><b>--assume-async</b></dt> 
<dd>If specified, indicates that any replication between servers is asynchronous. The option is only relevant for (&quot;symlink: check_postgres_same_schema&quot;). <p>Example: <br/> postgres@db$./check_postgres --action=same_schema --assume-async --dbhost=star,line</p> </dd> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Displays a help screen with a summary of all actions and options.</dd> 
<dt><b>--man</b></dt> 
<dd>Displays the entire manual.</dd> 
<dt><b>-V</b> or <b>--version</b></dt> 
<dd>Shows the current version.</dd> 
<dt><b>-v</b> or <b>--verbose</b></dt> 
<dd>Set the verbosity level. Can call more than once to boost the level. Setting it to three or higher (in other words, issuing &quot;-v -v -v&quot;) turns on debugging information for this program which is sent to stderr.</dd> 
<dt><b>--showperf=VAL</b></dt> 
<dd>Determines if we output additional performance data in standard Nagios format (at end of string, after a pipe symbol, using name=value). VAL should be 0 or 1. The default is 1. Only takes effect if using Nagios output mode.</dd> 
<dt><b>--perflimit=i</b></dt> 
<dd>Sets a limit as to how many items of interest are reported back when using the <i>showperf</i> option. This only has an effect for actions that return a large number of items, such as <b>table_size</b>. The default is 0, or no limit. Be careful when using this with the <i>--include</i> or <i>--exclude</i> options, as those restrictions are done <i>after</i> the query has been run, and thus your limit may not include the items you want. Only takes effect if using Nagios output mode.</dd> 
<dt><b>--showtime=VAL</b></dt> 
<dd>Determines if the time taken to run each query is shown in the output. VAL should be 0 or 1. The default is 1. No effect unless <i>showperf</i> is on. Only takes effect if using Nagios output mode.</dd> 
<dt><b>--test</b></dt> 
<dd>Enables test mode. See the &quot;TEST MODE&quot; section below.</dd> 
<dt><b>--PGBINDIR=PATH</b></dt> 
<dd>Tells the script where to find the psql binaries. Useful if you have more than one version of the PostgreSQL executables on your system, or if there are not in your path. Note that this option is in all uppercase. By default, this option is <i>not allowed</i>. To enable it, you must change the $NO_PSQL_OPTION near the top of the script to 0. Avoid using this option if you can, and instead use environment variable c&lt;PGBINDIR&gt; or hard-coded $PGBINDIR variable, also near the top of the script, to set the path to the PostgreSQL to use.</dd> 
<dt><b>--PSQL=PATH</b></dt> 
<dd><i>(deprecated, this option may be removed in a future release!)</i> Tells the script where to find the psql program. Useful if you have more than one version of the psql executable on your system, or if there is no psql program in your path. Note that this option is in all uppercase. By default, this option is <i>not allowed</i>. To enable it, you must change the $NO_PSQL_OPTION near the top of the script to 0. Avoid using this option if you can, and instead hard-code your psql location into the $PSQL variable, also near the top of the script.</dd> 
<dt><b>--symlinks</b></dt> 
<dd>Creates symlinks to the main program for each action.</dd> 
<dt><b>--output=VAL</b></dt> 
<dd>Determines the format of the output, for use in various programs. The default is 'nagios'. Available options are 'nagios', 'mrtg', 'simple' and 'cacti'.</dd> 
<dt><b>--mrtg=VAL</b></dt> 
<dd>Used only for the MRTG or simple output, for a few specific actions.</dd> 
<dt><b>--debugoutput=VAL</b></dt> 
<dd>Outputs the exact string returned by psql, for use in debugging. The value is one or more letters, which determine if the output is displayed or not, where 'a' = all, 'c' = critical, 'w' = warning, 'o' = ok, and 'u' = unknown. Letters can be combined.</dd> 
<dt><b>--get_method=VAL</b></dt> 
<dd>Allows specification of the method used to fetch information for the &quot;new_version_cp&quot;, &quot;new_version_pg&quot;, &quot;new_version_bc&quot;, &quot;new_version_box&quot;, and &quot;new_version_tnm&quot; checks. The following programs are tried, in order, to grab the information from the web: GET, wget, fetch, curl, lynx, links. To force the use of just one (and thus remove the overhead of trying all the others until one of those works), enter one of the names as the argument to get_method. For example, a BSD box might enter the following line in their &quot;.check_postgresrc&quot; file:  <pre>  get_method=fetch
    </pre> </dd> 
<dt><b>--language=VAL</b></dt> 
<dd>Set the language to use for all output messages. Normally, this is detected by examining the environment variables LC_ALL, LC_MESSAGES, and LANG, but setting this option will override any such detection.</dd>
</dl> <h2>ACTIONS</h2>
<p>The action to be run is selected using the --action flag, or by using a symlink to the main file that contains the name of the action inside of it. For example, to run the action &quot;timesync&quot;, you may either issue:</p>

<pre>  check_postgres --action=timesync
</pre>
<p>or use a program named:</p>

<pre>  check_postgres_timesync
</pre>
<p>All the symlinks are created for you in the current directory if use the option --symlinks:</p>

<pre>  perl check_postgres --symlinks
</pre>
<p>If the file name already exists, it will not be overwritten. If the file exists and is a symlink, you can force it to overwrite by using &quot;--action=build_symlinks_force&quot;.</p>
<p>Most actions take a <i>--warning</i> and a <i>--critical</i> option, indicating at what point we change from OK to WARNING, and what point we go to CRITICAL. Note that because criticals are always checked first, setting the warning equal to the critical is an effective way to turn warnings off and always give a critical.</p>
<p>The current supported actions are:</p> <h3><b>archive_ready</b></h3>
<p>(&quot;symlink: check_postgres_archive_ready&quot;) Checks how many WAL files with extension <i>.ready</i> exist in the <i>pg_xlog/archive_status</i> directory (PostgreSQL 10 and later: <i>pg_wal/archive_status</i>), which is found off of your <b>data_directory</b>. If the <i>--lsfunc</i> option is not used then this action must be run as a superuser, in order to access the contents of the <i>pg_xlog/archive_status</i> directory. The minimum version to use this action is Postgres 8.1. The <i>--warning</i> and <i>--critical</i> options are simply the number of <i>.ready</i> files in the <i>pg_xlog/archive_status</i> directory. Usually, these values should be low, turning on the archive mechanism, we usually want it to archive WAL files as fast as possible.</p>
<p>If the archive command fail, number of WAL in your <i>pg_xlog</i> directory will grow until exhausting all the disk space and force PostgreSQL to stop immediately.</p>
<p>To avoid running as a database superuser, a wrapper function around pg_ls_dir() should be defined as a superuser with SECURITY DEFINER, and the <i>--lsfunc</i> option used. This example function, if defined by a superuser, will allow the script to connect as a normal user <i>nagios</i> with <i>--lsfunc=ls_archive_status_dir</i></p>

<pre>  BEGIN;
  CREATE FUNCTION ls_archive_status_dir()
      RETURNS SETOF TEXT
      AS $$ SELECT pg_ls_dir('pg_xlog/archive_status') $$
      LANGUAGE SQL
      SECURITY DEFINER;
  REVOKE ALL ON FUNCTION ls_archive_status_dir() FROM PUBLIC;
  GRANT EXECUTE ON FUNCTION ls_archive_status_dir() to nagios;
  COMMIT;
</pre>
<p>Example 1: Check that the number of ready WAL files is 10 or less on host &quot;pluto&quot;, using a wrapper function &quot;ls_archive_status_dir&quot; to avoid the need for superuser permissions</p>

<pre>  check_postgres_archive_ready --host=pluto --critical=10 --lsfunc=ls_archive_status_dir
</pre>
<p>For MRTG output, reports the number of ready WAL files on line 1.</p> <h3><b>autovac_freeze</b></h3>
<p>(&quot;symlink: check_postgres_autovac_freeze&quot;) Checks how close each database is to the Postgres <b>autovacuum_freeze_max_age</b> setting. This action will only work for databases version 8.2 or higher. The <i>--warning</i> and <i>--critical</i> options should be expressed as percentages. The 'age' of the transactions in each database is compared to the autovacuum_freeze_max_age setting (200 million by default) to generate a rounded percentage. The default values are <b>90%</b> for the warning and <b>95%</b> for the critical. Databases can be filtered by use of the <i>--include</i> and <i>--exclude</i> options. See the &quot;BASIC FILTERING&quot; section for more details.</p>
<p>Example 1: Give a warning when any databases on port 5432 are above 97%</p>

<pre>  check_postgres_autovac_freeze --port=5432 --warning=&quot;97%&quot;
</pre>
<p>For MRTG output, the highest overall percentage is reported on the first line, and the highest age is reported on the second line. All databases which have the percentage from the first line are reported on the fourth line, separated by a pipe symbol.</p> <h3><b>backends</b></h3>
<p>(&quot;symlink: check_postgres_backends&quot;) Checks the current number of connections for one or more databases, and optionally compares it to the maximum allowed, which is determined by the Postgres configuration variable <b>max_connections</b>. The <i>--warning</i> and <i>--critical</i> options can take one of three forms. First, a simple number can be given, which represents the number of connections at which the alert will be given. This choice does not use the <b>max_connections</b> setting. Second, the percentage of available connections can be given. Third, a negative number can be given which represents the number of connections left until <b>max_connections</b> is reached. The default values for <i>--warning</i> and <i>--critical</i> are '90%' and '95%'. You can also filter the databases by use of the <i>--include</i> and <i>--exclude</i> options. See the &quot;BASIC FILTERING&quot; section for more details.</p>
<p>To view only non-idle processes, you can use the <i>--noidle</i> argument. Note that the user you are running as (either connecting directly or switching via <i>--role</i>) must be a superuser for this to work properly.</p>
<p>Example 1: Give a warning when the number of connections on host quirm reaches 120, and a critical if it reaches 150.</p>

<pre>  check_postgres_backends --host=quirm --warning=120 --critical=150
</pre>
<p>Example 2: Give a critical when we reach 75% of our max_connections setting on hosts lancre or lancre2.</p>

<pre>  check_postgres_backends --warning='75%' --critical='75%' --host=lancre,lancre2
</pre>
<p>Example 3: Give a warning when there are only 10 more connection slots left on host plasmid, and a critical when we have only 5 left.</p>

<pre>  check_postgres_backends --warning=-10 --critical=-5 --host=plasmid
</pre>
<p>Example 4: Check all databases except those with &quot;test&quot; in their name, but allow ones that are named &quot;pg_greatest&quot;. Connect as port 5432 on the first two hosts, and as port 5433 on the third one. We want to always throw a critical when we reach 30 or more connections.</p>

<pre> check_postgres_backends --dbhost=hong,kong --dbhost=fooey --dbport=5432 --dbport=5433 --warning=30 --critical=30 --exclude=&quot;~test&quot; --include=&quot;pg_greatest,~prod&quot;
</pre>
<p>For MRTG output, the number of connections is reported on the first line, and the fourth line gives the name of the database, plus the current maximum_connections. If more than one database has been queried, the one with the highest number of connections is output.</p> <h3><b>bloat</b></h3>
<p>(&quot;symlink: check_postgres_bloat&quot;) Checks the amount of bloat in tables and indexes. (Bloat is generally the amount of dead unused space taken up in a table or index. This space is usually reclaimed by use of the VACUUM command.) This action requires that stats collection be enabled on the target databases, and requires that ANALYZE is run frequently. The <i>--include</i> and <i>--exclude</i> options can be used to filter out which tables to look at. See the &quot;BASIC FILTERING&quot; section for more details.</p>
<p>The <i>--warning</i> and <i>--critical</i> options can be specified as sizes, percents, or both. Valid size units are bytes, kilobytes, megabytes, gigabytes, terabytes, exabytes, petabytes, and zettabytes. You can abbreviate all of those with the first letter. Items without units are assumed to be 'bytes'. The default values are '1 GB' and '5 GB'. The value represents the number of &quot;wasted bytes&quot;, or the difference between what is actually used by the table and index, and what we compute that it should be.</p>
<p>Note that this action has two hard-coded values to avoid false alarms on smaller relations. Tables must have at least 10 pages, and indexes at least 15, before they can be considered by this test. If you really want to adjust these values, you can look for the variables <i>$MINPAGES</i><i></i> and <i></i><i>$MINIPAGES</i><i></i> at the top of the &quot;check_bloat&quot; subroutine. These values are ignored if either <i>--exclude</i> or <i>--include</i> is used.</p>
<p>Only the top 10 most bloated relations are shown. You can change this number by using the <i>--perflimit</i> option to set your own limit.</p>
<p>The schema named 'information_schema' is excluded from this test, as the only tables it contains are small and do not change.</p>
<p>Please note that the values computed by this action are not precise, and should be used as a guideline only. Great effort was made to estimate the correct size of a table, but in the end it is only an estimate. The correct index size is even more of a guess than the correct table size, but both should give a rough idea of how bloated things are.</p>
<p>Example 1: Warn if any table on port 5432 is over 100 MB bloated, and critical if over 200 MB</p>

<pre>  check_postgres_bloat --port=5432 --warning='100 M' --critical='200 M'
</pre>
<p>Example 2: Give a critical if table 'orders' on host 'sami' has more than 10 megs of bloat</p>

<pre>  check_postgres_bloat --host=sami --include=orders --critical='10 MB'
</pre>
<p>Example 3: Give a critical if table 'q4' on database 'sales' is over 50% bloated</p>

<pre>  check_postgres_bloat --db=sales --include=q4 --critical='50%'
</pre>
<p>Example 4: Give a critical any table is over 20% bloated <i>and</i> has over 150 MB of bloat:</p>

<pre>  check_postgres_bloat --port=5432 --critical='20% and 150 M'
</pre>
<p>Example 5: Give a critical any table is over 40% bloated <i>or</i> has over 500 MB of bloat:</p>

<pre>  check_postgres_bloat --port=5432 --warning='500 M or 40%'
</pre>
<p>For MRTG output, the first line gives the highest number of wasted bytes for the tables, and the second line gives the highest number of wasted bytes for the indexes. The fourth line gives the database name, table name, and index name information. If you want to output the bloat ratio instead (how many times larger the relation is compared to how large it should be), just pass in &quot;--mrtg=ratio&quot;.</p> <h3><b>checkpoint</b></h3>
<p>(&quot;symlink: check_postgres_checkpoint&quot;) Determines how long since the last checkpoint has been run. This must run on the same server as the database that is being checked (e.g. the -h flag will not work). This check is meant to run on a &quot;warm standby&quot; server that is actively processing shipped WAL files, and is meant to check that your warm standby is truly 'warm'. The data directory must be set, either by the environment variable &quot;PGDATA&quot;, or passing the &quot;--datadir&quot; argument. It returns the number of seconds since the last checkpoint was run, as determined by parsing the call to &quot;pg_controldata&quot;. Because of this, the pg_controldata executable must be available in the current path. Alternatively, you can specify &quot;PGBINDIR&quot; as the directory that it lives in. It is also possible to use the special options <i>--assume-prod</i> or <i>--assume-standby-mode</i>, if the mode found is not the one expected, a CRITICAL is emitted.</p>
<p>At least one warning or critical argument must be set.</p>
<p>This action requires the Date::Parse module.</p>
<p>For MRTG or simple output, returns the number of seconds.</p> <h3><b>cluster_id</b></h3>
<p>(&quot;symlink: check_postgres_cluster-id&quot;) Checks that the Database System Identifier provided by pg_controldata is the same as last time you checked. This must run on the same server as the database that is being checked (e.g. the -h flag will not work). Either the <i>--warning</i> or the <i>--critical</i> option should be given, but not both. The value of each one is the cluster identifier, an integer value. You can run with the special &quot;--critical=0&quot; option to find out an existing cluster identifier.</p>
<p>Example 1: Find the initial identifier</p>

<pre>  check_postgres_cluster_id --critical=0 --datadir=/var//lib/postgresql/9.0/main
</pre>
<p>Example 2: Make sure the cluster is the same and warn if not, using the result from above.</p>

<pre>  check_postgres_cluster_id  --critical=5633695740047915135
</pre>
<p>For MRTG output, returns a 1 or 0 indicating success of failure of the identifier to match. A identifier must be provided as the &quot;--mrtg&quot; argument. The fourth line always gives the current identifier.</p> <h3><b>commitratio</b></h3>
<p>(&quot;symlink: check_postgres_commitratio&quot;) Checks the commit ratio of all databases and complains when they are too low. There is no need to run this command more than once per database cluster. Databases can be filtered with the <i>--include</i> and <i>--exclude</i> options. See the &quot;BASIC FILTERING&quot; section for more details. They can also be filtered by the owner of the database with the <i>--includeuser</i> and <i>--excludeuser</i> options. See the &quot;USER NAME FILTERING&quot; section for more details.</p>
<p>The warning and critical options should be specified as percentages. There are not defaults for this action: the warning and critical must be specified. The warning value cannot be greater than the critical value. The output returns all databases sorted by commitratio, smallest first.</p>
<p>Example: Warn if any database on host flagg is less than 90% in commitratio, and critical if less then 80%.</p>

<pre>  check_postgres_database_commitratio --host=flagg --warning='90%' --critical='80%'
</pre>
<p>For MRTG output, returns the percentage of the database with the smallest commitratio on the first line, and the name of the database on the fourth line.</p> <h3><b>connection</b></h3>
<p>(&quot;symlink: check_postgres_connection&quot;) Simply connects, issues a 'SELECT <b>version()</b>', and leaves. Takes no <i>--warning</i> or <i>--critical</i> options.</p>
<p>For MRTG output, simply outputs a 1 (good connection) or a 0 (bad connection) on the first line.</p> <h3><b>custom_query</b></h3>
<p>(&quot;symlink: check_postgres_custom_query&quot;) Runs a custom query of your choosing, and parses the results. The query itself is passed in through the &quot;query&quot; argument, and should be kept as simple as possible. If at all possible, wrap it in a view or a function to keep things easier to manage. The query should return one or two columns. It is required that one of the columns be named &quot;result&quot; and is the item that will be checked against your warning and critical values. The second column is for the performance data and any name can be used: this will be the 'value' inside the performance data section.</p>
<p>At least one warning or critical argument must be specified. What these are set to depends on the type of query you are running. There are four types of custom_queries that can be run, specified by the &quot;valtype&quot; argument. If none is specified, this action defaults to 'integer'. The four types are:</p>
<p><b>integer</b>: Does a simple integer comparison. The first column should be a simple integer, and the warning and critical values should be the same.</p>
<p><b>string</b>: The warning and critical are strings, and are triggered only if the value in the first column matches it exactly. This is case-sensitive.</p>
<p><b>time</b>: The warning and the critical are times, and can have units of seconds, minutes, hours, or days. Each may be written singular or abbreviated to just the first letter. If no units are given, seconds are assumed. The first column should be an integer representing the number of seconds to check.</p>
<p><b>size</b>: The warning and the critical are sizes, and can have units of bytes, kilobytes, megabytes, gigabytes, terabytes, or exabytes. Each may be abbreviated to the first letter. If no units are given, bytes are assumed. The first column should be an integer representing the number of bytes to check.</p>
<p>Normally, an alert is triggered if the values returned are <b>greater than</b> or equal to the critical or warning value. However, an option of <i>--reverse</i> will trigger the alert if the returned value is <b>lower than</b> or equal to the critical or warning value.</p>
<p>Example 1: Warn if any relation over 100 pages is named &quot;rad&quot;, put the number of pages inside the performance data section.</p>

<pre>  check_postgres_custom_query --valtype=string -w &quot;rad&quot; --query=
    &quot;SELECT relname AS result, relpages AS pages FROM pg_class WHERE relpages &gt; 100&quot;
</pre>
<p>Example 2: Give a critical if the &quot;foobar&quot; function returns a number over 5MB:</p>

<pre>  check_postgres_custom_query --critical='5MB'--valtype=size --query=&quot;SELECT foobar() AS result&quot;
</pre>
<p>Example 2: Warn if the function &quot;snazzo&quot; returns less than 42:</p>

<pre>  check_postgres_custom_query --critical=42 --query=&quot;SELECT snazzo() AS result&quot; --reverse
</pre>
<p>If you come up with a useful custom_query, consider sending in a patch to this program to make it into a standard action that other people can use.</p>
<p>This action does not support MRTG or simple output yet.</p> <h3><b>database_size</b></h3>
<p>(&quot;symlink: check_postgres_database_size&quot;) Checks the size of all databases and complains when they are too big. There is no need to run this command more than once per database cluster. Databases can be filtered with the <i>--include</i> and <i>--exclude</i> options. See the &quot;BASIC FILTERING&quot; section for more details. They can also be filtered by the owner of the database with the <i>--includeuser</i> and <i>--excludeuser</i> options. See the &quot;USER NAME FILTERING&quot; section for more details.</p>
<p>The warning and critical options can be specified as bytes, kilobytes, megabytes, gigabytes, terabytes, or exabytes. Each may be abbreviated to the first letter as well. If no unit is given, the units are assumed to be bytes. There are not defaults for this action: the warning and critical must be specified. The warning value cannot be greater than the critical value. The output returns all databases sorted by size largest first, showing both raw bytes and a &quot;pretty&quot; version of the size.</p>
<p>Example 1: Warn if any database on host flagg is over 1 TB in size, and critical if over 1.1 TB.</p>

<pre>  check_postgres_database_size --host=flagg --warning='1 TB' --critical='1.1 t'
</pre>
<p>Example 2: Give a critical if the database template1 on port 5432 is over 10 MB.</p>

<pre>  check_postgres_database_size --port=5432 --include=template1 --warning='10MB' --critical='10MB'
</pre>
<p>Example 3: Give a warning if any database on host 'tardis' owned by the user 'tom' is over 5 GB</p>

<pre>  check_postgres_database_size --host=tardis --includeuser=tom --warning='5 GB' --critical='10 GB'
</pre>
<p>For MRTG output, returns the size in bytes of the largest database on the first line, and the name of the database on the fourth line.</p> <h3><b>dbstats</b></h3>
<p>(&quot;symlink: check_postgres_dbstats&quot;) Reports information from the pg_stat_database view, and outputs it in a Cacti-friendly manner. No other output is supported, as the output is informational and does not lend itself to alerts, such as used with Nagios. If no options are given, all databases are returned, one per line. You can include a specific database by use of the &quot;--include&quot; option, or you can use the &quot;--dbname&quot; option.</p>
<p>Eleven items are returned on each line, in the format name:value, separated by a single space. The items are:</p>
<dl> 
<dt>backends</dt> 
<dd>The number of currently running backends for this database.</dd> 
<dt>commits</dt> 
<dd>The total number of commits for this database since it was created or reset.</dd> 
<dt>rollbacks</dt> 
<dd>The total number of rollbacks for this database since it was created or reset.</dd> 
<dt>read</dt> 
<dd>The total number of disk blocks read.</dd> 
<dt>hit</dt> 
<dd>The total number of buffer hits.</dd> 
<dt>ret</dt> 
<dd>The total number of rows returned.</dd> 
<dt>fetch</dt> 
<dd>The total number of rows fetched.</dd> 
<dt>ins</dt> 
<dd>The total number of rows inserted.</dd> 
<dt>upd</dt> 
<dd>The total number of rows updated.</dd> 
<dt>del</dt> 
<dd>The total number of rows deleted.</dd> 
<dt>dbname</dt> 
<dd>The name of the database.</dd>
</dl>
<p>Note that ret, fetch, ins, upd, and del items will always be 0 if Postgres is version 8.2 or lower, as those stats were not available in those versions.</p>
<p>If the dbname argument is given, seven additional items are returned:</p>
<dl> 
<dt>idxscan</dt> 
<dd>Total number of user index scans.</dd> 
<dt>idxtupread</dt> 
<dd>Total number of user index entries returned.</dd> 
<dt>idxtupfetch</dt> 
<dd>Total number of rows fetched by simple user index scans.</dd> 
<dt>idxblksread</dt> 
<dd>Total number of disk blocks read for all user indexes.</dd> 
<dt>idxblkshit</dt> 
<dd>Total number of buffer hits for all user indexes.</dd> 
<dt>seqscan</dt> 
<dd>Total number of sequential scans against all user tables.</dd> 
<dt>seqtupread</dt> 
<dd>Total number of tuples returned from all user tables.</dd>
</dl>
<p>Example 1: Grab the stats for a database named &quot;products&quot; on host &quot;willow&quot;:</p>

<pre>  check_postgres_dbstats --dbhost willow --dbname products
</pre>
<p>The output returned will be like this (all on one line, not wrapped):</p>

<pre>    backends:82 commits:58374408 rollbacks:1651 read:268435543 hit:2920381758 idxscan:310931294 idxtupread:2777040927
    idxtupfetch:1840241349 idxblksread:62860110 idxblkshit:1107812216 seqscan:5085305 seqtupread:5370500520
    ret:0 fetch:0 ins:0 upd:0 del:0 dbname:willow
</pre> <h3><b>disabled_triggers</b></h3>
<p>(&quot;symlink: check_postgres_disabled_triggers&quot;) Checks on the number of disabled triggers inside the database. The <i>--warning</i> and <i>--critical</i> options are the number of such triggers found, and both default to &quot;1&quot;, as in normal usage having disabled triggers is a dangerous event. If the database being checked is 8.3 or higher, the check is for the number of triggers that are in a 'disabled' status (as opposed to being 'always' or 'replica'). The output will show the name of the table and the name of the trigger for each disabled trigger.</p>
<p>Example 1: Make sure that there are no disabled triggers</p>

<pre>  check_postgres_disabled_triggers
</pre>
<p>For MRTG output, returns the number of disabled triggers on the first line.</p> <h3><b>disk_space</b></h3>
<p>(&quot;symlink: check_postgres_disk_space&quot;) Checks on the available physical disk space used by Postgres. This action requires that you have the executable &quot;/bin/df&quot; available to report on disk sizes, and it also needs to be run as a superuser (either connecting directly or switching via <i>--role</i>), so it can examine the <b>data_directory</b> setting inside of Postgres. The <i>--warning</i> and <i>--critical</i> options are given in either sizes or percentages or both. If using sizes, the standard unit types are allowed: bytes, kilobytes, gigabytes, megabytes, gigabytes, terabytes, or exabytes. Each may be abbreviated to the first letter only; no units at all indicates 'bytes'. The default values are '90%' and '95%'.</p>
<p>This command checks the following things to determine all of the different physical disks being used by Postgres.</p>
<p><b>data_directory</b> - The disk that the main data directory is on.</p>
<p><b>log directory</b> - The disk that the log files are on.</p>
<p><b>WAL file directory</b> - The disk that the write-ahead logs are on (e.g. symlinked pg_xlog or pg_wal)</p>
<p><b>tablespaces</b> - Each tablespace that is on a separate disk.</p>
<p>The output shows the total size used and available on each disk, as well as the percentage, ordered by highest to lowest percentage used. Each item above maps to a file system: these can be included or excluded. See the &quot;BASIC FILTERING&quot; section for more details.</p>
<p>Example 1: Make sure that no file system is over 90% for the database on port 5432.</p>

<pre>  check_postgres_disk_space --port=5432 --warning='90%' --critical='90%'
</pre>
<p>Example 2: Check that all file systems starting with <i>/dev/sda</i> are smaller than 10 GB and 11 GB (warning and critical)</p>

<pre>  check_postgres_disk_space --port=5432 --warning='10 GB' --critical='11 GB' --include=&quot;~^/dev/sda&quot;
</pre>
<p>Example 4: Make sure that no file system is both over 50% <i>and</i> has over 15 GB</p>

<pre>  check_postgres_disk_space --critical='50% and 15 GB'
</pre>
<p>Example 5: Issue a warning if any file system is either over 70% full <i>or</i> has more than 1T</p>

<pre>  check_postgres_disk_space --warning='1T or 75'
</pre>
<p>For MRTG output, returns the size in bytes of the file system on the first line, and the name of the file system on the fourth line.</p> <h3><b>fsm_pages</b></h3>
<p>(&quot;symlink: check_postgres_fsm_pages&quot;) Checks how close a cluster is to the Postgres <b>max_fsm_pages</b> setting. This action will only work for databases of 8.2 or higher, and it requires the contrib module <b>pg_freespacemap</b> be installed. The <i>--warning</i> and <i>--critical</i> options should be expressed as percentages. The number of used pages in the free-space-map is determined by looking in the pg_freespacemap_relations view, and running a formula based on the formula used for outputting free-space-map pageslots in the vacuum verbose command. The default values are <b>85%</b> for the warning and <b>95%</b> for the critical.</p>
<p>Example 1: Give a warning when our cluster has used up 76% of the free-space pageslots, with pg_freespacemap installed in database robert</p>

<pre>  check_postgres_fsm_pages --dbname=robert --warning=&quot;76%&quot;
</pre>
<p>While you need to pass in the name of the database where pg_freespacemap is installed, you only need to run this check once per cluster. Also, checking this information does require obtaining special locks on the free-space-map, so it is recommend you do not run this check with short intervals.</p>
<p>For MRTG output, returns the percent of free-space-map on the first line, and the number of pages currently used on the second line.</p> <h3><b>fsm_relations</b></h3>
<p>(&quot;symlink: check_postgres_fsm_relations&quot;) Checks how close a cluster is to the Postgres <b>max_fsm_relations</b> setting. This action will only work for databases of 8.2 or higher, and it requires the contrib module <b>pg_freespacemap</b> be installed. The <i>--warning</i> and <i>--critical</i> options should be expressed as percentages. The number of used relations in the free-space-map is determined by looking in the pg_freespacemap_relations view. The default values are <b>85%</b> for the warning and <b>95%</b> for the critical.</p>
<p>Example 1: Give a warning when our cluster has used up 80% of the free-space relations, with pg_freespacemap installed in database dylan</p>

<pre>  check_postgres_fsm_relations --dbname=dylan --warning=&quot;75%&quot;
</pre>
<p>While you need to pass in the name of the database where pg_freespacemap is installed, you only need to run this check once per cluster. Also, checking this information does require obtaining special locks on the free-space-map, so it is recommend you do not run this check with short intervals.</p>
<p>For MRTG output, returns the percent of free-space-map on the first line, the number of relations currently used on the second line.</p> <h3><b>hitratio</b></h3>
<p>(&quot;symlink: check_postgres_hitratio&quot;) Checks the hit ratio of all databases and complains when they are too low. There is no need to run this command more than once per database cluster. Databases can be filtered with the <i>--include</i> and <i>--exclude</i> options. See the &quot;BASIC FILTERING&quot; section for more details. They can also be filtered by the owner of the database with the <i>--includeuser</i> and <i>--excludeuser</i> options. See the &quot;USER NAME FILTERING&quot; section for more details.</p>
<p>The warning and critical options should be specified as percentages. There are not defaults for this action: the warning and critical must be specified. The warning value cannot be greater than the critical value. The output returns all databases sorted by hitratio, smallest first.</p>
<p>Example: Warn if any database on host flagg is less than 90% in hitratio, and critical if less then 80%.</p>

<pre>  check_postgres_hitratio --host=flagg --warning='90%' --critical='80%'
</pre>
<p>For MRTG output, returns the percentage of the database with the smallest hitratio on the first line, and the name of the database on the fourth line.</p> <h3><b>hot_standby_delay</b></h3>
<p>(&quot;symlink: check_hot_standby_delay&quot;) Checks the streaming replication lag by computing the delta between the current xlog position of a master server and the replay location of a slave connected to it. The slave server must be in hot_standby (e.g. read only) mode, therefore the minimum version to use this action is Postgres 9.0. The <i>--warning</i> and <i>--critical</i> options are the delta between the xlog locations. Since these values are byte offsets in the WAL they should match the expected transaction volume of your application to prevent false positives or negatives.</p>
<p>The first &quot;--dbname&quot;, &quot;--host&quot;, and &quot;--port&quot;, etc. options are considered the master; the second belongs to the slave.</p>
<p>Byte values should be based on the volume of transactions needed to have the streaming replication disconnect from the master because of too much lag, determined by the Postgres configuration variable <b>wal_keep_segments</b>. For units of time, valid units are 'seconds', 'minutes', 'hours', or 'days'. Each may be written singular or abbreviated to just the first letter. When specifying both, in the form '<i>bytes</i> and <i>time</i>', both conditions must be true for the threshold to be met.</p>
<p>You must provide information on how to reach the databases by providing a comma separated list to the --dbhost and --dbport parameters, such as &quot;--dbport=5432,5543&quot;. If not given, the action fails.</p>
<p>Example 1: Warn a database with a local replica on port 5433 is behind on any xlog replay at all</p>

<pre>  check_hot_standby_delay --dbport=5432,5433 --warning='1'
</pre>
<p>Example 2: Give a critical if the last transaction replica1 receives is more than 10 minutes ago</p>

<pre>  check_hot_standby_delay --dbhost=master,replica1 --critical='10 min'
</pre>
<p>Example 3: Allow replica1 to be 1 WAL segment behind, if the master is momentarily seeing more activity than the streaming replication connection can handle, or 10 minutes behind, if the master is seeing very little activity and not processing any transactions, but not both, which would indicate a lasting problem with the replication connection.</p>

<pre>  check_hot_standby_delay --dbhost=master,replica1 --warning='1048576 and 2 min' --critical='16777216 and 10 min'
</pre> <h3><b>relation_size</b></h3> <h3><b>index_size</b></h3> <h3><b>table_size</b></h3> <h3><b>indexes_size</b></h3> <h3><b>total_relation_size</b></h3>
<p>(symlinks: &quot;check_postgres_relation_size&quot;, &quot;check_postgres_index_size&quot;, &quot;check_postgres_table_size&quot;, &quot;check_postgres_indexes_size&quot;, and &quot;check_postgres_total_relation_size&quot;)</p>
<p>The actions <b>relation_size</b> and <b>index_size</b> check for a relation (table, index, materialized view), respectively an index that has grown too big, using the <b>pg_relation_size()</b> function.</p>
<p>The action <b>table_size</b> checks tables and materialized views using <b>pg_table_size()</b>, i.e. including relation forks and TOAST table.</p>
<p>The action <b>indexes_size</b> checks tables and materialized views for the size of the attached indexes using <b>pg_indexes_size()</b>.</p>
<p>The action <b>total_relation_size</b> checks relations using <b>pg_total_relation_size()</b>, i.e. including relation forks, indexes and TOAST table.</p>
<p>Relations can be filtered with the <i>--include</i> and <i>--exclude</i> options. See the &quot;BASIC FILTERING&quot; section for more details. Relations can also be filtered by the user that owns them, by using the <i>--includeuser</i> and <i>--excludeuser</i> options. See the &quot;USER NAME FILTERING&quot; section for more details.</p>
<p>The values for the <i>--warning</i> and <i>--critical</i> options are file sizes, and may have units of bytes, kilobytes, megabytes, gigabytes, terabytes, or exabytes. Each can be abbreviated to the first letter. If no units are given, bytes are assumed. There are no default values: both the warning and the critical option must be given. The return text shows the size of the largest relation found.</p>
<p>If the <i>--showperf</i> option is enabled, <i>all</i> of the relations with their sizes will be given. To prevent this, it is recommended that you set the <i>--perflimit</i> option, which will cause the query to do a &quot;ORDER BY size DESC LIMIT (perflimit)&quot;.</p>
<p>Example 1: Give a critical if any table is larger than 600MB on host burrick.</p>

<pre>  check_postgres_table_size --critical='600 MB' --warning='600 MB' --host=burrick
</pre>
<p>Example 2: Warn if the table products is over 4 GB in size, and give a critical at 4.5 GB.</p>

<pre>  check_postgres_table_size --host=burrick --warning='4 GB' --critical='4.5 GB' --include=products
</pre>
<p>Example 3: Warn if any index not owned by postgres goes over 500 MB.</p>

<pre>  check_postgres_index_size --port=5432 --excludeuser=postgres -w 500MB -c 600MB
</pre>
<p>For MRTG output, returns the size in bytes of the largest relation, and the name of the database and relation as the fourth line.</p> <h3><b>last_analyze</b></h3> <h3><b>last_vacuum</b></h3> <h3><b>last_autoanalyze</b></h3> <h3><b>last_autovacuum</b></h3>
<p>(symlinks: &quot;check_postgres_last_analyze&quot;, &quot;check_postgres_last_vacuum&quot;, &quot;check_postgres_last_autoanalyze&quot;, and &quot;check_postgres_last_autovacuum&quot;) Checks how long it has been since vacuum (or analyze) was last run on each table in one or more databases. Use of these actions requires that the target database is version 8.3 or greater, or that the version is 8.2 and the configuration variable <b>stats_row_level</b> has been enabled. Tables can be filtered with the <i>--include</i> and <i>--exclude</i> options. See the &quot;BASIC FILTERING&quot; section for more details. Tables can also be filtered by their owner by use of the <i>--includeuser</i> and <i>--excludeuser</i> options. See the &quot;USER NAME FILTERING&quot; section for more details.</p>
<p>The units for <i>--warning</i> and <i>--critical</i> are specified as times. Valid units are seconds, minutes, hours, and days; all can be abbreviated to the first letter. If no units are given, 'seconds' are assumed. The default values are '1 day' and '2 days'. Please note that there are cases in which this field does not get automatically populated. If certain tables are giving you problems, make sure that they have dead rows to vacuum, or just exclude them from the test.</p>
<p>The schema named 'information_schema' is excluded from this test, as the only tables it contains are small and do not change.</p>
<p>Note that the non-'auto' versions will also check on the auto versions as well. In other words, using last_vacuum will report on the last vacuum, whether it was a normal vacuum, or one run by the autovacuum daemon.</p>
<p>Example 1: Warn if any table has not been vacuumed in 3 days, and give a critical at a week, for host wormwood</p>

<pre>  check_postgres_last_vacuum --host=wormwood --warning='3d' --critical='7d'
</pre>
<p>Example 2: Same as above, but skip tables belonging to the users 'eve' or 'mallory'</p>

<pre>  check_postgres_last_vacuum --host=wormwood --warning='3d' --critical='7d' --excludeuser=eve,mallory
</pre>
<p>For MRTG output, returns (on the first line) the LEAST amount of time in seconds since a table was last vacuumed or analyzed. The fourth line returns the name of the database and name of the table.</p> <h3><b>listener</b></h3>
<p>(&quot;symlink: check_postgres_listener&quot;) Confirm that someone is listening for one or more specific strings (using the LISTEN/NOTIFY system), by looking at the pg_listener table. Only one of warning or critical is needed. The format is a simple string representing the LISTEN target, or a tilde character followed by a string for a regular expression check. Note that this check will not work on versions of Postgres 9.0 or higher.</p>
<p>Example 1: Give a warning if nobody is listening for the string bucardo_mcp_ping on ports 5555 and 5556</p>

<pre>  check_postgres_listener --port=5555,5556 --warning=bucardo_mcp_ping
</pre>
<p>Example 2: Give a critical if there are no active LISTEN requests matching 'grimm' on database oskar</p>

<pre>  check_postgres_listener --db oskar --critical=~grimm
</pre>
<p>For MRTG output, returns a 1 or a 0 on the first, indicating success or failure. The name of the notice must be provided via the <i>--mrtg</i> option.</p> <h3><b>locks</b></h3>
<p>(&quot;symlink: check_postgres_locks&quot;) Check the total number of locks on one or more databases. There is no need to run this more than once per database cluster. Databases can be filtered with the <i>--include</i> and <i>--exclude</i> options. See the &quot;BASIC FILTERING&quot; section for more details.</p>
<p>The <i>--warning</i> and <i>--critical</i> options can be specified as simple numbers, which represent the total number of locks, or they can be broken down by type of lock. Valid lock names are 'total', 'waiting', or the name of a lock type used by Postgres. These names are case-insensitive and do not need the &quot;lock&quot; part on the end, so <b>exclusive</b> will match 'ExclusiveLock'. The format is name=number, with different items separated by colons or semicolons (or any other symbol).</p>
<p>Example 1: Warn if the number of locks is 100 or more, and critical if 200 or more, on host garrett</p>

<pre>  check_postgres_locks --host=garrett --warning=100 --critical=200
</pre>
<p>Example 2: On the host artemus, warn if 200 or more locks exist, and give a critical if over 250 total locks exist, or if over 20 exclusive locks exist, or if over 5 connections are waiting for a lock.</p>

<pre>  check_postgres_locks --host=artemus --warning=200 --critical=&quot;total=250:waiting=5:exclusive=20&quot;
</pre>
<p>For MRTG output, returns the number of locks on the first line, and the name of the database on the fourth line.</p> <h3><b>logfile</b></h3>
<p>(&quot;symlink: check_postgres_logfile&quot;) Ensures that the logfile is in the expected location and is being logged to. This action issues a command that throws an error on each database it is checking, and ensures that the message shows up in the logs. It scans the various log_* settings inside of Postgres to figure out where the logs should be. If you are using syslog, it does a rough (but not foolproof) scan of <i>/etc/syslog.conf</i>. Alternatively, you can provide the name of the logfile with the <i>--logfile</i> option. This is especially useful if the logs have a custom rotation scheme driven be an external program. The <b>--logfile</b> option supports the following escape characters: &quot;%Y %m %d %H&quot;, which represent the current year, month, date, and hour respectively. An error is always reported as critical unless the warning option has been passed in as a non-zero value. Other than that specific usage, the &quot;--warning&quot; and &quot;--critical&quot; options should <i>not</i> be used.</p>
<p>Example 1: On port 5432, ensure the logfile is being written to the file /home/greg/pg8.2.log</p>

<pre>  check_postgres_logfile --port=5432 --logfile=/home/greg/pg8.2.log
</pre>
<p>Example 2: Same as above, but raise a warning, not a critical</p>

<pre>  check_postgres_logfile --port=5432 --logfile=/home/greg/pg8.2.log -w 1
</pre>
<p>For MRTG output, returns a 1 or 0 on the first line, indicating success or failure. In case of a failure, the fourth line will provide more detail on the failure encountered.</p> <h3><b>new_version_bc</b></h3>
<p>(&quot;symlink: check_postgres_new_version_bc&quot;) Checks if a newer version of the Bucardo program is available. The current version is obtained by running &quot;bucardo_ctl --version&quot;. If a major upgrade is available, a warning is returned. If a revision upgrade is available, a critical is returned. (Bucardo is a master to slave, and master to master replication system for Postgres: see &lt;https://bucardo.org/&gt; for more information). See also the information on the &quot;--get_method&quot; option.</p> <h3><b>new_version_box</b></h3>
<p>(&quot;symlink: check_postgres_new_version_box&quot;) Checks if a newer version of the boxinfo program is available. The current version is obtained by running &quot;boxinfo.pl --version&quot;. If a major upgrade is available, a warning is returned. If a revision upgrade is available, a critical is returned. (boxinfo is a program for grabbing important information from a server and putting it into a HTML format: see &lt;https://bucardo.org/Boxinfo/&gt; for more information). See also the information on the &quot;--get_method&quot; option.</p> <h3><b>new_version_cp</b></h3>
<p>(&quot;symlink: check_postgres_new_version_cp&quot;) Checks if a newer version of this program (check_postgres) is available, by grabbing the version from a small text file on the main page of the home page for the project. Returns a warning if the returned version does not match the one you are running. Recommended interval to check is once a day. See also the information on the &quot;--get_method&quot; option.</p> <h3><b>new_version_pg</b></h3>
<p>(&quot;symlink: check_postgres_new_version_pg&quot;) Checks if a newer revision of Postgres exists for each database connected to. Note that this only checks for revision, e.g. going from 8.3.6 to 8.3.7. Revisions are always 100% binary compatible and involve no dump and restore to upgrade. Revisions are made to address bugs, so upgrading as soon as possible is always recommended. Returns a warning if you do not have the latest revision. It is recommended this check is run at least once a day. See also the information on the &quot;--get_method&quot; option.</p> <h3><b>new_version_tnm</b></h3>
<p>(&quot;symlink: check_postgres_new_version_tnm&quot;) Checks if a newer version of the tail_n_mail program is available. The current version is obtained by running &quot;tail_n_mail --version&quot;. If a major upgrade is available, a warning is returned. If a revision upgrade is available, a critical is returned. (tail_n_mail is a log monitoring tool that can send mail when interesting events appear in your Postgres logs. See: &lt;https://bucardo.org/tail_n_mail/&gt; for more information). See also the information on the &quot;--get_method&quot; option.</p> <h3><b>partman_premake</b></h3>
<p>(&quot;symlink: check_postgres_partman_premake&quot;) Checks if all partitions that <b>pg_parman</b>'s maintenance routine should have created are actually present. Monthly and daily intervals are supported.</p> <h3><b>pgb_pool_cl_active</b></h3> <h3><b>pgb_pool_cl_waiting</b></h3> <h3><b>pgb_pool_sv_active</b></h3> <h3><b>pgb_pool_sv_idle</b></h3> <h3><b>pgb_pool_sv_used</b></h3> <h3><b>pgb_pool_sv_tested</b></h3> <h3><b>pgb_pool_sv_login</b></h3> <h3><b>pgb_pool_maxwait</b></h3>
<p>(symlinks: &quot;check_postgres_pgb_pool_cl_active&quot;, &quot;check_postgres_pgb_pool_cl_waiting&quot;, &quot;check_postgres_pgb_pool_sv_active&quot;, &quot;check_postgres_pgb_pool_sv_idle&quot;, &quot;check_postgres_pgb_pool_sv_used&quot;, &quot;check_postgres_pgb_pool_sv_tested&quot;, &quot;check_postgres_pgb_pool_sv_login&quot;, and &quot;check_postgres_pgb_pool_maxwait&quot;)</p>
<p>Examines pgbouncer's pool statistics. Each pool has a set of &quot;client&quot; connections, referring to connections from external clients, and &quot;server&quot; connections, referring to connections to PostgreSQL itself. The related check_postgres actions are prefixed by &quot;cl_&quot; and &quot;sv_&quot;, respectively. Active client connections are those connections currently linked with an active server connection. Client connections may also be &quot;waiting&quot;, meaning they have not yet been allocated a server connection. Server connections are &quot;active&quot; (linked to a client), &quot;idle&quot; (standing by for a client connection to link with), &quot;used&quot; (just unlinked from a client, and not yet returned to the idle pool), &quot;tested&quot; (currently being tested) and &quot;login&quot; (in the process of logging in). The maxwait value shows how long in seconds the oldest waiting client connection has been waiting.</p> <h3><b>pgbouncer_backends</b></h3>
<p>(&quot;symlink: check_postgres_pgbouncer_backends&quot;) Checks the current number of connections for one or more databases through pgbouncer, and optionally compares it to the maximum allowed, which is determined by the pgbouncer configuration variable <b>max_client_conn</b>. The <i>--warning</i> and <i>--critical</i> options can take one of three forms. First, a simple number can be given, which represents the number of connections at which the alert will be given. This choice does not use the <b>max_connections</b> setting. Second, the percentage of available connections can be given. Third, a negative number can be given which represents the number of connections left until <b>max_connections</b> is reached. The default values for <i>--warning</i> and <i>--critical</i> are '90%' and '95%'. You can also filter the databases by use of the <i>--include</i> and <i>--exclude</i> options. See the &quot;BASIC FILTERING&quot; section for more details.</p>
<p>To view only non-idle processes, you can use the <i>--noidle</i> argument. Note that the user you are running as (either connecting directly or switching via <i>--role</i>) must be a superuser for this to work properly.</p>
<p>Example 1: Give a warning when the number of connections on host quirm reaches 120, and a critical if it reaches 150.</p>

<pre>  check_postgres_pgbouncer_backends --host=quirm --warning=120 --critical=150 -p 6432 -u pgbouncer
</pre>
<p>Example 2: Give a critical when we reach 75% of our max_connections setting on hosts lancre or lancre2.</p>

<pre>  check_postgres_pgbouncer_backends --warning='75%' --critical='75%' --host=lancre,lancre2 -p 6432 -u pgbouncer
</pre>
<p>Example 3: Give a warning when there are only 10 more connection slots left on host plasmid, and a critical when we have only 5 left.</p>

<pre>  check_postgres_pgbouncer_backends --warning=-10 --critical=-5 --host=plasmid -p 6432 -u pgbouncer
</pre>
<p>For MRTG output, the number of connections is reported on the first line, and the fourth line gives the name of the database, plus the current max_client_conn. If more than one database has been queried, the one with the highest number of connections is output.</p> <h3><b>pgbouncer_checksum</b></h3>
<p>(&quot;symlink: check_postgres_pgbouncer_checksum&quot;) Checks that all the pgBouncer settings are the same as last time you checked. This is done by generating a checksum of a sorted list of setting names and their values. Note that you shouldn't specify the database name, it will automatically default to pgbouncer. Either the <i>--warning</i> or the <i>--critical</i> option should be given, but not both. The value of each one is the checksum, a 32-character hexadecimal value. You can run with the special &quot;--critical=0&quot; option to find out an existing checksum.</p>
<p>This action requires the Digest::MD5 module.</p>
<p>Example 1: Find the initial checksum for pgbouncer configuration on port 6432 using the default user (usually postgres)</p>

<pre>  check_postgres_pgbouncer_checksum --port=6432 --critical=0
</pre>
<p>Example 2: Make sure no settings have changed and warn if so, using the checksum from above.</p>

<pre>  check_postgres_pgbouncer_checksum --port=6432 --warning=cd2f3b5e129dc2b4f5c0f6d8d2e64231
</pre>
<p>For MRTG output, returns a 1 or 0 indicating success of failure of the checksum to match. A checksum must be provided as the &quot;--mrtg&quot; argument. The fourth line always gives the current checksum.</p> <h3><b>pgbouncer_maxwait</b></h3>
<p>(&quot;symlink: check_postgres_pgbouncer_maxwait&quot;) Checks how long the first (oldest) client in the queue has been waiting, in seconds. If this starts increasing, then the current pool of servers does not handle requests quick enough. Reason may be either overloaded server or just too small of a pool_size setting in pbouncer config file. Databases can be filtered by use of the <i>--include</i> and <i>--exclude</i> options. See the &quot;BASIC FILTERING&quot; section for more details. The values or the <i>--warning</i> and <i>--critical</i> options are units of time, and must be provided (no default). Valid units are 'seconds', 'minutes', 'hours', or 'days'. Each may be written singular or abbreviated to just the first letter. If no units are given, the units are assumed to be seconds.</p>
<p>This action requires Postgres 8.3 or better.</p>
<p>Example 1: Give a critical if any transaction has been open for more than 10 minutes:</p>

<pre>  check_postgres_pgbouncer_maxwait -p 6432 -u pgbouncer --critical='10 minutes'
</pre>
<p>For MRTG output, returns the maximum time in seconds a transaction has been open on the first line. The fourth line gives the name of the database.</p> <h3><b>pgagent_jobs</b></h3>
<p>(&quot;symlink: check_postgres_pgagent_jobs&quot;) Checks that all the pgAgent jobs that have executed in the preceding interval of time have succeeded. This is done by checking for any steps that have a non-zero result.</p>
<p>Either &quot;--warning&quot; or &quot;--critical&quot;, or both, may be specified as times, and jobs will be checked for failures withing the specified periods of time before the current time. Valid units are seconds, minutes, hours, and days; all can be abbreviated to the first letter. If no units are given, 'seconds' are assumed.</p>
<p>Example 1: Give a critical when any jobs executed in the last day have failed.</p>

<pre>  check_postgres_pgagent_jobs --critical=1d
</pre>
<p>Example 2: Give a warning when any jobs executed in the last week have failed.</p>

<pre>  check_postgres_pgagent_jobs --warning=7d
</pre>
<p>Example 3: Give a critical for jobs that have failed in the last 2 hours and a warning for jobs that have failed in the last 4 hours:</p>

<pre>  check_postgres_pgagent_jobs --critical=2h --warning=4h
</pre> <h3><b>prepared_txns</b></h3>
<p>(&quot;symlink: check_postgres_prepared_txns&quot;) Check on the age of any existing prepared transactions. Note that most people will NOT use prepared transactions, as they are part of two-part commit and complicated to maintain. They should also not be confused with prepared STATEMENTS, which is what most people think of when they hear prepare. The default value for a warning is 1 second, to detect any use of prepared transactions, which is probably a mistake on most systems. Warning and critical are the number of seconds a prepared transaction has been open before an alert is given.</p>
<p>Example 1: Give a warning on detecting any prepared transactions:</p>

<pre>  check_postgres_prepared_txns -w 0
</pre>
<p>Example 2: Give a critical if any prepared transaction has been open longer than 10 seconds, but allow up to 360 seconds for the database 'shrike':</p>

<pre>  check_postgres_prepared_txns --critical=10 --exclude=shrike
  check_postgres_prepared_txns --critical=360 --include=shrike
</pre>
<p>For MRTG output, returns the number of seconds the oldest transaction has been open as the first line, and which database is came from as the final line.</p> <h3><b>query_runtime</b></h3>
<p>(&quot;symlink: check_postgres_query_runtime&quot;) Checks how long a specific query takes to run, by executing a &quot;EXPLAIN ANALYZE&quot; against it. The <i>--warning</i> and <i>--critical</i> options are the maximum amount of time the query should take. Valid units are seconds, minutes, and hours; any can be abbreviated to the first letter. If no units are given, 'seconds' are assumed. Both the warning and the critical option must be given. The name of the view or function to be run must be passed in to the <i>--queryname</i> option. It must consist of a single word (or schema.word), with optional parens at the end.</p>
<p>Example 1: Give a critical if the function named &quot;speedtest&quot; fails to run in 10 seconds or less.</p>

<pre>  check_postgres_query_runtime --queryname='speedtest()' --critical=10 --warning=10
</pre>
<p>For MRTG output, reports the time in seconds for the query to complete on the first line. The fourth line lists the database.</p> <h3><b>query_time</b></h3>
<p>(&quot;symlink: check_postgres_query_time&quot;) Checks the length of running queries on one or more databases. There is no need to run this more than once on the same database cluster. Note that this already excludes queries that are &quot;idle in transaction&quot;. Databases can be filtered by using the <i>--include</i> and <i>--exclude</i> options. See the &quot;BASIC FILTERING&quot; section for more details. You can also filter on the user running the query with the <i>--includeuser</i> and <i>--excludeuser</i> options. See the &quot;USER NAME FILTERING&quot; section for more details.</p>
<p>The values for the <i>--warning</i> and <i>--critical</i> options are amounts of time, and at least one must be provided (no defaults). Valid units are 'seconds', 'minutes', 'hours', or 'days'. Each may be written singular or abbreviated to just the first letter. If no units are given, the unit is assumed to be seconds.</p>
<p>This action requires Postgres 8.1 or better.</p>
<p>Example 1: Give a warning if any query has been running longer than 3 minutes, and a critical if longer than 5 minutes.</p>

<pre>  check_postgres_query_time --port=5432 --warning='3 minutes' --critical='5 minutes'
</pre>
<p>Example 2: Using default values (2 and 5 minutes), check all databases except those starting with 'template'.</p>

<pre>  check_postgres_query_time --port=5432 --exclude=~^template
</pre>
<p>Example 3: Warn if user 'don' has a query running over 20 seconds</p>

<pre>  check_postgres_query_time --port=5432 --includeuser=don --warning=20s
</pre>
<p>For MRTG output, returns the length in seconds of the longest running query on the first line. The fourth line gives the name of the database.</p> <h3><b>replicate_row</b></h3>
<p>(&quot;symlink: check_postgres_replicate_row&quot;) Checks that master-slave replication is working to one or more slaves.</p>
<p>The first &quot;--dbname&quot;, &quot;--host&quot;, and &quot;--port&quot;, etc. options are considered the master; subsequent uses are the slaves. The values or the <i>--warning</i> and <i>--critical</i> options are units of time, and at least one must be provided (no defaults). Valid units are 'seconds', 'minutes', 'hours', or 'days'. Each may be written singular or abbreviated to just the first letter. If no units are given, the units are assumed to be seconds.</p>
<p>This check updates a single row on the master, and then measures how long it takes to be applied to the slaves. To do this, you need to pick a table that is being replicated, then find a row that can be changed, and is not going to be changed by any other process. A specific column of this row will be changed from one value to another. All of this is fed to the &quot;repinfo&quot; option, and should contain the following options, separated by commas: table name, primary key, key id, column, first value, second value.</p>
<p>Example 1: Slony is replicating a table named 'orders' from host 'alpha' to host 'beta', in the database 'sales'. The primary key of the table is named id, and we are going to test the row with an id of 3 (which is historical and never changed). There is a column named 'salesrep' that we are going to toggle from a value of 'slon' to 'nols' to check on the replication. We want to throw a warning if the replication does not happen within 10 seconds.</p>

<pre>  check_postgres_replicate_row --host=alpha --dbname=sales --host=beta
  --dbname=sales --warning=10 --repinfo=orders,id,3,salesrep,slon,nols
</pre>
<p>Example 2: Bucardo is replicating a table named 'receipt' from host 'green' to hosts 'red', 'blue', and 'yellow'. The database for both sides is 'public'. The slave databases are running on port 5455. The primary key is named 'receipt_id', the row we want to use has a value of 9, and the column we want to change for the test is called 'zone'. We'll toggle between 'north' and 'south' for the value of this column, and throw a critical if the change is not on all three slaves within 5 seconds.</p>

<pre> check_postgres_replicate_row --host=green --port=5455 --host=red,blue,yellow
  --critical=5 --repinfo=receipt,receipt_id,9,zone,north,south
</pre>
<p>For MRTG output, returns on the first line the time in seconds the replication takes to finish. The maximum time is set to 4 minutes 30 seconds: if no replication has taken place in that long a time, an error is thrown.</p> <h3><b>replication_slots</b></h3>
<p>(&quot;symlink: check_postgres_replication_slots&quot;) Check the quantity of WAL retained for any replication slots in the target database cluster. This is handy for monitoring environments where all WAL archiving and replication is taking place over replication slots.</p>
<p>Warning and critical are total bytes retained for the slot. E.g:</p>

<pre>  check_postgres_replication_slots --port=5432 --host=yellow -warning=32M -critical=64M
</pre>
<p>Specific named slots can be monitored using --include/--exclude</p> <h3><b>same_schema</b></h3>
<p>(&quot;symlink: check_postgres_same_schema&quot;) Verifies that two or more databases are identical as far as their schema (but not the data within). Unlike most other actions, this has no warning or critical criteria - the databases are either in sync, or are not. If they are different, a detailed list of the differences is presented.</p>
<p>You may want to exclude or filter out certain differences. The way to do this is to add strings to the &quot;--filter&quot; option. To exclude a type of object, use &quot;noname&quot;, where 'name' is the type of object, for example, &quot;noschema&quot;. To exclude objects of a certain type by a regular expression against their name, use &quot;noname=regex&quot;. See the examples below for a better understanding.</p>
<p>The types of objects that can be filtered include:</p>
<dl> 
<dt>user</dt> 
 
<dt>schema</dt> 
 
<dt>table</dt> 
 
<dt>view</dt> 
 
<dt>index</dt> 
 
<dt>sequence</dt> 
 
<dt>constraint</dt> 
 
<dt>trigger</dt> 
 
<dt>function</dt> 

</dl>
<p>The filter option &quot;noposition&quot; prevents verification of the position of columns within a table.</p>
<p>The filter option &quot;nofuncbody&quot; prevents comparison of the bodies of all functions.</p>
<p>The filter option &quot;noperm&quot; prevents comparison of object permissions.</p>
<p>To provide the second database, just append the differences to the first one by a call to the appropriate connection argument. For example, to compare databases on hosts alpha and bravo, use &quot;--dbhost=alpha,bravo&quot;. Also see the examples below.</p>
<p>If only a single host is given, it is assumed we are doing a &quot;time-based&quot; report. The first time this is run a snapshot of all the items in the database is saved to a local file. When you run it again, that snapshot is read in and becomes &quot;database #2&quot; and is compared to the current database.</p>
<p>To replace the old stored file with the new version, use the --replace argument.</p>
<p>If you need to write the stored file to a specific directory, use the --audit-file-dir argument.</p>
<p>To avoid false positives on value based checks caused by replication lag on asynchronous replicas, use the <i>--assume-async</i> option.</p>
<p>To enable snapshots at various points in time, you can use the &quot;--suffix&quot; argument to make the filenames unique to each run. See the examples below.</p>
<p>Example 1: Verify that two databases on hosts star and line are the same:</p>

<pre>  check_postgres_same_schema --dbhost=star,line
</pre>
<p>Example 2: Same as before, but exclude any triggers with &quot;slony&quot; in their name</p>

<pre>  check_postgres_same_schema --dbhost=star,line --filter=&quot;notrigger=slony&quot;
</pre>
<p>Example 3: Same as before, but also exclude all indexes</p>

<pre>  check_postgres_same_schema --dbhost=star,line --filter=&quot;notrigger=slony noindexes&quot;
</pre>
<p>Example 4: Check differences for the database &quot;battlestar&quot; on different ports</p>

<pre>  check_postgres_same_schema --dbname=battlestar --dbport=5432,5544
</pre>
<p>Example 5: Create a daily and weekly snapshot file</p>

<pre>  check_postgres_same_schema --dbname=cylon --suffix=daily
  check_postgres_same_schema --dbname=cylon --suffix=weekly
</pre>
<p>Example 6: Run a historical comparison, then replace the file</p>

<pre>  check_postgres_same_schema --dbname=cylon --suffix=daily --replace
</pre>
<p>Example 7: Verify that two databases on hosts star and line are the same, excluding value data (i.e. sequence last_val):</p>

<pre>  check_postgres_same_schema --dbhost=star,line --assume-async
</pre> <h3><b>sequence</b></h3>
<p>(&quot;symlink: check_postgres_sequence&quot;) Checks how much room is left on all sequences in the database. This is measured as the percent of total possible values that have been used for each sequence. The <i>--warning</i> and <i>--critical</i> options should be expressed as percentages. The default values are <b>85%</b> for the warning and <b>95%</b> for the critical. You may use --include and --exclude to control which sequences are to be checked. Note that this check does account for unusual <b>minvalue</b> and <b>increment by</b> values. By default it does not care if the sequence is set to cycle or not, and by passing <i>--skipcycled</i> sequenced set to cycle are reported with 0% usage.</p>
<p>The output for Nagios gives the name of the sequence, the percentage used, and the number of 'calls' left, indicating how many more times nextval can be called on that sequence before running into the maximum value.</p>
<p>The output for MRTG returns the highest percentage across all sequences on the first line, and the name of each sequence with that percentage on the fourth line, separated by a &quot;|&quot; (pipe) if there are more than one sequence at that percentage.</p>
<p>Example 1: Give a warning if any sequences are approaching 95% full.</p>

<pre>  check_postgres_sequence --dbport=5432 --warning=95%
</pre>
<p>Example 2: Check that the sequence named &quot;orders_id_seq&quot; is not more than half full.</p>

<pre>  check_postgres_sequence --dbport=5432 --critical=50% --include=orders_id_seq
</pre> <h3><b>settings_checksum</b></h3>
<p>(&quot;symlink: check_postgres_settings_checksum&quot;) Checks that all the Postgres settings are the same as last time you checked. This is done by generating a checksum of a sorted list of setting names and their values. Note that different users in the same database may have different checksums, due to ALTER USER usage, and due to the fact that superusers see more settings than ordinary users. Either the <i>--warning</i> or the <i>--critical</i> option should be given, but not both. The value of each one is the checksum, a 32-character hexadecimal value. You can run with the special &quot;--critical=0&quot; option to find out an existing checksum.</p>
<p>This action requires the Digest::MD5 module.</p>
<p>Example 1: Find the initial checksum for the database on port 5555 using the default user (usually postgres)</p>

<pre>  check_postgres_settings_checksum --port=5555 --critical=0
</pre>
<p>Example 2: Make sure no settings have changed and warn if so, using the checksum from above.</p>

<pre>  check_postgres_settings_checksum --port=5555 --warning=cd2f3b5e129dc2b4f5c0f6d8d2e64231
</pre>
<p>For MRTG output, returns a 1 or 0 indicating success of failure of the checksum to match. A checksum must be provided as the &quot;--mrtg&quot; argument. The fourth line always gives the current checksum.</p> <h3><b>slony_status</b></h3>
<p>(&quot;symlink: check_postgres_slony_status&quot;) Checks in the status of a Slony cluster by looking at the results of Slony's sl_status view. This is returned as the number of seconds of &quot;lag time&quot;. The <i>--warning</i> and <i>--critical</i> options should be expressed as times. The default values are <b>60 seconds</b> for the warning and <b>300 seconds</b> for the critical.</p>
<p>The optional argument <i>--schema</i> indicated the schema that Slony is installed under. If it is not given, the schema will be determined automatically each time this check is run.</p>
<p>Example 1: Give a warning if any Slony is lagged by more than 20 seconds</p>

<pre>  check_postgres_slony_status --warning 20
</pre>
<p>Example 2: Give a critical if Slony, installed under the schema &quot;_slony&quot;, is over 10 minutes lagged</p>

<pre>  check_postgres_slony_status --schema=_slony --critical=600
</pre> <h3><b>timesync</b></h3>
<p>(&quot;symlink: check_postgres_timesync&quot;) Compares the local system time with the time reported by one or more databases. The <i>--warning</i> and <i>--critical</i> options represent the number of seconds between the two systems before an alert is given. If neither is specified, the default values are used, which are '2' and '5'. The warning value cannot be greater than the critical value. Due to the non-exact nature of this test, values of '0' or '1' are not recommended.</p>
<p>The string returned shows the time difference as well as the time on each side written out.</p>
<p>Example 1: Check that databases on hosts ankh, morpork, and klatch are no more than 3 seconds off from the local time:</p>

<pre>  check_postgres_timesync --host=ankh,morpork,klatch --critical=3
</pre>
<p>For MRTG output, returns one the first line the number of seconds difference between the local time and the database time. The fourth line returns the name of the database.</p> <h3><b>txn_idle</b></h3>
<p>(&quot;symlink: check_postgres_txn_idle&quot;) Checks the number and duration of &quot;idle in transaction&quot; queries on one or more databases. There is no need to run this more than once on the same database cluster. Databases can be filtered by using the <i>--include</i> and <i>--exclude</i> options. See the &quot;BASIC FILTERING&quot; section below for more details.</p>
<p>The <i>--warning</i> and <i>--critical</i> options are given as units of time, signed integers, or integers for units of time, and at least one must be provided (there are no defaults). Valid units are 'seconds', 'minutes', 'hours', or 'days'. Each may be written singular or abbreviated to just the first letter. If no units are given and the numbers are unsigned, the units are assumed to be seconds.</p>
<p>This action requires Postgres 8.3 or better.</p>
<p>As of PostgreSQL 10, you can just GRANT <i>pg_read_all_stats</i> to an unprivileged user account. In all earlier versions, superuser privileges are required to see the queries of all users in the system; UNKNOWN is returned if queries cannot be checked. To only include queries by the connecting user, use <i>--includeuser</i>.</p>
<p>Example 1: Give a warning if any connection has been idle in transaction for more than 15 seconds:</p>

<pre>  check_postgres_txn_idle --port=5432 --warning='15 seconds'
</pre>
<p>Example 2: Give a warning if there are 50 or more transactions</p>

<pre>  check_postgres_txn_idle --port=5432 --warning='+50'
</pre>
<p>Example 3: Give a critical if 5 or more connections have been idle in transaction for more than 10 seconds:</p>

<pre>  check_postgres_txn_idle --port=5432 --critical='5 for 10 seconds'
</pre>
<p>For MRTG output, returns the time in seconds the longest idle transaction has been running. The fourth line returns the name of the database and other information about the longest transaction.</p> <h3><b>txn_time</b></h3>
<p>(&quot;symlink: check_postgres_txn_time&quot;) Checks the length of open transactions on one or more databases. There is no need to run this command more than once per database cluster. Databases can be filtered by use of the <i>--include</i> and <i>--exclude</i> options. See the &quot;BASIC FILTERING&quot; section for more details. The owner of the transaction can also be filtered, by use of the <i>--includeuser</i> and <i>--excludeuser</i> options. See the &quot;USER NAME FILTERING&quot; section for more details.</p>
<p>The values or the <i>--warning</i> and <i>--critical</i> options are units of time, and at least one must be provided (no default). Valid units are 'seconds', 'minutes', 'hours', or 'days'. Each may be written singular or abbreviated to just the first letter. If no units are given, the units are assumed to be seconds.</p>
<p>This action requires Postgres 8.3 or better.</p>
<p>Example 1: Give a critical if any transaction has been open for more than 10 minutes:</p>

<pre>  check_postgres_txn_time --port=5432 --critical='10 minutes'
</pre>
<p>Example 1: Warn if user 'warehouse' has a transaction open over 30 seconds</p>

<pre>  check_postgres_txn_time --port-5432 --warning=30s --includeuser=warehouse
</pre>
<p>For MRTG output, returns the maximum time in seconds a transaction has been open on the first line. The fourth line gives the name of the database.</p> <h3><b>txn_wraparound</b></h3>
<p>(&quot;symlink: check_postgres_txn_wraparound&quot;) Checks how close to transaction wraparound one or more databases are getting. The <i>--warning</i> and <i>--critical</i> options indicate the number of transactions done, and must be a positive integer. If either option is not given, the default values of 1.3 and 1.4 billion are used. There is no need to run this command more than once per database cluster. For a more detailed discussion of what this number represents and what to do about it, please visit the page &lt;https://www.postgresql.org/docs/current/static/routine-vacuuming.html#VACUUM-FOR-WRAPAROUND&gt;</p>
<p>The warning and critical values can have underscores in the number for legibility, as Perl does.</p>
<p>Example 1: Check the default values for the localhost database</p>

<pre>  check_postgres_txn_wraparound --host=localhost
</pre>
<p>Example 2: Check port 6000 and give a critical when 1.7 billion transactions are hit:</p>

<pre>  check_postgres_txn_wraparound --port=6000 --critical=1_700_000_000
</pre>
<p>For MRTG output, returns the highest number of transactions for all databases on line one, while line 4 indicates which database it is.</p> <h3><b>version</b></h3>
<p>(&quot;symlink: check_postgres_version&quot;) Checks that the required version of Postgres is running. The <i>--warning</i> and <i>--critical</i> options (only one is required) must be of the format <b>X.Y</b> or <b>X.Y.Z</b> where <b>X</b> is the major version number, <b>Y</b> is the minor version number, and <b>Z</b> is the revision.</p>
<p>Example 1: Give a warning if the database on port 5678 is not version 8.4.10:</p>

<pre>  check_postgres_version --port=5678 -w=8.4.10
</pre>
<p>Example 2: Give a warning if any databases on hosts valley,grain, or sunshine is not 8.3:</p>

<pre>  check_postgres_version -H valley,grain,sunshine --critical=8.3
</pre>
<p>For MRTG output, reports a 1 or a 0 indicating success or failure on the first line. The fourth line indicates the current version. The version must be provided via the &quot;--mrtg&quot; option.</p> <h3><b>wal_files</b></h3>
<p>(&quot;symlink: check_postgres_wal_files&quot;) Checks how many WAL files exist in the <i>pg_xlog</i> directory (PostgreSQL 10 and later&quot; <i>pg_wal</i>), which is found off of your <b>data_directory</b>, sometimes as a symlink to another physical disk for performance reasons. If the <i>--lsfunc</i> option is not used then this action must be run as a superuser, in order to access the contents of the <i>pg_xlog</i> directory. The minimum version to use this action is Postgres 8.1. The <i>--warning</i> and <i>--critical</i> options are simply the number of files in the <i>pg_xlog</i> directory. What number to set this to will vary, but a general guideline is to put a number slightly higher than what is normally there, to catch problems early.</p>
<p>Normally, WAL files are closed and then re-used, but a long-running open transaction, or a faulty <b>archive_command</b> script, may cause Postgres to create too many files. Ultimately, this will cause the disk they are on to run out of space, at which point Postgres will shut down.</p>
<p>To avoid connecting as a database superuser, a wrapper function around pg_ls_dir() should be defined as a superuser with SECURITY DEFINER, and the <i>--lsfunc</i> option used. This example function, if defined by a superuser, will allow the script to connect as a normal user <i>nagios</i> with <i>--lsfunc=ls_xlog_dir</i></p>

<pre>  BEGIN;
  CREATE FUNCTION ls_xlog_dir()
      RETURNS SETOF TEXT
      AS $$ SELECT pg_ls_dir('pg_xlog') $$
      LANGUAGE SQL
      SECURITY DEFINER;
  REVOKE ALL ON FUNCTION ls_xlog_dir() FROM PUBLIC;
  GRANT EXECUTE ON FUNCTION ls_xlog_dir() to nagios;
  COMMIT;
</pre>
<p>Example 1: Check that the number of ready WAL files is 10 or less on host &quot;pluto&quot;, using a wrapper function &quot;ls_xlog_dir&quot; to avoid the need for superuser permissions</p>

<pre>  check_postgres_archive_ready --host=pluto --critical=10 --lsfunc=ls_xlog_dir
</pre>
<p>For MRTG output, reports the number of WAL files on line 1.</p> <h3><b>rebuild_symlinks</b></h3> <h3><b>rebuild_symlinks_force</b></h3>
<p>This action requires no other arguments, and does not connect to any databases, but simply creates symlinks in the current directory for each action, in the form <b>check_postgres_&lt;action_name&gt;</b>. If the file already exists, it will not be overwritten. If the action is rebuild_symlinks_force, then symlinks will be overwritten. The option --symlinks is a shorter way of saying --action=rebuild_symlinks</p> <h2>BASIC FILTERING</h2>
<p>The options <i>--include</i> and <i>--exclude</i> can be combined to limit which things are checked, depending on the action. The name of the database can be filtered when using the following actions: backends, database_size, locks, query_time, txn_idle, and txn_time. The name of a relation can be filtered when using the following actions: bloat, index_size, table_size, relation_size, last_vacuum, last_autovacuum, last_analyze, and last_autoanalyze. The name of a setting can be filtered when using the settings_checksum action. The name of a file system can be filtered when using the disk_space action.</p>
<p>If only an include option is given, then ONLY those entries that match will be checked. However, if given both exclude and include, the exclusion is done first, and the inclusion after, to reinstate things that may have been excluded. Both <i>--include</i> and <i>--exclude</i> can be given multiple times, and/or as comma-separated lists. A leading tilde will match the following word as a regular expression.</p>
<p>To match a schema, end the search term with a single period. Leading tildes can be used for schemas as well.</p>
<p>Be careful when using filtering: an inclusion rule on the backends, for example, may report no problems not only because the matching database had no backends, but because you misspelled the name of the database!</p>
<p>Examples:</p>
<p>Only checks items named pg_class:</p>

<pre> --include=pg_class
</pre>
<p>Only checks items containing the letters 'pg_':</p>

<pre> --include=~pg_
</pre>
<p>Only check items beginning with 'pg_':</p>

<pre> --include=~^pg_
</pre>
<p>Exclude the item named 'test':</p>

<pre> --exclude=test
</pre>
<p>Exclude all items containing the letters 'test:</p>

<pre> --exclude=~test
</pre>
<p>Exclude all items in the schema 'pg_catalog':</p>

<pre> --exclude='pg_catalog.'
</pre>
<p>Exclude all items in the 'pg_temp_nnn' per-session temporary schemas:</p>

<pre> --exclude=~^pg_temp_.
</pre>
<p>Exclude all items containing the letters 'ace', but allow the item 'faceoff':</p>

<pre> --exclude=~ace --include=faceoff
</pre>
<p>Exclude all items which start with the letters 'pg_', which contain the letters 'slon', or which are named 'sql_settings' or 'green'. Specifically check items with the letters 'prod' in their names, and always check the item named 'pg_relname':</p>

<pre> --exclude=~^pg_,~slon,sql_settings --exclude=green --include=~prod,pg_relname
</pre> <h2>USER NAME FILTERING</h2>
<p>The options <i>--includeuser</i> and <i>--excludeuser</i> can be used on some actions to only examine database objects owned by (or not owned by) one or more users. An <i>--includeuser</i> option always trumps an <i>--excludeuser</i> option. You can give each option more than once for multiple users, or you can give a comma-separated list. The actions that currently use these options are:</p>
<dl> 
<dt>database_size</dt> 
 
<dt>last_analyze</dt> 
 
<dt>last_autoanalyze</dt> 
 
<dt>last_vacuum</dt> 
 
<dt>last_autovacuum</dt> 
 
<dt>query_time</dt> 
 
<dt>relation_size</dt> 
 
<dt>txn_time</dt> 

</dl>
<p>Examples:</p>
<p>Only check items owned by the user named greg:</p>

<pre> --includeuser=greg
</pre>
<p>Only check items owned by either watson or crick:</p>

<pre> --includeuser=watson,crick
</pre>
<p>Only check items owned by crick,franklin, watson, or wilkins:</p>

<pre> --includeuser=watson --includeuser=franklin --includeuser=crick,wilkins
</pre>
<p>Check all items except for those belonging to the user scott:</p>

<pre> --excludeuser=scott
</pre> <h2>TEST MODE</h2>
<p>To help in setting things up, this program can be run in a &quot;test mode&quot; by specifying the <i>--test</i> option. This will perform some basic tests to make sure that the databases can be contacted, and that certain per-action prerequisites are met, such as whether the user is a superuser, if the version of Postgres is new enough, and if stats_row_level is enabled.</p> <h2>FILES</h2>
<p>In addition to command-line configurations, you can put any options inside of a file. The file <i>.check_postgresrc</i> in the current directory will be used if found. If not found, then the file <i>~/.check_postgresrc</i> will be used. Finally, the file <i>/etc/check_postgresrc</i> will be used if available. The format of the file is option = value, one per line. Any line starting with a '#' will be skipped. Any values loaded from a check_postgresrc file will be overwritten by command-line options. All check_postgresrc files can be ignored by supplying a &quot;--no-checkpostgresrc&quot; argument.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>The environment variable <i>$ENV</i><i>{HOME}</i> is used to look for a <i>.check_postgresrc</i> file. The environment variable <i></i><i>$ENV</i><i>{PGBINDIR}</i> is used to look for PostgreSQL binaries.</p> <h2>TIPS AND TRICKS</h2>
<p>Since this program uses the <b>psql</b> program, make sure it is accessible to the user running the script. If run as a cronjob, this often means modifying the <b>PATH</b> environment variable.</p>
<p>If you are using Nagios in embedded Perl mode, use the &quot;--action&quot; argument instead of symlinks, so that the plugin only gets compiled one time.</p> <h2>DEPENDENCIES</h2>
<p>Access to a working version of psql, and the following very standard Perl modules:</p>
<dl> 
<dt><b>Cwd</b></dt> 
 
<dt><b>Getopt::Long</b></dt> 
 
<dt><b>File::Basename</b></dt> 
 
<dt><b>File::Temp</b></dt> 
 
<dt><b>Time::HiRes</b> (if $opt{showtime} is set to true, which is the default)</dt> 

</dl>
<p>The &quot;settings_checksum&quot; action requires the <b>Digest::MD5</b> module.</p>
<p>The &quot;checkpoint&quot; action requires the <b>Date::Parse</b> module.</p>
<p>Some actions require access to external programs. If psql is not explicitly specified, the command <b>&quot;which&quot;</b><b></b> is used to find it. The program <b></b><b>&quot;/bin/df&quot;</b><b></b> is needed by the &quot;disk_space&quot; action.</p> <h2>DEVELOPMENT</h2>
<p>Development happens using the git system. You can clone the latest version by doing:</p>

<pre> https://github.com/bucardo/check_postgres
 git clone https://github.com/bucardo/check_postgres.git
</pre> <h2>MAILING LIST</h2>
<p>Three mailing lists are available. For discussions about the program, bug reports, feature requests, and commit notices, send email to check_postgres@bucardo.org</p>
<p>&lt;https://mail.endcrypt.com/mailman/listinfo/check_postgres&gt;</p>
<p>A low-volume list for announcement of new versions and important notices is the 'check_postgres-announce' list:</p>
<p>&lt;https://mail.endcrypt.com/mailman/listinfo/check_postgres-announce&gt;</p>
<p>Source code changes (via git-commit) are sent to the 'check_postgres-commit' list:</p>
<p>&lt;https://mail.endcrypt.com/mailman/listinfo/check_postgres-commit&gt;</p> <h2>HISTORY</h2>
<p>Items not specifically attributed are by GSM (Greg Sabino Mullane).</p>
<dl> 
<dt><b>Version 2.26.0</b> Released April 3, 2023</dt> 
<dd> <pre>  Add new action &quot;pgbouncer_maxwait&quot; (Ruslan Kabalin) [Github pull #59]
  For the bloat check, add option to populate all known databases, 
    as well as includsion and exclusion regexes. (Giles Westwood) [Github pull #86]
  Add Partman premake check (Jens Wilke) [Github pull #196]
  Add --role flag to explicitly set the role of the user after connecting (David Christensen)
  Fix check_replication_slots on recently promoted servers (Christoph Berg)
  Allow the check_disk_space action to handle relative log_directory paths (jacksonfoz) [Github pull #174]
  Fix MINPAGES and MINIPAGES in the &quot;check_bloat&quot; action (Christoph Moench-Tegeder) [Github pull #82]
  Replace 'which' with 'command -v' (Christoph Berg)
  Fix check_replication_slots on recently promoted servers (Christoph Berg)
  Fix undefined variable warning (Michael van Bracht) [Github pull #158]
  In the tests, force log_destination to stderr (Christoph Moench-Tegeder) [Github pull #185]
  Add to docs how to exclude all items in the 'pg_temp_nnn' per-session temporary schemas (Michael Banck)
  Various fixes for the CI system (Emre Hasegeli) [Github pull #181]
  Various improvements to the tests (Christoph Berg, Emre Hasegeli)
    </pre> </dd> 
<dt><b>Version 2.25.0</b> Released February 3, 2020</dt> 
<dd> <pre>  Allow same_schema objects to be included or excluded with --object and --skipobject
    (Greg Sabino Mullane)
  Fix to allow mixing service names and other connection parameters for same_schema
    (Greg Sabino Mullane)
    </pre> </dd> 
<dt><b>Version 2.24.0</b> Released May 30, 2018</dt> 
<dd> <pre>  Support new_version_pg for PG10
    (Michael Pirogov)
  Option to skip CYCLE sequences in action sequence
    (Christoph Moench-Tegeder)
  Output per-database perfdata for pgbouncer pool checks
    (George Hansper)
  German message translations
    (Holger Jacobs)
  Consider only client backends in query_time and friends
    (David Christensen)
    </pre> </dd> 
<dt><b>Version 2.23.0</b> Released October 31, 2017</dt> 
<dd> <pre>  Support PostgreSQL 10.
    (David Christensen, Christoph Berg)
  Change table_size to use pg_table_size() on 9.0+, i.e. include the TOAST
  table size in the numbers reported. Add new actions indexes_size and
  total_relation_size, using the respective pg_indexes_size() and
  pg_total_relation_size() functions. All size checks will now also check
  materialized views where applicable.
    (Christoph Berg)
  Connection errors are now always critical, not unknown.
    (Christoph Berg)
  New action replication_slots checking if logical or physical replication
  slots have accumulated too much data
    (Glyn Astill)
  Multiple same_schema improvements
    (Glyn Astill)
  Add Spanish message translations
    (Luis Vazquez)
  Allow a wrapper function to run wal_files and archive_ready actions as
  non-superuser
    (Joshua Elsasser)
  Add some defensive casting to the bloat query
    (Greg Sabino Mullane)
  Invoke psql with option -X
    (Peter Eisentraut)
  Update postgresql.org URLs to use https.
    (Magnus Hagander)
  check_txn_idle: Don't fail when query contains 'disabled' word
    (Marco Nenciarini)
  check_txn_idle: Use state_change instead of query_start.
    (Sebastian Webber)
  check_hot_standby_delay: Correct extra space in perfdata
    (Adrien Nayrat)
  Remove \r from psql output as it can confuse some regexes
    (Greg Sabino Mullane)
  Sort failed jobs in check_pgagent_jobs for stable output.
    (Christoph Berg)
    </pre> </dd> 
<dt><b>Version 2.22.0</b> June 30, 2015</dt> 
<dd> <pre>  Add xact timestamp support to hot_standby_delay.
  Allow the hot_standby_delay check to accept xlog byte position or
  timestamp lag intervals as thresholds, or even both at the same time.
    (Josh Williams)
  Query all sequences per DB in parallel for action=sequence.
    (Christoph Berg)
  Fix bloat check to use correct SQL depending on the server version.
    (Adrian Vondendriesch)
  Show actual long-running query in query_time output
    (Peter Eisentraut)
  Add explicit ORDER BY to the slony_status check to get the most lagged server.
    (Jeff Frost)
  Improved multi-slave support in replicate_row.
    (Andrew Yochum)
  Change the way tables are quoted in replicate_row.
    (Glyn Astill)
  Don't swallow space before the -c flag when reporting errors
    (Jeff Janes)
  Fix and extend hot_standby_delay documentation
    (Michael Renner)
  Declare POD encoding to be utf8.
    (Christoph Berg)
    </pre> </dd> 
<dt><b>Version 2.21.0</b> September 24, 2013</dt> 
<dd> <pre>  Fix issue with SQL steps in check_pgagent_jobs for sql steps which perform deletes
    (Rob Emery via github pull)
  Install man page in section 1.
    (Peter Eisentraut, bug 53, github issue 26)
  Order lock types in check_locks output to make the ordering predictable;
  setting SKIP_NETWORK_TESTS will skip the new_version tests; other minor test
  suite fixes.
    (Christoph Berg)
  Fix same_schema check on 9.3 by ignoring relminmxid differences in pg_class
    (Christoph Berg)
    </pre> </dd> 
<dt><b>Version 2.20.1</b> June 24, 2013</dt> 
<dd> <pre>  Make connection check failures return CRITICAL not UNKNOWN
    (Dominic Hargreaves)
  Fix --reverse option when using string comparisons in custom queries
    (Nathaniel Waisbrot)
  Compute correct 'totalwastedbytes' in the bloat query
    (Michael Renner)
  Do not use pg_stats &quot;inherited&quot; column in bloat query, if the
    database is 8.4 or older. (Greg Sabino Mullane, per bug 121)
  Remove host reordering in hot_standby_delay check
    (Josh Williams, with help from Jacobo Blasco)
  Better output for the &quot;simple&quot; flag
    (Greg Sabino Mullane)
  Force same_schema to ignore the 'relallvisible' column
    (Greg Sabino Mullane)
    </pre> </dd> 
<dt><b>Version 2.20.0</b> March 13, 2013</dt> 
<dd> <pre>  Add check for pgagent jobs (David E. Wheeler)
  Force STDOUT to use utf8 for proper output
    (Greg Sabino Mullane; reported by Emmanuel Lesouef)
  Fixes for Postgres 9.2: new pg_stat_activity view,
    and use pg_tablespace_location, (Josh Williams)
  Allow for spaces in item lists when doing same_schema.
  Allow txn_idle to work again for &lt; 8.3 servers by switching to query_time.
  Fix the check_bloat SQL to take inherited tables into account,
    and assume 2k for non-analyzed columns. (Geert Pante)
  Cache sequence information to speed up same_schema runs.
  Fix --excludeuser in check_txn_idle (Mika Eloranta)
  Fix user clause handling in check_txn_idle (Michael van Bracht)
  Adjust docs to show colon as a better separator inside args for locks
    (Charles Sprickman)
  Fix undefined $SQL2 error in check_txn_idle [github issue 16] (Patric Bechtel)
  Prevent &quot;uninitialized value&quot; warnings when showing the port (Henrik Ahlgren)
  Do not assume everyone has a HOME [github issue 23]
    </pre> </dd> 
<dt><b>Version 2.19.0</b> January 17, 2012</dt> 
<dd> <pre>  Add the --assume-prod option (Cédric Villemain)
  Add the cluster_id check (Cédric Villemain)
  Improve settings_checksum and checkpoint tests (Cédric Villemain)
  Do not do an inner join to pg_user when checking database size
    (Greg Sabino Mullane; reported by Emmanuel Lesouef)
  Use the full path when getting sequence information for same_schema.
    (Greg Sabino Mullane; reported by Cindy Wise)
  Fix the formula for calculating xlog positions (Euler Taveira de Oliveira)
  Better ordering of output for bloat check - make indexes as important
    as tables (Greg Sabino Mullane; reported by Jens Wilke)
  Show the dbservice if it was used at top of same_schema output
    (Mike Blackwell)
  Better installation paths (Greg Sabino Mullane, per bug 53)
    </pre> </dd> 
<dt><b>Version 2.18.0</b> October 2, 2011</dt> 
<dd> <pre>  Redo the same_schema action. Use new --filter argument for all filtering.
  Allow comparisons between any number of databases.
  Remove the dbname2, dbport2, etc. arguments.
  Allow comparison of the same db over time.
  Swap db1 and db2 if the slave is 1 for the hot standby check (David E. Wheeler)
  Allow multiple --schema arguments for the slony_status action (GSM and Jehan-Guillaume de Rorthais)
  Fix ORDER BY in the last vacuum/analyze action (Nicolas Thauvin)
  Fix check_hot_standby_delay perfdata output (Nicolas Thauvin)
  Look in the correct place for the .ready files with the archive_ready action (Nicolas Thauvin)
  New action: commitratio (Guillaume Lelarge)
  New action: hitratio (Guillaume Lelarge)
  Make sure --action overrides the symlink naming trick.
  Set defaults for archive_ready and wal_files (Thomas Guettler, GSM)
  Better output for wal_files and archive_ready (GSM)
  Fix warning when client_port set to empty string (bug #79)
  Account for &quot;empty row&quot; in -x output (i.e. source of functions).
  Fix some incorrectly named data fields (Andy Lester)
  Expand the number of pgbouncer actions (Ruslan Kabalin)
  Give detailed information and refactor txn_idle, txn_time, and query_time
    (Per request from bug #61)
  Set maxalign to 8 in the bloat check if box identified as '64-bit'
    (Michel Sijmons, bug #66)
  Support non-standard version strings in the bloat check.
    (Michel Sijmons and Gurjeet Singh, bug #66)
  Do not show excluded databases in some output (Ruslan Kabalin)
  Allow &quot;and&quot;, &quot;or&quot; inside arguments (David E. Wheeler)
  Add the &quot;new_version_box&quot; action.
  Fix psql version regex (Peter Eisentraut, bug #69)
  Add the --assume-standby-mode option (Ruslan Kabalin)
  Note that txn_idle and query_time require 8.3 (Thomas Guettler)
  Standardize and clean up all perfdata output (bug #52)
  Exclude &quot;idle in transaction&quot; from the query_time check (bug #43)
  Fix the perflimit for the bloat action (bug #50)
  Clean up the custom_query action a bit.
  Fix space in perfdata for hot_standby_delay action (Nicolas Thauvin)
  Handle undef percents in check_fsm_relations (Andy Lester)
  Fix typo in dbstats action (Stas Vitkovsky)
  Fix MRTG for last vacuum and last_analyze actions.
    </pre> </dd> 
<dt><b>Version 2.17.0</b> no public release</dt> 
 
<dt><b>Version 2.16.0</b> January 20, 2011</dt> 
<dd> <pre>  Add new action 'hot_standby_delay' (Nicolas Thauvin)
  Add cache-busting for the version-grabbing utilities.
  Fix problem with going to next method for new_version_pg
    (Greg Sabino Mullane, reported by Hywel Mallett in bug #65)
  Allow /usr/local/etc as an alternative location for the 
    check_postgresrc file (Hywel Mallett)
  Do not use tgisconstraint in same_schema if Postgres &gt;= 9
    (Guillaume Lelarge)
    </pre> </dd> 
<dt><b>Version 2.15.4</b> January 3, 2011</dt> 
<dd> <pre>  Fix warning when using symlinks
    (Greg Sabino Mullane, reported by Peter Eisentraut in bug #63)
    </pre> </dd> 
<dt><b>Version 2.15.3</b> December 30, 2010</dt> 
<dd> <pre>  Show OK for no matching txn_idle entries.
    </pre> </dd> 
<dt><b>Version 2.15.2</b> December 28, 2010</dt> 
<dd> <pre>  Better formatting of sizes in the bloat action output.
  Remove duplicate perfs in bloat action output.
    </pre> </dd> 
<dt><b>Version 2.15.1</b> December 27, 2010</dt> 
<dd> <pre>  Fix problem when examining items in pg_settings (Greg Sabino Mullane)
  For connection test, return critical, not unknown, on FATAL errors
    (Greg Sabino Mullane, reported by Peter Eisentraut in bug #62)
    </pre> </dd> 
<dt><b>Version 2.15.0</b> November 8, 2010</dt> 
<dd> <pre>  Add --quiet argument to suppress output on OK Nagios results
  Add index comparison for same_schema (Norman Yamada and Greg Sabino Mullane)
  Use $ENV{PGSERVICE} instead of &quot;service=&quot; to prevent problems (Guillaume Lelarge)
  Add --man option to show the entire manual. (Andy Lester)
  Redo the internal run_command() sub to use -x and hashes instead of regexes.
  Fix error in custom logic (Andreas Mager)
  Add the &quot;pgbouncer_checksum&quot; action (Guillaume Lelarge)
  Fix regex to work on WIN32 for check_fsm_relations and check_fsm_pages (Luke Koops)
  Don't apply a LIMIT when using --exclude on the bloat action (Marti Raudsepp)
  Change the output of query_time to show pid,user,port, and address (Giles Westwood)
  Fix to show database properly when using slony_status (Guillaume Lelarge)
  Allow warning items for same_schema to be comma-separated (Guillaume Lelarge)
  Constraint definitions across Postgres versions match better in same_schema.
  Work against &quot;EnterpriseDB&quot; databases (Sivakumar Krishnamurthy and Greg Sabino Mullane)
  Separate perfdata with spaces (Jehan-Guillaume (ioguix) de Rorthais)
  Add new action &quot;archive_ready&quot; (Jehan-Guillaume (ioguix) de Rorthais)
    </pre> </dd> 
<dt><b>Version 2.14.3</b> (March 1, 2010)</dt> 
<dd> <pre>  Allow slony_status action to handle more than one slave.
  Use commas to separate function args in same_schema output (Robert Treat)
    </pre> </dd> 
<dt><b>Version 2.14.2</b> (February 18, 2010)</dt> 
<dd> <pre>  Change autovac_freeze default warn/critical back to 90%/95% (Robert Treat)
  Put all items one-per-line for relation size actions if --verbose=1
    </pre> </dd> 
<dt><b>Version 2.14.1</b> (February 17, 2010)</dt> 
<dd> <pre>  Don't use $^T in logfile check, as script may be long-running
  Change the error string for the logfile action for easier exclusion
    by programs like tail_n_mail
    </pre> </dd> 
<dt><b>Version 2.14.0</b> (February 11, 2010)</dt> 
<dd> <pre>  Added the 'slony_status' action.
  Changed the logfile sleep from 0.5 to 1, as 0.5 gets rounded to 0 on some boxes!
    </pre> </dd> 
<dt><b>Version 2.13.2</b> (February 4, 2010)</dt> 
<dd> <pre>  Allow timeout option to be used for logtime 'sleep' time.
    </pre> </dd> 
<dt><b>Version 2.13.2</b> (February 4, 2010)</dt> 
<dd> <pre>  Show offending database for query_time action.
  Apply perflimit to main output for sequence action.
  Add 'noowner' option to same_schema action.
  Raise sleep timeout for logfile check to 15 seconds.
    </pre> </dd> 
<dt><b>Version 2.13.1</b> (February 2, 2010)</dt> 
<dd> <pre>  Fix bug preventing column constraint differences from 2 &gt; 1 for same_schema from being shown.
  Allow aliases 'dbname1', 'dbhost1', 'dbport1',etc.
  Added &quot;nolanguage&quot; as a filter for the same_schema option.
  Don't track &quot;generic&quot; table constraints (e.. $1, $2) using same_schema
    </pre> </dd> 
<dt><b>Version 2.13.0</b> (January 29, 2010)</dt> 
<dd> <pre>  Allow &quot;nofunctions&quot; as a filter for the same_schema option.
  Added &quot;noperm&quot; as a filter for the same_schema option.
  Ignore dropped columns when considered positions for same_schema (Guillaume Lelarge)
    </pre> </dd> 
<dt><b>Version 2.12.1</b> (December 3, 2009)</dt> 
<dd> <pre>  Change autovac_freeze default warn/critical from 90%/95% to 105%/120% (Marti Raudsepp)
    </pre> </dd> 
<dt><b>Version 2.12.0</b> (December 3, 2009)</dt> 
<dd> <pre>  Allow the temporary directory to be specified via the &quot;tempdir&quot; argument,
    for systems that need it (e.g. /tmp is not owned by root).
  Fix so old versions of Postgres (&lt; 8.0) use the correct default database (Giles Westwood)
  For &quot;same_schema&quot; trigger mismatches, show the attached table.
  Add the new_version_bc check for Bucardo version checking.
  Add database name to perf output for last_vacuum|analyze (Guillaume Lelarge)
  Fix for bloat action against old versions of Postgres without the 'block_size' param.
    </pre> </dd> 
<dt><b>Version 2.11.1</b> (August 27, 2009)</dt> 
<dd> <pre>  Proper Nagios output for last_vacuum|analyze actions. (Cédric Villemain)
  Proper Nagios output for locks action. (Cédric Villemain)
  Proper Nagios output for txn_wraparound action. (Cédric Villemain)
  Fix for constraints with embedded newlines for same_schema.
  Allow --exclude for all items when using same_schema.
    </pre> </dd> 
<dt><b>Version 2.11.0</b> (August 23, 2009)</dt> 
<dd> <pre>  Add Nagios perf output to the wal_files check (Cédric Villemain)
  Add support for .check_postgresrc, per request from Albe Laurenz.
  Allow list of web fetch methods to be changed with the --get_method option.
  Add support for the --language argument, which overrides any ENV.
  Add the --no-check_postgresrc flag.
  Ensure check_postgresrc options are completely overridden by command-line options.
  Fix incorrect warning &gt; critical logic in replicate_rows (Glyn Astill)
    </pre> </dd> 
<dt><b>Version 2.10.0</b> (August 3, 2009)</dt> 
<dd> <pre>  For same_schema, compare view definitions, and compare languages.
  Make script into a global executable via the Makefile.PL file.
  Better output when comparing two databases.
  Proper Nagios output syntax for autovac_freeze and backends checks (Cédric Villemain)
    </pre> </dd> 
<dt><b>Version 2.9.5</b> (July 24, 2009)</dt> 
<dd> <pre>  Don't use a LIMIT in check_bloat if --include is used. Per complaint from Jeff Frost.
    </pre> </dd> 
<dt><b>Version 2.9.4</b> (July 21, 2009)</dt> 
<dd> <pre>  More French translations (Guillaume Lelarge)
    </pre> </dd> 
<dt><b>Version 2.9.3</b> (July 14, 2009)</dt> 
<dd> <pre>  Quote dbname in perf output for the backends check. (Davide Abrigo)
  Add 'fetch' as an alternative method for new_version checks, as this 
    comes by default with FreeBSD. (Hywel Mallett)
    </pre> </dd> 
<dt><b>Version 2.9.2</b> (July 12, 2009)</dt> 
<dd> <pre>  Allow dots and dashes in database name for the backends check (Davide Abrigo)
  Check and display the database for each match in the bloat check (Cédric Villemain)
  Handle 'too many connections' FATAL error in the backends check with a critical,
    rather than a generic error (Greg, idea by Jürgen Schulz-Brüssel)
  Do not allow perflimit to interfere with exclusion rules in the vacuum and 
    analyze tests. (Greg, bug reported by Jeff Frost)
    </pre> </dd> 
<dt><b>Version 2.9.1</b> (June 12, 2009)</dt> 
<dd> <pre>  Fix for multiple databases with the check_bloat action (Mark Kirkwood)
  Fixes and improvements to the same_schema action (Jeff Boes)
  Write tests for same_schema, other minor test fixes (Jeff Boes)
    </pre> </dd> 
<dt><b>Version 2.9.0</b> (May 28, 2009)</dt> 
<dd> <pre>  Added the same_schema action (Greg)
    </pre> </dd> 
<dt><b>Version 2.8.1</b> (May 15, 2009)</dt> 
<dd> <pre>  Added timeout via statement_timeout in addition to perl alarm (Greg)
    </pre> </dd> 
<dt><b>Version 2.8.0</b> (May 4, 2009)</dt> 
<dd> <pre>  Added internationalization support (Greg)
  Added the 'disabled_triggers' check (Greg)
  Added the 'prepared_txns' check (Greg)
  Added the 'new_version_cp' and 'new_version_pg' checks (Greg)
  French translations (Guillaume Lelarge)
  Make the backends search return ok if no matches due to inclusion rules,
    per report by Guillaume Lelarge (Greg)
  Added comprehensive unit tests (Greg, Jeff Boes, Selena Deckelmann)
  Make fsm_pages and fsm_relations handle 8.4 servers smoothly. (Greg)
  Fix missing 'upd' field in show_dbstats (Andras Fabian)
  Allow ENV{PGCONTROLDATA} and ENV{PGBINDIR}. (Greg)
  Add various Perl module infrastructure (e.g. Makefile.PL) (Greg)
  Fix incorrect regex in txn_wraparound (Greg)
  For txn_wraparound: consistent ordering and fix duplicates in perf output (Andras Fabian)
  Add in missing exabyte regex check (Selena Deckelmann)
  Set stats to zero if we bail early due to USERWHERECLAUSE (Andras Fabian)
  Add additional items to dbstats output (Andras Fabian)
  Remove --schema option from the fsm_ checks. (Greg Mullane and Robert Treat)
  Handle case when ENV{PGUSER} is set. (Andy Lester)
  Many various fixes. (Jeff Boes)
  Fix --dbservice: check version and use ENV{PGSERVICE} for old versions (Cédric Villemain)
    </pre> </dd> 
<dt><b>Version 2.7.3</b> (February 10, 2009)</dt> 
<dd> <pre>  Make the sequence action check if sequence being used for a int4 column and
  react appropriately. (Michael Glaesemann)
    </pre> </dd> 
<dt><b>Version 2.7.2</b> (February 9, 2009)</dt> 
<dd> <pre>  Fix to prevent multiple groupings if db arguments given.
    </pre> </dd> 
<dt><b>Version 2.7.1</b> (February 6, 2009)</dt> 
<dd> <pre>  Allow the -p argument for port to work again.
    </pre> </dd> 
<dt><b>Version 2.7.0</b> (February 4, 2009)</dt> 
<dd> <pre>  Do not require a connection argument, but use defaults and ENV variables when 
    possible: PGHOST, PGPORT, PGUSER, PGDATABASE.
    </pre> </dd> 
<dt><b>Version 2.6.1</b> (February 4, 2009)</dt> 
<dd> <pre>  Only require Date::Parse to be loaded if using the checkpoint action.
    </pre> </dd> 
<dt><b>Version 2.6.0</b> (January 26, 2009)</dt> 
<dd> <pre>  Add the 'checkpoint' action.
    </pre> </dd> 
<dt><b>Version 2.5.4</b> (January 7, 2009)</dt> 
<dd> <pre>  Better checking of $opt{dbservice} structure (Cédric Villemain)
  Fix time display in timesync action output (Selena Deckelmann)
  Fix documentation typos (Josh Tolley)
    </pre> </dd> 
<dt><b>Version 2.5.3</b> (December 17, 2008)</dt> 
<dd> <pre>  Minor fix to regex in verify_version (Lee Jensen)
    </pre> </dd> 
<dt><b>Version 2.5.2</b> (December 16, 2008)</dt> 
<dd> <pre>  Minor documentation tweak.
    </pre> </dd> 
<dt><b>Version 2.5.1</b> (December 11, 2008)</dt> 
<dd> <pre>  Add support for --noidle flag to prevent backends action from counting idle processes.
  Patch by Selena Deckelmann.
  Fix small undefined warning when not using --dbservice.
    </pre> </dd> 
<dt><b>Version 2.5.0</b> (December 4, 2008)</dt> 
<dd> <pre>  Add support for the pg_Service.conf file with the --dbservice option.
    </pre> </dd> 
<dt><b>Version 2.4.3</b> (November 7, 2008)</dt> 
<dd> <pre>  Fix options for replicate_row action, per report from Jason Gordon.
    </pre> </dd> 
<dt><b>Version 2.4.2</b> (November 6, 2008)</dt> 
<dd> <pre>  Wrap File::Temp::cleanup() calls in eval, in case File::Temp is an older version.
  Patch by Chris Butler.
    </pre> </dd> 
<dt><b>Version 2.4.1</b> (November 5, 2008)</dt> 
<dd> <pre>  Cast numbers to numeric to support sequences ranges &gt; bigint in check_sequence action.
  Thanks to Scott Marlowe for reporting this.
    </pre> </dd> 
<dt><b>Version 2.4.0</b> (October 26, 2008)</dt> 
<dd> <pre> Add Cacti support with the dbstats action.
 Pretty up the time output for last vacuum and analyze actions.
 Show the percentage of backends on the check_backends action.
    </pre> </dd> 
<dt><b>Version 2.3.10</b> (October 23, 2008)</dt> 
<dd> <pre> Fix minor warning in action check_bloat with multiple databases.
 Allow warning to be greater than critical when using the --reverse option.
 Support the --perflimit option for the check_sequence action.
    </pre> </dd> 
<dt><b>Version 2.3.9</b> (October 23, 2008)</dt> 
<dd> <pre> Minor tweak to way we store the default port.
    </pre> </dd> 
<dt><b>Version 2.3.8</b> (October 21, 2008)</dt> 
<dd> <pre> Allow the default port to be changed easily.
 Allow transform of simple output by MB, GB, etc.
    </pre> </dd> 
<dt><b>Version 2.3.7</b> (October 14, 2008)</dt> 
<dd> <pre> Allow multiple databases in 'sequence' action. Reported by Christoph Zwerschke.
    </pre> </dd> 
<dt><b>Version 2.3.6</b> (October 13, 2008)</dt> 
<dd> <pre> Add missing $schema to check_fsm_pages. (Robert Treat)
    </pre> </dd> 
<dt><b>Version 2.3.5</b> (October 9, 2008)</dt> 
<dd> <pre> Change option 'checktype' to 'valtype' to prevent collisions with -c[ritical]
 Better handling of errors.
    </pre> </dd> 
<dt><b>Version 2.3.4</b> (October 9, 2008)</dt> 
<dd> <pre> Do explicit cleanups of the temp directory, per problems reported by sb@nnx.com.
    </pre> </dd> 
<dt><b>Version 2.3.3</b> (October 8, 2008)</dt> 
<dd> <pre> Account for cases where some rounding queries give -0 instead of 0.
 Thanks to Glyn Astill for helping to track this down.
    </pre> </dd> 
<dt><b>Version 2.3.2</b> (October 8, 2008)</dt> 
<dd> <pre> Always quote identifiers in check_replicate_row action.
    </pre> </dd> 
<dt><b>Version 2.3.1</b> (October 7, 2008)</dt> 
<dd> <pre> Give a better error if one of the databases cannot be reached.
    </pre> </dd> 
<dt><b>Version 2.3.0</b> (October 4, 2008)</dt> 
<dd> <pre> Add the &quot;sequence&quot; action, thanks to Gavin M. Roy for the idea.
 Fix minor problem with autovac_freeze action when using MRTG output.
 Allow output argument to be case-insensitive.
 Documentation fixes.
    </pre> </dd> 
<dt><b>Version 2.2.4</b> (October 3, 2008)</dt> 
<dd> <pre> Fix some minor typos
    </pre> </dd> 
<dt><b>Version 2.2.3</b> (October 1, 2008)</dt> 
<dd> <pre> Expand range of allowed names for --repinfo argument (Glyn Astill)
 Documentation tweaks.
    </pre> </dd> 
<dt><b>Version 2.2.2</b> (September 30, 2008)</dt> 
<dd> <pre> Fixes for minor output and scoping problems.
    </pre> </dd> 
<dt><b>Version 2.2.1</b> (September 28, 2008)</dt> 
<dd> <pre> Add MRTG output to fsm_pages and fsm_relations.
 Force error messages to one-line for proper Nagios output.
 Check for invalid prereqs on failed command. From conversations with Euler Taveira de Oliveira.
 Tweak the fsm_pages formula a little.
    </pre> </dd> 
<dt><b>Version 2.2.0</b> (September 25, 2008)</dt> 
<dd> <pre> Add fsm_pages and fsm_relations actions. (Robert Treat)
    </pre> </dd> 
<dt><b>Version 2.1.4</b> (September 22, 2008)</dt> 
<dd> <pre> Fix for race condition in txn_time action.
 Add --debugoutput option.
    </pre> </dd> 
<dt><b>Version 2.1.3</b> (September 22, 2008)</dt> 
<dd> <pre> Allow alternate arguments &quot;dbhost&quot; for &quot;host&quot; and &quot;dbport&quot; for &quot;port&quot;.
 Output a zero as default value for second line of MRTG output.
    </pre> </dd> 
<dt><b>Version 2.1.2</b> (July 28, 2008)</dt> 
<dd> <pre> Fix sorting error in the &quot;disk_space&quot; action for non-Nagios output.
 Allow --simple as a shortcut for --output=simple.
    </pre> </dd> 
<dt><b>Version 2.1.1</b> (July 22, 2008)</dt> 
<dd> <pre> Don't check databases with datallowconn false for the &quot;autovac_freeze&quot; action.
    </pre> </dd> 
<dt><b>Version 2.1.0</b> (July 18, 2008)</dt> 
<dd> <pre> Add the &quot;autovac_freeze&quot; action, thanks to Robert Treat for the idea and design.
 Put an ORDER BY on the &quot;txn_wraparound&quot; action.
    </pre> </dd> 
<dt><b>Version 2.0.1</b> (July 16, 2008)</dt> 
<dd> <pre> Optimizations to speed up the &quot;bloat&quot; action quite a bit.
 Fix &quot;version&quot; action to not always output in mrtg mode.
    </pre> </dd> 
<dt><b>Version 2.0.0</b> (July 15, 2008)</dt> 
<dd> <pre> Add support for MRTG and &quot;simple&quot; output options.
 Many small improvements to nearly all actions.
    </pre> </dd> 
<dt><b>Version 1.9.1</b> (June 24, 2008)</dt> 
<dd> <pre> Fix an error in the bloat SQL in 1.9.0
 Allow percentage arguments to be over 99%
 Allow percentages in the bloat --warning and --critical (thanks to Robert Treat for the idea)
    </pre> </dd> 
<dt><b>Version 1.9.0</b> (June 22, 2008)</dt> 
<dd> <pre> Don't include information_schema in certain checks. (Jeff Frost)
 Allow --include and --exclude to use schemas by using a trailing period.
    </pre> </dd> 
<dt><b>Version 1.8.5</b> (June 22, 2008)</dt> 
<dd> <pre> Output schema name before table name where appropriate.
 Thanks to Jeff Frost.
    </pre> </dd> 
<dt><b>Version 1.8.4</b> (June 19, 2008)</dt> 
<dd> <pre> Better detection of problems in --replicate_row.
    </pre> </dd> 
<dt><b>Version 1.8.3</b> (June 18, 2008)</dt> 
<dd> <pre> Fix 'backends' action: there may be no rows in pg_stat_activity, so run a second
   query if needed to find the max_connections setting.
 Thanks to Jeff Frost for the bug report.
    </pre> </dd> 
<dt><b>Version 1.8.2</b> (June 10, 2008)</dt> 
<dd> <pre> Changes to allow working under Nagios' embedded Perl mode. (Ioannis Tambouras)
    </pre> </dd> 
<dt><b>Version 1.8.1</b> (June 9, 2008)</dt> 
<dd> <pre> Allow 'bloat' action to work on Postgres version 8.0.
 Allow for different commands to be run for each action depending on the server version.
 Give better warnings when running actions not available on older Postgres servers.
    </pre> </dd> 
<dt><b>Version 1.8.0</b> (June 3, 2008)</dt> 
<dd> <pre> Add the --reverse option to the custom_query action.
    </pre> </dd> 
<dt><b>Version 1.7.1</b> (June 2, 2008)</dt> 
<dd> <pre> Fix 'query_time' action: account for race condition in which zero rows appear in pg_stat_activity.
 Thanks to Dustin Black for the bug report.
    </pre> </dd> 
<dt><b>Version 1.7.0</b> (May 11, 2008)</dt> 
<dd> <pre> Add --replicate_row action
    </pre> </dd> 
<dt><b>Version 1.6.1</b> (May 11, 2008)</dt> 
<dd> <pre> Add --symlinks option as a shortcut to --action=rebuild_symlinks
    </pre> </dd> 
<dt><b>Version 1.6.0</b> (May 11, 2008)</dt> 
<dd> <pre> Add the custom_query action.
    </pre> </dd> 
<dt><b>Version 1.5.2</b> (May 2, 2008)</dt> 
<dd> <pre> Fix problem with too eager creation of custom pgpass file.
    </pre> </dd> 
<dt><b>Version 1.5.1</b> (April 17, 2008)</dt> 
<dd> <pre> Add example Nagios configuration settings (Brian A. Seklecki)
    </pre> </dd> 
<dt><b>Version 1.5.0</b> (April 16, 2008)</dt> 
<dd> <pre> Add the --includeuser and --excludeuser options. Documentation cleanup.
    </pre> </dd> 
<dt><b>Version 1.4.3</b> (April 16, 2008)</dt> 
<dd> <pre> Add in the 'output' concept for future support of non-Nagios programs.
    </pre> </dd> 
<dt><b>Version 1.4.2</b> (April 8, 2008)</dt> 
<dd> <pre> Fix bug preventing --dbpass argument from working (Robert Treat).
    </pre> </dd> 
<dt><b>Version 1.4.1</b> (April 4, 2008)</dt> 
<dd> <pre> Minor documentation fixes.
    </pre> </dd> 
<dt><b>Version 1.4.0</b> (April 2, 2008)</dt> 
<dd> <pre> Have 'wal_files' action use pg_ls_dir (idea by Robert Treat).
 For last_vacuum and last_analyze, respect autovacuum effects, add separate 
   autovacuum checks (ideas by Robert Treat).
    </pre> </dd> 
<dt><b>Version 1.3.1</b> (April 2, 2008)</dt> 
<dd> <pre> Have txn_idle use query_start, not xact_start.
    </pre> </dd> 
<dt><b>Version 1.3.0</b> (March 23, 2008)</dt> 
<dd> <pre> Add in txn_idle and txn_time actions.
    </pre> </dd> 
<dt><b>Version 1.2.0</b> (February 21, 2008)</dt> 
<dd> <pre> Add the 'wal_files' action, which counts the number of WAL files
   in your pg_xlog directory.
 Fix some typos in the docs.
 Explicitly allow -v as an argument.
 Allow for a null syslog_facility in the 'logfile' action.
    </pre> </dd> 
<dt><b>Version 1.1.2</b> (February 5, 2008)</dt> 
<dd> <pre> Fix error preventing --action=rebuild_symlinks from working.
    </pre> </dd> 
<dt><b>Version 1.1.1</b> (February 3, 2008)</dt> 
<dd> <pre> Switch vacuum and analyze date output to use 'DD', not 'D'. (Glyn Astill)
    </pre> </dd> 
<dt><b>Version 1.1.0</b> (December 16, 2008)</dt> 
<dd> <pre> Fixes, enhancements, and performance tracking.
 Add performance data tracking via --showperf and --perflimit
 Lots of refactoring and cleanup of how actions handle arguments.
 Do basic checks to figure out syslog file for 'logfile' action.
 Allow for exact matching of beta versions with 'version' action.
 Redo the default arguments to only populate when neither 'warning' nor 'critical' is provided.
 Allow just warning OR critical to be given for the 'timesync' action.
 Remove 'redirect_stderr' requirement from 'logfile' due to 8.3 changes.
 Actions 'last_vacuum' and 'last_analyze' are 8.2 only (Robert Treat)
    </pre> </dd> 
<dt><b>Version 1.0.16</b> (December 7, 2007)</dt> 
<dd> <pre> First public release, December 2007
    </pre> </dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>The index bloat size optimization is rough.</p>
<p>Some actions may not work on older versions of Postgres (before 8.0).</p>
<p>Please report any problems to check_postgres@bucardo.org</p> <h2>AUTHOR</h2>
<p>Greg Sabino Mullane &lt;greg@turnstep.com&gt;</p> <h2>NAGIOS EXAMPLES</h2>
<p>Some example Nagios configuration settings using this script:</p>

<pre> define command {
     command_name    check_postgres_size
     command_line    $USER2$/check_postgres -H $HOSTADDRESS$ -u pgsql -db postgres --action database_size -w $ARG1$ -c $ARG2$
 }
 define command {
     command_name    check_postgres_locks
     command_line    $USER2$/check_postgres -H $HOSTADDRESS$ -u pgsql -db postgres --action locks -w $ARG1$ -c $ARG2$
 }
 define service {
     use                    generic-other
     host_name              dbhost.gtld
     service_description    dbhost PostgreSQL Service Database Usage Size
     check_command          check_postgres_size!256000000!512000000
 }
 define service {
     use                    generic-other
     host_name              dbhost.gtld
     service_description    dbhost PostgreSQL Service Database Locks
     check_command          check_postgres_locks!2!3
 }
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2007 - 2023 Greg Sabino Mullane &lt;greg@turnstep.com&gt;.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>

<pre>  1. Redistributions of source code must retain the above copyright notice, 
     this list of conditions and the following disclaimer.
  2. Redistributions in binary form must reproduce the above copyright notice, 
     this list of conditions and the following disclaimer in the documentation 
     and/or other materials provided with the distribution.
</pre>
<p>THIS SOFTWARE IS PROVIDED BY THE AUTHOR &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
