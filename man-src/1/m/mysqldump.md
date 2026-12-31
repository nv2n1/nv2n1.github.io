---

title: "mysqldump(1)"
name: "mysqldump"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mysqldump/"
description: "mariadb-dump – a database backup program (mariadb-dump is now a symlink to mariadb-dump)"
---

<p>mariadb-dump – a database backup program (mariadb-dump is now a symlink to mariadb-dump)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-dump [options] [db_name [tbl_name ...]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mariadb-dump</b> client is a backup program originally written by Igor Romanenko. It can be used to dump a database or a collection of databases for backup or transfer to another SQL server (not necessarily a MariaDB server). The dump typically contains SQL statements to create the table, populate it, or both. However, <b>mariadb-dump</b> can also be used to generate files in CSV, other delimited text, or XML format.</p>
<p>If you are doing a backup on the server and your tables all are MyISAM tables, consider using the <b>mariadb-hotcopy</b> instead because it can accomplish faster backups and faster restores. See <b><a href="/docs/linux/man/1-mariadb-hotcopy/">mariadb-hotcopy</a></b>(1).</p>
<p>There are four general ways to invoke <b>mariadb-dump</b>:</p>
 <pre>shell&gt; <b>mariadb-dump [</b><b></b><i>options</i><b>] </b><b></b><i>db_name</i><b> [</b><b></b><i>tbl_name</i><b> ...]</b>
shell&gt; <b>mariadb-dump [</b><b></b><i>options</i><b>] --databases </b><b></b><i>db_name</i><b> ...</b>
shell&gt; <b>mariadb-dump [</b><b></b><i>options</i><b>] --all-databases</b>
shell&gt; <b>mariadb-dump [</b><b></b><i>options</i><b>] --system={options}</b></pre> <p>If you do not name any tables following <i>db_name</i> or if you use the <b>--databases</b> or <b>--all-databases</b> option, entire databases are dumped.</p>
<p><b>mariadb-dump</b> does not dump the INFORMATION_SCHEMA or performance_schema databases by default. To dump these, name them explicitly on the command line, although you must also use the <b>--skip-lock-tables</b> option.</p>
<p>To see a list of the options your version of <b>mariadb-dump</b> supports, execute <b>mariadb-dump --help</b>.</p>
<p>Some <b>mariadb-dump</b> options are shorthand for groups of other options:</p>

<p>•Use of <b>--opt</b> is the same as specifying <b>--add-drop-table</b>, <b>--add-locks</b>, <b>--create-options</b>, <b>--disable-keys</b>, <b>--extended-insert</b>, <b>--lock-tables</b>, <b>--quick</b>, and <b>--set-charset</b>. All of the options that <b>--opt</b> stands for also are on by default because <b>--opt</b> is on by default.</p>

<p>•Use of <b>--compact</b> is the same as specifying <b>--skip-add-drop-table</b>, <b>--skip-add-locks</b>, <b>--skip-comments</b>, <b>--skip-disable-keys</b>, and <b>--skip-set-charset</b> options.</p>
<p>To reverse the effect of a group option, uses its <b>--skip-</b><b></b><i>xxx</i> form (<b>--skip-opt</b> or <b>--skip-compact</b>). It is also possible to select only part of the effect of a group option by following it with options that enable or disable specific features. Here are some examples:</p>

<p>•To select the effect of <b>--opt</b> except for some features, use the <b>--skip</b> option for each feature. To disable extended inserts and memory buffering, use <b>--opt</b> <b>--skip-extended-insert</b> <b>--skip-quick</b>. (Actually, <b>--skip-extended-insert</b> <b>--skip-quick</b> is sufficient because <b>--opt</b> is on by default.)</p>

<p>•To reverse <b>--opt</b> for all features except index disabling and table locking, use <b>--skip-opt</b> <b>--disable-keys</b> <b>--lock-tables</b>.</p>
<p>When you selectively enable or disable the effect of a group option, order is important because options are processed first to last. For example, <b>--disable-keys</b> <b>--lock-tables</b> <b>--skip-opt</b> would not have the intended effect; it is the same as <b>--skip-opt</b> by itself.</p>
<p><b>mariadb-dump</b> can retrieve and dump table contents row by row, or it can retrieve the entire content from a table and buffer it in memory before dumping it. Buffering in memory can be a problem if you are dumping large tables. To dump tables row by row, use the <b>--quick</b> option (or <b>--opt</b>, which enables <b>--quick</b>). The <b>--opt</b> option (and hence <b>--quick</b>) is enabled by default, so to enable memory buffering, use <b>--skip-quick</b>.</p>
<p>If you are using a recent version of <b>mariadb-dump</b> to generate a dump to be reloaded into a very old MySQL server, you should not use the <b>--opt</b> or <b>--extended-insert</b> option. Use <b>--skip-opt</b> instead. <br/>
</p>
<p><b>mariadb-dump</b> supports the following options, which can be specified on the command line or in the [mariadb-dump] and [client] option file groups. <b>mariadb-dump</b> also supports the options for processing option file.</p>

<p>•<b>--help</b>, <b>-?</b></p><p>Display a help message and exit.</p> 
<p>•<b>--add-drop-database</b></p><p>Add a DROP DATABASE statement before each CREATE DATABASE statement. This option is typically used in conjunction with the <b>--all-databases</b> or <b>--databases</b> option because no CREATE DATABASE statements are written unless one of those options is specified.</p> 
<p>•<b>--add-drop-table</b></p><p>Add a DROP TABLE statement before each CREATE TABLE statement.</p> 
<p>•<b>--add-drop-trigger</b></p><p>Add a DROP TRIGGER statement before each CREATE TRIGGER statement.</p> 
<p>•<b>--add-locks</b></p><p>Surround each table dump with LOCK TABLES and UNLOCK TABLES statements. This results in faster inserts when the dump file is reloaded.</p> 
<p>•<b>--all-databases</b>, <b>-A</b></p><p>Dump all tables in all databases. This is the same as using the <b>--databases</b> option and naming all the databases on the command line.</p> 
<p>•<b>--all-tablespaces</b>, <b>-Y</b></p><p>Adds to a table dump all SQL statements needed to create any tablespaces used by an NDBCLUSTER table. This information is not otherwise included in the output from <b>mariadb-dump</b>. This option is currently relevant only to MySQL Cluster tables.</p>
 
<p>•<b>--allow-keywords</b></p><p>Allow creation of column names that are keywords. This works by prefixing each column name with the table name.</p> 
<p>•<b>--apply-slave-statements</b></p><p>Adds 'STOP SLAVE' prior to 'CHANGE MASTER' and 'START SLAVE' to bottom of dump.</p> 
<p>•<b>--as-of=</b><b></b><i>name</i></p><p>Dump system versioned table as of specified timestamp.</p> 
<p>•<b>--character-sets-dir=</b><b></b><i>path</i></p><p>The directory where character sets are installed.</p> 
<p>•<b>--comments</b>, <b>-i</b></p><p>Write additional information in the dump file such as program version, server version, and host. This option is enabled by default. To suppress this additional information, use <b>--skip-comments</b>.</p> 
<p>•<b>--compact</b></p><p>Produce more compact output. This option enables the <b>--skip-add-drop-table</b>, <b>--skip-add-locks</b>, <b>--skip-comments</b>, <b>--skip-disable-keys</b>, and <b>--skip-set-charset</b> options.</p> 
<p>•<b>--compatible=</b><b></b><i>name</i></p><p>Produce output that is more compatible with other database systems or with older MySQL servers. The value of <i>name</i> can be ansi, mysql323, mysql40, postgresql, oracle, mssql, db2, maxdb, no_key_options, no_table_options, or no_field_options. To use several values, separate them by commas. These values have the same meaning as the corresponding options for setting the server SQL mode.</p>
<p>This option does not guarantee compatibility with other servers. It only enables those SQL mode values that are currently available for making dump output more compatible. For example, <b>--compatible=oracle</b> does not map data types to Oracle types or use Oracle comment syntax.</p>
 
<p>•<b>--complete-insert</b>, <b>-c</b></p><p>Use complete INSERT statements that include column names.</p> 
<p>•<b>--compress</b>, <b>-C</b></p><p>Compress all information sent between the client and the server if both support compression.</p> 
<p>•<b>--copy-s3-tables</b></p><p>By default S3 tables are ignored. With this option set, the result file will contain a CREATE statement for a similar Aria table, followed by the table data and ending with an ALTER TABLE xxx ENGINE=S3.</p> 
<p>•<b>--create-options</b>, <b>-a</b></p><p>Include all MariaDB-specific table options in the CREATE TABLE statements. Use <b>--skip-create-options</b> to disable.</p> 
<p>•<b>--databases</b>, <b>-B</b></p><p>Dump several databases. Normally, <b>mariadb-dump</b> treats the first name argument on the command line as a database name and following names as table names. With this option, it treats all name arguments as database names. CREATE DATABASE and USE statements are included in the output before each new database.</p> 
<p>•<b>--debug[=</b><b></b><i>debug_options</i><b>]</b>, <b>-# [</b><b></b><i>debug_options</i><b>]</b></p><p>Write a debugging log. A typical <i>debug_options</i> string is 'd:t:o,<i>file_name</i>'. The default value is 'd:t:o,/tmp/mariadb-dump.trace'.</p> 
<p>•<b>--debug-check</b></p><p>Print some debugging information when the program exits.</p> 
<p>•<b>--debug-info</b></p><p>Print debugging information and memory and CPU usage statistics when the program exits.</p> 
<p>•<b>--default-auth</b></p><p>Default authentication client-side plugin to use.</p> 
<p>•<b>--default-character-set=</b><b></b><i>charset_name</i></p><p>Use <i>charset_name</i> as the default character set. If no character set is specified, <b>mariadb-dump</b> uses utf8.</p>
 
<p>•<b>--defaults-extra-file=</b><b></b><i>filename</i></p><p>Set <b></b><i>filename</i> as the file to read default options from after the global defaults files has been read. Must be given as first option.</p> 
<p>•<b>--defaults-file=</b><b></b><i>filename</i></p><p>Set <b></b><i>filename</i> as the file to read default options from, override global defaults files. Must be given as first option.</p> 
<p>•<b>--defaults-group-suffix=</b><b></b><i>str</i>,</p><p>Also read groups with a suffix of <i>str</i>. For example, since mariadb-dump normally reads the [client] and [mariadb-dump] groups, --defaults-group-suffix=x would cause it to also read the groups [mariadb-dump_x] and [client_x].</p> 
<p>•<b>--delayed-insert</b></p><p>Write INSERT DELAYED statements rather than INSERT statements.</p> 
<p>•<b>--delete-master-logs</b></p><p>On a master replication server, delete the binary logs by sending a PURGE BINARY LOGS statement to the server after performing the dump operation. This option automatically enables <b>--master-data</b>.</p> 
<p>•<b>--dir</b></p><p>Parallel dump of multiple databases. Works just like <b>--tab</b>, with regard to output (sql file for table definition and tab-separated for data, same options, e.g <b>--parallel</b>). It also allows the <b>--databases</b> and <b>--all-databases</b> options. When <b>--dir</b> is used, it creates the directory structure in the output directory pointed to by <b>--dir</b>. For every database to be dumped, there will be a directory with the database name. All options that <b>--tab</b> supports are also supported by <b>--dir</b>, in particular <b>--parallel</b>.</p> 
<p>•<b>--disable-keys</b>, <b>-K</b></p><p>For each table, surround the INSERT statements with /*!40000 ALTER TABLE <i>tbl_name</i> DISABLE KEYS */; and /*!40000 ALTER TABLE <i>tbl_name</i> ENABLE KEYS */; statements. This makes loading the dump file faster because the indexes are created after all rows are inserted. This option is effective only for nonunique indexes of MyISAM tables.</p> 
<p>•<b>--dump-date</b></p><p>If the <b>--comments</b> option is given, <b>mariadb-dump</b> produces a comment at the end of the dump of the following form:</p>
 <pre>-- Dump completed on <i>DATE</i></pre> <p>However, the date causes dump files taken at different times to appear to be different, even if the data are otherwise identical. <b>--dump-date</b> and <b>--skip-dump-date</b> control whether the date is added to the comment. The default is <b>--dump-date</b> (include the date in the comment). <b>--skip-dump-date</b> suppresses date printing</p> 
<p>•<b>--dump-history</b></p><p>Dump tables with history. Until this option, mariadb-dump could not read historical rows from versioned tables, and so historical data would not be backed up.</p> 
<p>•<b>--dump-slave[=</b><b></b><i>value</i><b>]</b></p><p>Used for producing a dump file from a replication slave server that can be used to set up another slave server with the same master. Causes the binary log position and filename of the master to be appended to the dumped data output. Setting the value to 1 (the default) will print it as a CHANGE MASTER command in the dumped data output; if set to 2, that command will be prefixed with a comment symbol. This option will turn --lock-all-tables on, unless --single-transaction is specified too (in which case a global read lock is only taken a short time at the beginning of the dump - don't forget to read about --single-transaction below). In all cases any action on logs will happen at the exact moment of the dump. Option automatically turns --lock-tables off. Using this option causes mariadb-dump to stop the slave SQL thread before beginning the dump, and restart it again after completion.</p> 
<p>•<b>--events</b>, <b>-E</b></p><p>Include Event Scheduler events for the dumped databases in the output.</p> 
<p>•<b>--extended-insert</b>, <b>-e</b></p><p>Use multiple-row INSERT syntax that include several VALUES lists. This results in a smaller dump file and speeds up inserts when the file is reloaded.</p> 
<p>•<b>--fields-terminated-by=...</b>, <b>--fields-enclosed-by=...</b>, <b>--fields-optionally-enclosed-by=...</b>, <b>--fields-escaped-by=...</b></p><p>These options are used with the <b>--tab</b> option and have the same meaning as the corresponding FIELDS clauses for LOAD DATA INFILE.</p> 
<p>•<b>--first-slave</b></p><p>Removed in MariaDB 5.5. Use <b>--lock-all-tables</b> instead.</p> 
<p>•<b>--flush-logs</b>, <b>-F</b></p><p>Flush the MariaDB server log files before starting the dump. This option requires the RELOAD privilege. If you use this option in combination with the <b>--all-databases</b> option, the logs are flushed <i>for each database dumped</i>. The exception is when using <b>--lock-all-tables</b> or <b>--master-data</b>: In this case, the logs are flushed only once, corresponding to the moment that all tables are locked. If you want your dump and the log flush to happen at exactly the same moment, you should use <b>--flush-logs</b> together with either <b>--lock-all-tables</b> or <b>--master-data</b>.</p> 
<p>•<b>--flush-privileges</b></p><p>Send a FLUSH PRIVILEGES statement to the server after dumping the mysql database. This option should be used any time the dump contains the mysql database and any other database that depends on the data in the mysql database for proper restoration.</p> 
<p>•<b>--force</b>, <b>-f</b></p><p>Continue even if an SQL error occurs during a table dump.</p>
<p>One use for this option is to cause <b>mariadb-dump</b> to continue executing even when it encounters a view that has become invalid because the definition refers to a table that has been dropped. Without <b>--force</b>, <b>mariadb-dump</b> exits with an error message. With <b>--force</b>, <b>mariadb-dump</b> prints the error message, but it also writes an SQL comment containing the view definition to the dump output and continues executing.</p> 
<p>•<b>--gtid</b></p><p>Available from MariaDB 10.0.13, and is used together with <b>--master-data</b> and <b>--dump-slave</b> to more conveniently set up a new GTID slave. It causes those options to output SQL statements that configure the slave to use the global transaction ID to connect to the master instead of old-style filename/offset positions. The old-style positions are still included in comments when <b>--gtid</b> is used; likewise the GTID position is included in comments even if <b>--gtid</b> is not used.</p> 
<p>•<b>--header</b></p><p>Used together with --tab. When enabled, adds header with column names to the top of output txt files.</p> 
<p>•<b>--hex-blob</b></p><p>Dump binary columns using hexadecimal notation (for example, 'abc' becomes 0x616263). The affected data types are BINARY, VARBINARY, the BLOB types, and BIT.</p> 
<p>•<b>--host=</b><b></b><i>host_name</i>, <b>-h </b><b></b><i>host_name</i></p><p>Dump data from the MariaDB server on the given host. The default host is localhost.</p> 
<p>•<b>--ignore-table=</b><b></b><i>db_name.tbl_name</i></p><p>Do not dump the given table, which must be specified using both the database and table names. To ignore multiple tables, use this option multiple times. This option also can be used to ignore views.</p> 
<p>•<b>--include-master-host-port</b></p><p>Add the MASTER_HOST and MASTER_PORT options for the CHANGE MASTER TO statement when using the <b>--dump-slave</b> option for a slave dump.</p> 
<p>•<b>--insert-ignore</b></p><p>Write INSERT IGNORE statements rather than INSERT statements.</p> 
<p>•<b>--lines-terminated-by=...</b></p><p>This option is used with the <b>--tab</b> option and has the same meaning as the corresponding LINES clause for LOAD DATA INFILE.</p> 
<p>•<b>--lock-all-tables</b>, <b>-x</b></p><p>Lock all tables across all databases. This is achieved by acquiring a global read lock for the duration of the whole dump. This option automatically turns off <b>--single-transaction</b> and <b>--lock-tables</b>.</p> 
<p>•<b>--lock-tables</b>, <b>-l</b></p><p>For each dumped database, lock all tables to be dumped before dumping them. The tables are locked with READ LOCAL to allow concurrent inserts in the case of MyISAM tables. For transactional tables such as InnoDB, <b>--single-transaction</b> is a much better option than <b>--lock-tables</b> because it does not need to lock the tables at all.</p>
<p>Because <b>--lock-tables</b> locks tables for each database separately, this option does not guarantee that the tables in the dump file are logically consistent between databases. Tables in different databases may be dumped in completely different states.</p>
<p>Use <b>--skip-lock-tables</b> to disable.</p> 
<p>•<b>--log-error=</b><b></b><i>file_name</i></p><p>Log warnings and errors by appending them to the named file. The default is to do no logging.</p> 
<p>•<b>--log-queries</b></p><p>When restoring the dump, the server will, if logging is turned on, log the queries to the general and slow query log. Defaults to on; use <b>--skip-log-queries</b> to disable.</p> 
<p>•<b>--master-data[=</b><b></b><i>value</i><b>]</b></p><p>Use this option to dump a master replication server to produce a dump file that can be used to set up another server as a slave of the master. It causes the dump output to include a CHANGE MASTER TO statement that indicates the binary log coordinates (file name and position) of the dumped server. These are the master server coordinates from which the slave should start replicating after you load the dump file into the slave.</p>
<p>If the option value is 2, the CHANGE MASTER TO statement is written as an SQL comment, and thus is informative only; it has no effect when the dump file is reloaded. If the option value is 1, the statement is not written as a comment and takes effect when the dump file is reloaded. If no option value is specified, the default value is 1.</p>
<p>This option requires the RELOAD privilege and the binary log must be enabled.</p>
<p>The <b>--master-data</b> option automatically turns off <b>--lock-tables</b>. It also turns on <b>--lock-all-tables</b>, unless <b>--single-transaction</b> also is specified. In all cases, any action on logs happens at the exact moment of the dump.</p>
<p>It is also possible to set up a slave by dumping an existing slave of the master. To do this, use the following procedure on the existing slave:</p>

<p>1.Stop the slave's SQL thread and get its current status:</p> <pre>mariadb&gt; <b>STOP SLAVE SQL_THREAD;</b>
mariadb&gt; <b>SHOW SLAVE STATUS;</b></pre> 
<p>2.From the output of the SHOW SLAVE STATUS statement, the binary log coordinates of the master server from which the new slave should start replicating are the values of the Relay_Master_Log_File and Exec_Master_Log_Pos fields. Denote those values as <i>file_name</i> and <i>file_pos</i>.</p>

<p>3.Dump the slave server:</p> <pre>shell&gt; <b>mariadb-dump --master-data=2 --all-databases &gt; dumpfile</b></pre> 
<p>4.Restart the slave:</p> <pre>mariadb&gt; <b>START SLAVE;</b></pre> 
<p>5.On the new slave, load the dump file:</p> <pre>shell&gt; <b>mariadb &lt; dumpfile</b></pre> 
<p>6.On the new slave, set the replication coordinates to those of the master server obtained earlier:</p> <pre>mariadb&gt; <b>CHANGE MASTER TO</b>
    -&gt; <b>MASTER_LOG_FILE = '</b><b></b><i>file_name</i><b>', MASTER_LOG_POS = </b><b></b><i>file_pos</i><b>;</b></pre> <p>The CHANGE MASTER TO statement might also need other parameters, such as MASTER_HOST to point the slave to the correct master server host. Add any such parameters as necessary.</p> 
<p>•<b>--max-allowed-packet=</b><b></b><i>length</i></p><p>Sets the maximum packet length to send to or receive from server.</p> 
<p>•<b>--max-statement-time=</b><b></b><i>seconds</i></p><p>Sets the maximum time any statement can run before being timed out by the server. (Default value is 0 (no limit))</p> 
<p>•<b>--net-buffer-length=</b><b></b><i>length</i></p><p>Sets the buffer size for TCP/IP and socket communication.</p> 
<p>•<b>--no-autocommit</b></p><p>Enclose the INSERT statements for each dumped table within SET autocommit = 0 and COMMIT statements.</p> 
<p>•<b>--no-create-db</b>, <b>-n</b></p><p>This option suppresses the CREATE DATABASE statements that are otherwise included in the output if the <b>--databases</b> or <b>--all-databases</b> option is given.</p> 
<p>•<b>--no-create-info</b>, <b>-t</b></p><p>Do not write CREATE TABLE statements that re-create each dumped table.</p> 
<p>•<b>--no-data</b>, <b>-d</b></p><p>Do not write any table row information (that is, do not dump table contents). This is useful if you want to dump only the CREATE TABLE statement for the table (for example, to create an empty copy of the table by loading the dump file).</p> 
<p>•<b>--no-defaults</b></p><p>Do not read default options from any option file. This must be given as the first argument.</p> 
<p>•<b>--no-set-names</b>, <b>-N</b></p><p>This has the same effect as <b>--skip-set-charset</b>.</p> 
<p>•<b>--opt</b></p><p>This option is shorthand. It is the same as specifying <b>--add-drop-table</b> <b>--add-locks</b> <b>--create-options</b> <b>--disable-keys</b> <b>--extended-insert</b> <b>--lock-tables</b> <b>--quick</b> <b>--set-charset</b>. It should give you a fast dump operation and produce a dump file that can be reloaded into a MariaDB server quickly.</p>
<p>The <b>--opt</b> option is enabled by default. Use <b>--skip-opt</b> to disable it. See the discussion at the beginning of this section for information about selectively enabling or disabling a subset of the options affected by <b>--opt</b>.</p> 
<p>•<b>--order-by-primary</b></p><p>Dump each table's rows sorted by its primary key, or by its first unique index, if such an index exists. This is useful when dumping a MyISAM table to be loaded into an InnoDB table, but will make the dump operation take considerably longer.</p> 
<p>•<b>--order-by-size</b></p><p>Dump each table according to their size, smallest first. Useful when using --single-transaction on tables which get truncated/altered often. The assumption here is that smaller tables get truncated more often, and by dumping those first, this reduces the chance that a --single-transaction dump will fail with with</p> 
<p>•<b>--parallel=#</b>, <b>-j</b></p><p>Number of dump table jobs executed in parallel (only for use with the --tab option). Initial testing indicates that performance can be increased (dump time decreased) up to 4 times on smaller size dumps, when the database fits into memory. There is a point at which disk becomes the bottleneck, after which adding more parallel jobs does not bring better performance.</p> 
<p>• <b>--password[=</b><b></b><i>password</i><b>]</b>, <b>-p[</b><b></b><i>password</i><b>]</b></p><p>The password to use when connecting to the server. If you use the short option form (<b>-p</b>), you <i>cannot</i> have a space between the option and the password. If you omit the <i>password</i> value following the <b>--password</b> or <b>-p</b> option on the command line, <b>mariadb-dump</b> prompts for one.</p>
<p>Specifying a password on the command line should be considered insecure. You can use an option file to avoid giving the password on the command line.</p> 
<p>•<b>--pipe</b>, <b>-W</b></p><p>On Windows, connect to the server via a named pipe. This option applies only if the server supports named-pipe connections.</p> 
<p>•<b>--plugin-dir</b></p><p>Directory for client-side plugins.</p> 
<p>•<b>--port=</b><b></b><i>port_num</i>, <b>-P </b><b></b><i>port_num</i></p><p>The TCP/IP port number to use for the connection. Forces --protocol=tcp when specified on the command line without other connection properties.</p> 
<p>•<b>--protocol={TCP|SOCKET|PIPE|MEMORY}</b></p><p>The connection protocol to use for connecting to the server. It is useful when the other connection parameters normally would cause a protocol to be used other than the one you want.</p> 
<p>•<b>--quick</b>, <b>-q</b></p><p>This option is useful for dumping large tables. It forces <b>mariadb-dump</b> to retrieve rows for a table from the server a row at a time rather than retrieving the entire row set and buffering it in memory before writing it out.</p> 
<p>•<b>--print-defaults</b></p><p>Print the program argument list and exit. This must be given as the first argument.</p> 
<p>•<b>--quote-names</b>, <b>-Q</b></p><p>Quote identifiers (such as database, table, and column names) within “`” characters. If the ANSI_QUOTES SQL mode is enabled, identifiers are quoted within “&quot;” characters. This option is enabled by default. It can be disabled with <b>--skip-quote-names</b>, but this option should be given after any option such as <b>--compatible</b> that may enable <b>--quote-names</b>.</p> 
<p>•<b>--replace</b></p><p>Write REPLACE statements rather than INSERT statements.</p> 
<p>•<b>--result-file=</b><b></b><i>file_name</i>, <b>-r </b><b></b><i>file_name</i></p><p>Direct output to a given file. This option should be used on Windows to prevent newline “\n” characters from being converted to “\r\n” carriage return/newline sequences. The result file is created and its previous contents overwritten, even if an error occurs while generating the dump.</p> 
<p>•<b>--routines</b>, <b>-R</b></p><p>Included stored routines (procedures and functions) for the dumped databases in the output. Use of this option requires the SELECT privilege for the mysql.proc table. The output generated by using <b>--routines</b> contains CREATE PROCEDURE and CREATE FUNCTION statements to re-create the routines. However, these statements do not include attributes such as the routine creation and modification timestamps. This means that when the routines are reloaded, they will be created with the timestamps equal to the reload time.</p>
<p>If you require routines to be re-created with their original timestamp attributes, do not use <b>--routines</b>. Instead, dump and reload the contents of the mysql.proc table directly, using a MariaDB account that has appropriate privileges for the mysql database.</p>
 
<p>•<b>--set-charset</b></p><p>Add SET NAMES <i>default_character_set</i> to the output. This option is enabled by default. To suppress the SET NAMES statement, use <b>--skip-set-charset</b>.</p> 
<p>•<b>--single-transaction</b></p><p>This option sends a START TRANSACTION SQL statement to the server before dumping data. It is useful only with transactional tables such as InnoDB, because then it dumps the consistent state of the database at the time when BEGIN was issued without blocking any applications.</p>
<p>When using this option, you should keep in mind that only InnoDB tables are dumped in a consistent state. For example, any MyISAM or MEMORY tables dumped while using this option may still change state.</p>
<p>While a <b>--single-transaction</b> dump is in process, to ensure a valid dump file (correct table contents and binary log coordinates), no other connection should use the following statements: ALTER TABLE, CREATE TABLE, DROP TABLE, RENAME TABLE, TRUNCATE TABLE. A consistent read is not isolated from those statements, so use of them on a table to be dumped can cause the SELECT that is performed by <b>mariadb-dump</b> to retrieve the table contents to obtain incorrect contents or fail.</p>
<p>The <b>--single-transaction</b> option and the <b>--lock-tables</b> option are mutually exclusive because LOCK TABLES causes any pending transactions to be committed implicitly.</p>
<p>To dump large tables, you should combine the <b>--single-transaction</b> option with <b>--quick</b>.</p> 
<p>•<b>--skip-add-drop-table</b></p><p>Disable the <b>--add-drop-table</b> option.</p> 
<p>•<b>--skip-add-locks</b></p><p>Disable the <b>--add-locks</b> option.</p> 
<p>•<b>--skip-comments</b></p><p>Disable the <b>--comments</b> option.</p> 
<p>•<b>--skip-compact</b></p><p>Disable the <b>--compact</b> option.</p> 
<p>•<b>--skip-disable-keys</b></p><p>Disable the <b>--disable-keys</b> option.</p> 
<p>•<b>--skip-extended-insert</b></p><p>Disable the <b>--extended-insert</b> option.</p> 
<p>•<b>--skip-opt</b></p><p>Disable the <b>--opt</b> option.</p> 
<p>•<b>--skip-quick</b></p><p>Disable the <b>--quick</b> option.</p> 
<p>•<b>--skip-quote-names</b></p><p>Disable the <b>--quote-names</b> option.</p> 
<p>•<b>--skip-set-charset</b></p><p>Disable the <b>--set-charset</b> option.</p> 
<p>•<b>--skip-triggers</b></p><p>Disable the <b>--triggers</b> option.</p> 
<p>•<b>--skip-tz-utc</b></p><p>Disable the <b>--tz-utc</b> option.</p> 
<p>•<b>--socket=</b><b></b><i>path</i>, <b>-S </b><b></b><i>path</i></p><p>For connections to localhost, the Unix socket file to use, or, on Windows, the name of the named pipe to use. Forces --protocol=socket when specified on the command line without other connection properties; on Windows, forces --protocol=pipe.</p> 
<p>•<b>--ssl</b></p><p>Enable SSL for connection (automatically enabled with other flags). Disable with <b>--skip-ssl</b>.</p> 
<p>•<b>--ssl-ca=</b><i>name</i></p><p>CA file in PEM format (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-capath=</b><i>name</i></p><p>CA directory (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-cert=</b><i>name</i></p><p>X509 cert in PEM format (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-cipher=</b><i>name</i></p><p>SSL cipher to use (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-key=</b><i>name</i></p><p>X509 key in PEM format (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-crl=</b><i>name</i></p><p>Certificate revocation list (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-crlpath=</b><i>name</i></p><p>Certificate revocation list path (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-verify-server-cert</b></p><p>Verify server's &quot;Common Name&quot; in its cert against hostname used when connecting. This option is disabled by default.</p> 
<p>•<b>--system=</b><b></b><i>{all, users, plugins, udfs, servers, stats, timezones}</i></p><p>Dump the system tables in the mysql database in a logical form. This option is an empty set by default.</p>
<p>One or more options can be listed in comma separated list.</p>
<p>The options here are:</p>

<p>•all - an alias to enabling all of the below options.</p>
<p>•users - the users, roles and their grants outputed as <b>CREATE USER</b><b>, </b><b>CREATE ROLE</b>, <b>GRANT</b>, and <b>SET DEFAULT ROLE</b> (<b>ALTER USER</b> for MySQL-8.0+).</p>
<p>•plugins - active plugins of the server outputed as <b>INSTALL PLUGIN</b>.</p>
<p>•udfs - user define functions outputed as <b>CREATE FUNCTION</b>.</p>
<p>•servers - remote (federated) servers as <b>CREATE SERVER</b>.</p>
<p>•stats - statistics tables, InnoDB and Engine Independent Table Statistics (EITS), are dumped as <b>REPLACE INTO</b> (or <b>INSERT IGNORE</b> if <b>--insert-ignore</b> is specified) statements without (re)creating tables.</p>
<p>•timezones - timezone related system tables dumped as <b>REPLACE INTO</b> (or <b>INSERT IGNORE</b> if <b>--insert-ignore</b> is specified) statements without (re)creating tables.</p>
<p>The format of the output is affected by <b>--replace</b> and <b>--insert-ignore</b>. The <b>--replace</b> option will output <b>CREATE OR REPLACE</b> forms of SQL, and also <b>DROP IF EXISTS</b> prior to <b>CREATE</b>, if a <b>CREATE OR REPLACE</b> option isn't available.</p>
<p>With <b>--system=user</b> (or <b>all</b>), and <b>--replace</b>, SQL is generated to generate an error if attempting to import the dump with a connection user that is being replaced within the dump.</p>
<p>The <b>--insert-ignore</b> option will cause <b>CREATE IF NOT EXIST</b> forms of SQL to generated if available.</p>
<p>For stats, and timezones, <b>--replace</b> and <b>--insert-ignore</b> have the usual effects.</p>
<p>Enabling specific options here will cause the relevant tables in the mysql database to be ignored when dumping the mysql database or <b>--all-databases</b>.</p>
<p>To help in migrating from MySQL to MariaDB, this option is designed to be able to dump system information from MySQL-5.7 and 8.0 servers. SQL generated is also experimentally compatible with MySQL-5.7/8.0. Mappings of implementation specific grants/plugins isn't always one-to-one however between MariaDB and MySQL and will require manual changes.</p>
 <p>•<b>--tab=</b><b></b><i>path</i>, <b>-T </b><b></b><i>path</i></p><p>Produce tab-separated text-format data files. For each dumped table, <b>mariadb-dump</b> creates a <i>tbl_name</i>.sql file that contains the CREATE TABLE statement that creates the table, and the server writes a <i>tbl_name</i>.txt file that contains its data. The option value is the directory in which to write the files.</p>

<p><br/>
<b>Note</b>
<br/>
This option should be used only when <b>mariadb-dump</b> is run on the same machine as the <b>mariadbd</b> server. You must have the FILE privilege, and the server must have permission to write files in the directory that you specify.</p>
<p>By default, the .txt data files are formatted using tab characters between column values and a newline at the end of each line. The format can be specified explicitly using the <b>--fields-</b><b></b><i>xxx</i> and <b>--lines-terminated-by</b> options.</p><p>Column values are converted to the character set specified by the <b>--default-character-set</b> option.</p> 
<p>•<b>--tables</b></p><p>Override the <b>--databases</b> or <b>-B</b> option. <b>mariadb-dump</b> regards all name arguments following the option as table names.</p> 
<p>•<b>--triggers</b></p><p>Include triggers for each dumped table in the output. This option is enabled by default; disable it with <b>--skip-triggers</b>.</p> 
<p>•<b>--tz-utc</b></p><p>This option enables TIMESTAMP columns to be dumped and reloaded between servers in different time zones. <b>mariadb-dump</b> sets its connection time zone to UTC and adds SET TIME_ZONE='+00:00' to the dump file. Without this option, TIMESTAMP columns are dumped and reloaded in the time zones local to the source and destination servers, which can cause the values to change if the servers are in different time zones. <b>--tz-utc</b> also protects against changes due to daylight saving time. <b>--tz-utc</b> is enabled by default. To disable it, use <b>--skip-tz-utc</b>.</p> 
<p>•<b>--user=</b><b></b><i>user_name</i>, <b>-u </b><b></b><i>user_name</i></p><p>The MariaDB user name to use when connecting to the server.</p> 
<p>•<b>--verbose</b>, <b>-v</b></p><p>Verbose mode. Print more information about what the program does.</p> 
<p>•<b>--version</b>, <b>-V</b></p><p>Display version information and exit.</p> 
<p>•<b>--where='</b><b></b><i>where_condition</i><b>'</b>, <b>-w '</b><b></b><i>where_condition</i><b>'</b></p><p>Dump only rows selected by the given WHERE condition. Quotes around the condition are mandatory if it contains spaces or other characters that are special to your command interpreter.</p>
<p>Examples:</p>
 <pre>--where=&quot;user='jimf'&quot;
-w&quot;userid&gt;1&quot;
-w&quot;userid&lt;1&quot;</pre> 
<p>•<b>--xml</b>, <b>-X</b></p><p>Write dump output as well-formed XML.</p>
<p><b>NULL</b><b>, </b><b>'NULL'</b><b>, and Empty Values</b>: For a column named <i>column_name</i>, the NULL value, an empty string, and the string value 'NULL' are distinguished from one another in the output generated by this option as follows.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Value</b>:</td> <td><b>XML Representation</b>:</td> </tr> <tr> <td>NULL (<i>unknown value</i>)</td> <td>&lt;field name=&quot;<i>column_name</i>&quot; xsi:nil=&quot;true&quot; /&gt;</td> </tr> <tr> <td>'' (<i>empty string</i>)</td> <td>&lt;field name=&quot;<i>column_name</i>&quot;&gt;&lt;/field&gt;</td> </tr> <tr> <td>'NULL' (<i>string value</i>)</td> <td>&lt;field name=&quot;<i>column_name</i>&quot;&gt;NULL&lt;/field&gt;</td> </tr>
</table>
<p>The output from the <b>mariadb</b> client when run using the <b>--xml</b> option also follows the preceding rules. (See the section called “MARIADB OPTIONS”.)</p>
<p>XML output from <b>mariadb-dump</b> includes the XML namespace, as shown here:</p>
 <pre>shell&gt; <b>mariadb-dump --xml -u root world City</b>
&lt;?xml version=&quot;1.0&quot;?&gt;
&lt;mariadb-dump xmlns:xsi=&quot;http://www.w3.org/2001/XMLSchema-instance&quot;&gt;
&lt;database name=&quot;world&quot;&gt;
&lt;table_structure name=&quot;City&quot;&gt;
&lt;field Field=&quot;ID&quot; Type=&quot;int(11)&quot; Null=&quot;NO&quot; Key=&quot;PRI&quot; Extra=&quot;auto_increment&quot; /&gt;
&lt;field Field=&quot;Name&quot; Type=&quot;char(35)&quot; Null=&quot;NO&quot; Key=&quot;&quot; Default=&quot;&quot; Extra=&quot;&quot; /&gt;
&lt;field Field=&quot;CountryCode&quot; Type=&quot;char(3)&quot; Null=&quot;NO&quot; Key=&quot;&quot; Default=&quot;&quot; Extra=&quot;&quot; /&gt;
&lt;field Field=&quot;District&quot; Type=&quot;char(20)&quot; Null=&quot;NO&quot; Key=&quot;&quot; Default=&quot;&quot; Extra=&quot;&quot; /&gt;
&lt;field Field=&quot;Population&quot; Type=&quot;int(11)&quot; Null=&quot;NO&quot; Key=&quot;&quot; Default=&quot;0&quot; Extra=&quot;&quot; /&gt;
&lt;key Table=&quot;City&quot; Non_unique=&quot;0&quot; Key_name=&quot;PRIMARY&quot; Seq_in_index=&quot;1&quot; Column_name=&quot;ID&quot;
Collation=&quot;A&quot; Cardinality=&quot;4079&quot; Null=&quot;&quot; Index_type=&quot;BTREE&quot; Comment=&quot;&quot; /&gt;
&lt;options Name=&quot;City&quot; Engine=&quot;MyISAM&quot; Version=&quot;10&quot; Row_format=&quot;Fixed&quot; Rows=&quot;4079&quot;
Avg_row_length=&quot;67&quot; Data_length=&quot;273293&quot; Max_data_length=&quot;18858823439613951&quot;
Index_length=&quot;43008&quot; Data_free=&quot;0&quot; Auto_increment=&quot;4080&quot;
Create_time=&quot;2007-03-31 01:47:01&quot; Update_time=&quot;2007-03-31 01:47:02&quot;
Collation=&quot;latin1_swedish_ci&quot; Create_options=&quot;&quot; Comment=&quot;&quot; /&gt;
&lt;/table_structure&gt;
&lt;table_data name=&quot;City&quot;&gt;
&lt;row&gt;
&lt;field name=&quot;ID&quot;&gt;1&lt;/field&gt;
&lt;field name=&quot;Name&quot;&gt;Kabul&lt;/field&gt;
&lt;field name=&quot;CountryCode&quot;&gt;AFG&lt;/field&gt;
&lt;field name=&quot;District&quot;&gt;Kabol&lt;/field&gt;
&lt;field name=&quot;Population&quot;&gt;1780000&lt;/field&gt;
&lt;/row&gt;
<i>...</i>
&lt;row&gt;
&lt;field name=&quot;ID&quot;&gt;4079&lt;/field&gt;
&lt;field name=&quot;Name&quot;&gt;Rafah&lt;/field&gt;
&lt;field name=&quot;CountryCode&quot;&gt;PSE&lt;/field&gt;
&lt;field name=&quot;District&quot;&gt;Rafah&lt;/field&gt;
&lt;field name=&quot;Population&quot;&gt;92020&lt;/field&gt;
&lt;/row&gt;
&lt;/table_data&gt;
&lt;/database&gt;
&lt;/mariadb-dump&gt;</pre>  <p>You can also set the following variables by using <b>--</b><b></b><i>var_name</i><b>=</b><b></b><i>value</i> syntax:</p>

<p>•max_allowed_packet</p><p>The maximum size of the buffer for client/server communication. The maximum is 1GB.</p> 
<p>•max_statement_time</p><p>A query that has taken more than max_statement_time seconds will be aborted and the backup will fail. The argument will be treated as a decimal value with microsecond precision. A value of 0 (default) means no timeout. The maximum timeout is 31536000 seconds.</p> 
<p>•net_buffer_length</p><p>The initial size of the buffer for client/server communication. When creating multiple-row INSERT statements (as with the <b>--extended-insert</b> or <b>--opt</b> option), <b>mariadb-dump</b> creates rows up to net_buffer_length length. If you increase this variable, you should also ensure that the net_buffer_length variable in the MariaDB server is at least this large.</p> <p>A common use of <b>mariadb-dump</b> is for making a backup of an entire database:</p>
 <pre>shell&gt; <b>mariadb-dump </b><b></b><i>db_name</i><b> &gt; </b><b></b><i>backup-file.sql</i></pre> <p>You can load the dump file back into the server like this:</p>
 <pre>shell&gt; <b>mariadb </b><b></b><i>db_name</i><b> &lt; </b><b></b><i>backup-file.sql</i></pre> <p>Or like this:</p>
 <pre>shell&gt; <b>mariadb -e &quot;source </b><b></b><i>/path-to-backup/backup-file.sql</i><b>&quot; </b><b></b><i>db_name</i></pre> <p><b>mariadb-dump</b> is also very useful for populating databases by copying data from one MariaDB server to another:</p>
 <pre>shell&gt; <b>mariadb-dump --opt </b><b></b><i>db_name</i><b> | mariadb --host=</b><b></b><i>remote_host</i><b> -C </b><b></b><i>db_name</i></pre> <p>It is possible to dump several databases with one command:</p>
 <pre>shell&gt; <b>mariadb-dump --databases </b><b></b><i>db_name1</i><b> [</b><b></b><i>db_name2</i><b> ...] &gt; my_databases.sql</b></pre> <p>To dump all databases, use the <b>--all-databases</b> option:</p>
 <pre>shell&gt; <b>mariadb-dump --all-databases &gt; all_databases.sql</b></pre> <p>For InnoDB tables, <b>mariadb-dump</b> provides a way of making an online backup:</p>
 <pre>shell&gt; <b>mariadb-dump --all-databases --single-transaction &gt; all_databases.sql</b></pre> <p>This backup acquires a global read lock on all tables (using FLUSH TABLES WITH READ LOCK) at the beginning of the dump. As soon as this lock has been acquired, the binary log coordinates are read and the lock is released. If long updating statements are running when the FLUSH statement is issued, the MariaDB server may get stalled until those statements finish. After that, the dump becomes lock free and does not disturb reads and writes on the tables. If the update statements that the MariaDB server receives are short (in terms of execution time), the initial lock period should not be noticeable, even with many updates.</p>
<p>For point-in-time recovery (also known as “roll-forward,” when you need to restore an old backup and replay the changes that happened since that backup), it is often useful to rotate the binary log or at least know the binary log coordinates to which the dump corresponds:</p>
 <pre>shell&gt; <b>mariadb-dump --all-databases --master-data=2 &gt; all_databases.sql</b></pre> <p>Or:</p>
 <pre>shell&gt; <b>mariadb-dump --all-databases --flush-logs --master-data=2</b>
              <b>&gt; all_databases.sql</b></pre> <p>The <b>--master-data</b> and <b>--single-transaction</b> options can be used simultaneously, which provides a convenient way to make an online backup suitable for use prior to point-in-time recovery if tables are stored using the InnoDB storage engine.</p>
<p>If you encounter problems backing up views, please read the section that covers restrictions on views which describes a workaround for backing up views when this fails due to insufficient privileges.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
