---
title: "mariadb-binlog(1)"
name: "mariadb-binlog"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-binlog/"
description: "mariadb-binlog – utility for processing binary log files (mariadb-binlog is now a symlink to mariadb-binlog)"
---

<p>mariadb-binlog – utility for processing binary log files (mariadb-binlog is now a symlink to mariadb-binlog)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-binlog [options]
    log_file ...</code></pre><h2>DESCRIPTION</h2>
<p>The server's binary log consists of files containing “events” that describe modifications to database contents. The server writes these files in binary format. To display their contents in text format, use the <b>mariadb-binlog</b> utility. You can also use <b>mariadb-binlog</b> to display the contents of relay log files written by a slave server in a replication setup because relay logs have the same format as binary logs.</p>
<p>Invoke <b>mariadb-binlog</b> like this:</p>
 <pre>shell&gt; <b>mariadb-binlog [</b><b></b><i>options</i><b>] </b><b></b><i>log_file</i><b> ...</b></pre> <p>For example, to display the contents of the binary log file named binlog.000003, use this command:</p>
 <pre>shell&gt; <b>mariadb-binlog binlog.0000003</b></pre> <p>The output includes events contained in binlog.000003. For statement-based logging, event information includes the SQL statement, the ID of the server on which it was executed, the timestamp when the statement was executed, how much time it took, and so forth. For row-based logging, the event indicates a row change rather than an SQL statement.</p>
<p>Events are preceded by header comments that provide additional information. For example:</p>
 <pre># at 141
#100309  9:28:36 server id 123  end_log_pos 245
  Query thread_id=3350  exec_time=11  error_code=0</pre> <p>In the first line, the number following at indicates the starting position of the event in the binary log file.</p>
<p>The second line starts with a date and time indicating when the statement started on the server where the event originated. For replication, this timestamp is propagated to slave servers. server id is the server_id value of the server where the event originated. end_log_pos indicates where the next event starts (that is, it is the end position of the current event + 1). thread_id indicates which thread executed the event. exec_time is the time spent executing the event, on a master server. On a slave, it is the difference of the end execution time on the slave minus the beginning execution time on the master. The difference serves as an indicator of how much replication lags behind the master. error_code indicates the result from executing the event. Zero means that no error occurred.</p>
<p>The output from <b>mariadb-binlog</b> can be re-executed (for example, by using it as input to <b>mariadb</b>) to redo the statements in the log. This is useful for recovery operations after a server crash. For other usage examples, see the discussion later in this section.</p>
<p>Normally, you use <b>mariadb-binlog</b> to read binary log files directly and apply them to the local MariaDB server. It is also possible to read binary logs from a remote server by using the <b>--read-from-remote-server</b> option. To read remote binary logs, the connection parameter options can be given to indicate how to connect to the server. These options are <b>--host</b>, <b>--password</b>, <b>--port</b>, <b>--protocol</b>, <b>--socket</b>, and <b>--user</b>; they are ignored except when you also use the <b>--read-from-remote-server</b> option.</p>
<p><b>mariadb-binlog</b> supports the following options, which can be specified on the command line or in the [mariadb-binlog] and [client] option file groups.</p>

<p>•<b>--help</b>, <b>-?</b></p><p>Display a help message and exit.</p> 
<p>•<b>--base64-output=</b><b></b><i>value</i><b></b></p><p>This option determines when events should be displayed encoded as base-64 strings using BINLOG statements. The option has these allowable values (not case sensitive):</p>

<p>•AUTO (&quot;automatic&quot;) or UNSPEC (&quot;unspecified&quot;) displays BINLOG statements automatically when necessary (that is, for format description events and row events). This is the default if no <b>--base64-output</b> option is given.</p>
<p><br/>
<b>Note</b>
<br/>
Automatic BINLOG display is the only safe behavior if you intend to use the output of <b>mariadb-binlog</b> to re-execute binary log file contents. The other option values are intended only for debugging or testing purposes because they may produce output that does not include all events in executable form.</p> 
<p>•NEVER causes BINLOG statements not to be displayed. <b>mariadb-binlog</b> exits with an error if a row event is found that must be displayed using BINLOG.</p>

<p>•DECODE-ROWS specifies to <b>mariadb-binlog</b> that you intend for row events to be decoded and displayed as commented SQL statements by also specifying the <b>--verbose</b> option. Like NEVER, DECODE-ROWS suppresses display of BINLOG statements, but unlike NEVER, it does not exit with an error if a row event is found.</p>
<p>The <b>--base64-output</b> can be given as <b>--base64-output</b> or <b>--skip-base64-output</b> (with the sense of AUTO or NEVER).</p><p>For examples that show the effect of <b>--base64-output</b> and <b>--verbose</b> on row event output, see the section called “MARIADB-BINLOG ROW EVENT DISPLAY”.</p> 
<p>•<b>--binlog-row-event-max-size=</b><b></b><i>path</i></p><p>The directory where character sets are installed.</p> 
<p>•<b>--character-sets-dir=</b><b></b><i>path</i></p><p>The directory where character sets are installed.</p> 
<p>•<b>--database=</b><b></b><i>db_name</i>, <b>-d </b><b></b><i>db_name</i></p><p>This option causes <b>mariadb-binlog</b> to output entries from the binary log (local log only) that occur while <i>db_name</i> has been selected as the default database by USE.</p>
<p>The <b>--database</b> option for <b>mariadb-binlog</b> is similar to the <b>--binlog-do-db</b> option for <b>mariadbd</b>, but can be used to specify only one database. If <b>--database</b> is given multiple times, only the last instance is used.</p>
<p>The effects of this option depend on whether the statement-based or row-based logging format is in use, in the same way that the effects of <b>--binlog-do-db</b> depend on whether statement-based or row-based logging is in use.</p>
<p><b>Statement-based logging</b>. The <b>--database</b> option works as follows:</p>

<p>•While <i>db_name</i> is the default database, statements are output whether they modify tables in <i>db_name</i> or a different database.</p>

<p>•Unless <i>db_name</i> is selected as the default database, statements are not output, even if they modify tables in <i>db_name</i>.</p>

<p>•There is an exception for CREATE DATABASE, ALTER DATABASE, and DROP DATABASE. The database being <i>created, altered, or dropped</i> is considered to be the default database when determining whether to output the statement.</p>
<p>Suppose that the binary log was created by executing these statements using statement-based-logging:</p> <pre>INSERT INTO test.t1 (i) VALUES(100);
INSERT INTO db2.t2 (j)  VALUES(200);
USE test;
INSERT INTO test.t1 (i) VALUES(101);
INSERT INTO t1 (i)      VALUES(102);
INSERT INTO db2.t2 (j)  VALUES(201);
USE db2;
INSERT INTO test.t1 (i) VALUES(103);
INSERT INTO db2.t2 (j)  VALUES(202);
INSERT INTO t2 (j)      VALUES(203);</pre> <p><b>mariadb-binlog --database=test</b> does not output the first two INSERT statements because there is no default database. It outputs the three INSERT statements following USE test, but not the three INSERT statements following USE db2.</p>
<p><b>mariadb-binlog --database=db2</b> does not output the first two INSERT statements because there is no default database. It does not output the three INSERT statements following USE test, but does output the three INSERT statements following USE db2.</p>
<p><b>Row-based logging</b>. <b>mariadb-binlog</b> outputs only entries that change tables belonging to <i>db_name</i>. The default database has no effect on this. Suppose that the binary log just described was created using row-based logging rather than statement-based logging. <b>mariadb-binlog --database=test</b> outputs only those entries that modify t1 in the test database, regardless of whether USE was issued or what the default database is. If a server is running with binlog_format set to MIXED and you want it to be possible to use <b>mariadb-binlog</b> with the <b>--database</b> option, you must ensure that tables that are modified are in the database selected by USE. (In particular, no cross-database updates should be used.)</p>

<p><br/>
<b>Note</b>
<br/>
This option did not work correctly for <b>mariadb-binlog</b> with row-based logging prior to MySQL 5.1.37.</p> 
<p>•<b>--debug[=</b><b></b><i>debug_options</i><b>]</b>, <b>-# [</b><b></b><i>debug_options</i><b>]</b></p><p>Write a debugging log. A typical <i>debug_options</i> string is 'd:t:o,<i>file_name</i>'. The default is 'd:t:o,/tmp/mariadb-binlog.trace'.</p> 
<p>•<b>--debug-check</b></p><p>Print some debugging information when the program exits.</p> 
<p>•<b>--debug-info</b></p><p>Print debugging information and memory and CPU usage statistics when the program exits.</p> 
<p>•<b>--defaults-extra-file=</b><b></b><i>name</i></p><p>Read this file after the global files are read.</p> 
<p>•<b>--defaults-file=</b><b></b><i>name</i></p><p>Only read default options from the given file.</p> 
<p>•<b>--default-auth=</b><b></b><i>name</i></p><p>Default authentication client-side plugin to use.</p> 
<p>•<b>--disable-log-bin</b>, <b>-D</b></p><p>Disable binary logging. This is useful for avoiding an endless loop if you use the <b>--to-last-log</b> option and are sending the output to the same MariaDB server. This option also is useful when restoring after a crash to avoid duplication of the statements you have logged.</p>
<p>This option requires that you have the SUPER privilege. It causes <b>mariadb-binlog</b> to include a SET sql_log_bin = 0 statement in its output to disable binary logging of the remaining output. The SET statement is ineffective unless you have the SUPER privilege.</p> 
<p>•<b>--flashback</b>, <b>-B</b></p><p>Support flashback mode.</p> 
<p>•<b>--force-if-open</b></p><p>Force if binlog was not closed properly. Defaults to on; use <b>--skip-force-if-open</b> to disable.</p> 
<p>•<b>--force-read</b>, <b>-f</b></p><p>With this option, if <b>mariadb-binlog</b> reads a binary log event that it does not recognize, it prints a warning, ignores the event, and continues. Without this option, <b>mariadb-binlog</b> stops if it reads such an event.</p> 
<p>•<b>--hexdump</b>, <b>-H</b></p><p>Display a hex dump of the log in comments, as described in the section called “MARIADB-BINLOG HEX DUMP FORMAT”. The hex output can be helpful for replication debugging.</p> 
<p>•<b>--host=</b><b></b><i>host_name</i>, <b>-h </b><b></b><i>host_name</i></p><p>Get the binary log from the MariaDB server on the given host.</p> 
<p>•<b>--local-load=</b><b></b><i>path</i>, <b>-l </b><b></b><i>path</i></p><p>Prepare local temporary files for LOAD DATA INFILE in the specified directory.</p> 
<p>•<b>--no-defaults</b></p><p>Don't read default options from any option file.</p> 
<p>•<b>--offset=</b><b></b><i>N</i>, <b>-o </b><b></b><i>N</i></p><p>Skip the first <i>N</i> entries in the log.</p> 
<p>•<b>--open-files-limit=</b><b></b><i>NUM</i></p><p>Sets the open_files_limit variable, which is used to reserve file descriptors for <b>mariadb-binlog</b>.</p> 
<p>•<b>--password[=</b><b></b><i>password</i><b>]</b>, <b>-p[</b><b></b><i>password</i><b>]</b></p><p>The password to use when connecting to the server. If you use the short option form (<b>-p</b>), you <i>cannot</i> have a space between the option and the password. If you omit the <i>password</i> value following the <b>--password</b> or <b>-p</b> option on the command line, <b>mariadb-binlog</b> prompts for one.</p>
<p>Specifying a password on the command line should be considered insecure. You can use an option file to avoid giving the password on the command line.</p> 
<p>•<b>--plugin-dir=</b><i>dir_name</i></p><p>Directory for client-side plugins.</p> 
<p>•<b>--print-defaults</b></p><p>Print the program argument list from all option files and exit.</p> 
<p>•<b>--port=</b><b></b><i>port_num</i>, <b>-P </b><b></b><i>port_num</i></p><p>The TCP/IP port number to use for connecting to a remote server, or <b>0</b> for default to, in order of preference, <b>my.cnf</b>, <b>$MYSQL_TCP_PORT</b>, <b>/etc/services</b>, built-in default (3306). Forces --protocol=tcp when specified on the command line without other connection properties.</p> 
<p>•<b>--protocol={TCP|SOCKET|PIPE|MEMORY}</b></p><p>The connection protocol to use for connecting to the server. It is useful when the other connection parameters normally would cause a protocol to be used other than the one you want.</p> 
<p>•<b>--raw</b></p><p>Requires <b>-R</b>. Output raw binlog data instead of SQL statements. Output files named after server logs.</p> 
<p>•<b>--read-from-remote-server</b>, <b>-R</b></p><p>Read the binary log from a MariaDB server rather than reading a local log file. Any connection parameter options are ignored unless this option is given as well. These options are <b>--host</b>, <b>--password</b>, <b>--port</b>, <b>--protocol</b>, <b>--socket</b>, and <b>--user</b>.</p>
<p>This option requires that the remote server be running. It works only for binary log files on the remote server, not relay log files.</p> 
<p>•<b>--result-file=</b><b></b><i>name</i>, <b>-r </b><b></b><i>name</i></p><p>Direct output to the given file. With --raw this is a prefix for the file names.</p> 
<p>•<b>--rewrite-db=</b><b></b><i>name</i>, <b>-r </b><b></b><i>name</i></p><p>Updates to a database with a different name than the original. Example: <b>rewrite-db='from-&gt;to'</b>. For events that are binlogged as statements, rewriting the database constitutes changing a statement's default database from <i>db1</i><b> to </b><i>db2</i>. There is no statement analysis or rewrite of any kind, that is, if one specifies <b>&quot;db1.tbl&quot;</b> in the statement explicitly, that occurrence won't be changed to <b>&quot;db2.tbl&quot;</b>. Row-based events are rewritten correctly to use the new database name. Filtering (e.g. with <b>--database=name</b>) happens after the database rewrites have been performed. If you use this option on the command line and <b>&quot;&gt;&quot;</b> has a special meaning to your command interpreter, quote the value (e.g. <b>--rewrite-db=&quot;oldname-&gt;newname&quot;</b>.</p> 
<p>•<b>--server-id=</b><b></b><i>id</i></p><p>Display only those events created by the server having the given server ID.</p> 
<p>•<b>--set-charset=</b><b></b><i>charset_name</i></p><p>Add a SET NAMES <i>charset_name</i> statement to the output to specify the character set to be used for processing log files.</p> 
<p>•<b>--short-form</b>, <b>-s</b></p><p>Display only the statements contained in the log, no extra info and no row-based events. This is for testing only, and should not be used in production systems. If you want to suppress base64-output, consider using <b>--base64-output=never</b> instead.</p> 
<p>•<b>--socket=</b><b></b><i>path</i>, <b>-S </b><b></b><i>path</i></p><p>For connections to localhost, the Unix socket file to use, or, on Windows, the name of the named pipe to use. Forces --protocol=socket when specified on the command line without other connection properties; on Windows, forces --protocol=pipe.</p> 
<p>•<b>--start-datetime=</b><b></b><i>datetime</i></p><p>Start reading the binary log at the first event having a timestamp equal to or later than the <i>datetime</i> argument. The <i>datetime</i> value is relative to the local time zone on the machine where you run <b>mariadb-binlog</b>. The value should be in a format accepted for the DATETIME or TIMESTAMP data types. For example:</p>
 <pre>shell&gt; <b>mariadb-binlog --start-datetime=&quot;2014-12-25 11:25:56&quot; binlog.000003</b></pre> <p>This option is useful for point-in-time recovery.</p> 
<p>•<b>--start-position=</b><b></b><i>N</i>, <b>-j </b><b></b><i>N</i></p><p>Start reading the binary log at <i>N</i>. Type can either be a positive integer or a GTID list. When using a positive integer, the value only applies to the first binlog passed on the command line, and the first event that has a position equal to or greater than <i>N</i> is printed. In GTID mode, multiple GTIDs can be passed as a comma separated list, where each must have a unique domain id. The list represents the gtid binlog state that the client (another &quot;slave&quot; server) is aware of. Therefore, each GTID is exclusive; only events after a given sequence number will be printed to allow users to receive events after their current state.</p>
<p>This option is useful for point-in-time recovery.</p> 
<p>•<b>--gtid-strict-mode</b></p><p>Process binlog according to gtid-strict-mode specification. The start, stop positions are verified to satisfy start &lt; stop comparison condition. Sequence numbers of any gtid domain must comprise monotically growing sequence.</p> 
<p>•<b>--stop-datetime=</b><b></b><i>datetime</i></p><p>Stop reading the binary log at the first event having a timestamp equal to or later than the <i>datetime</i> argument. This option is useful for point-in-time recovery. See the description of the <b>--start-datetime</b> option for information about the <i>datetime</i> value.</p>
<p>This option is useful for point-in-time recovery.</p> 
<p>•<b>--stop-never</b></p><p>Wait for more data from the server instead of stopping at the end of the last log. Implies <b>--to-last-log</b>.</p> 
<p>•<b>--stop-never-slave-server-id</b></p><p>The slave server_id used for <b>--read-from-remote-server --stop-never</b>.</p> 
<p>•<b>--stop-position=</b><b></b><i>N</i></p><p>Stop reading the binary log at the first event having a position equal to or greater than <i>N</i>. Type can either be a positive integer or a GTID list. When using a positive integer, the value only applies to the last log file named on the command line. When in GTID mode, multiple GTIDs can be passed as a comma separated list, where each must have a unique domain id. Each GTID is inclusive; only events up to the given sequence numbers are printed.</p>
<p>This option is useful for point-in-time recovery.</p> 
<p>•<b>--table</b>, <b>-T</b></p><p>List entries for just this table (local log only).</p> 
<p>• <b>--to-last-log</b>, <b>-t</b></p><p>Do not stop at the end of the requested binary log from a MariaDB server, but rather continue printing until the end of the last binary log. If you send the output to the same MariaDB server, this may lead to an endless loop, so this option requires <b>--read-from-remote-server</b>.</p> 
<p>•<b>--user=</b><b></b><i>user_name</i>, <b>-u </b><b></b><i>user_name</i></p><p>The MariaDB username to use when connecting to a remote server.</p> 
<p>•<b>--verbose</b>, <b>-v</b></p><p>Reconstruct row events and display them as commented SQL statements. If this option is given twice, the output includes comments to indicate column data types and some metadata. If this option is given three times, the output includes diagnostic warnings about event integrity before program exit.</p>
<p>For examples that show the effect of <b>--base64-output</b> and <b>--verbose</b> on row event output, see the section called “MARIADB-BINLOG ROW EVENT DISPLAY”.</p> 
<p>•<b>--version</b>, <b>-V</b></p><p>Display version information and exit.</p> <p>You can also set the following variable by using <b>--</b><b></b><i>var_name</i><b>=</b><b></b><i>value</i> syntax:</p>

<p>•open_files_limit</p><p>Specify the number of open file descriptors to reserve.</p> <p>You can pipe the output of <b>mariadb-binlog</b> into the <b>mariadb</b> client to execute the events contained in the binary log. This technique is used to recover from a crash when you have an old backup. For example:</p>
 <pre>shell&gt; <b>mariadb-binlog binlog.000001 | mariadb -u root -p</b></pre> <p>Or:</p>
 <pre>shell&gt; <b>mariadb-binlog binlog.[0-9]* | mariadb -u root -p</b></pre> <p>You can also redirect the output of <b>mariadb-binlog</b> to a text file instead, if you need to modify the statement log first (for example, to remove statements that you do not want to execute for some reason). After editing the file, execute the statements that it contains by using it as input to the <b>mariadb</b> program:</p>
 <pre>shell&gt; <b>mariadb-binlog binlog.000001 &gt; tmpfile</b>
shell&gt; ... <i>edit tmpfile</i> ...
shell&gt; <b>mariadb -u root -p &lt; tmpfile</b></pre> <p>When <b>mariadb-binlog</b> is invoked with the <b>--start-position</b> option, it displays only those events with an offset in the binary log greater than or equal to a given position (the given position must match the start of one event). It also has options to stop and start when it sees an event with a given date and time. This enables you to perform point-in-time recovery using the <b>--stop-datetime</b> option (to be able to say, for example, “roll forward my databases to how they were today at 10:30 a.m.”).</p>
<p>If you have more than one binary log to execute on the MariaDB server, the safe method is to process them all using a single connection to the server. Here is an example that demonstrates what may be <i>unsafe</i>:</p>
 <pre>shell&gt; <b>mariadb-binlog binlog.000001 | mariadb -u root -p # DANGER!!</b>
shell&gt; <b>mariadb-binlog binlog.000002 | mariadb -u root -p # DANGER!!</b></pre> <p>Processing binary logs this way using different connections to the server causes problems if the first log file contains a CREATE TEMPORARY TABLE statement and the second log contains a statement that uses the temporary table. When the first <b>mariadb</b> process terminates, the server drops the temporary table. When the second <b>mariadb</b> process attempts to use the table, the server reports “unknown table.”</p>
<p>To avoid problems like this, use a <i>single</i> <b>mariadb</b> process to execute the contents of all binary logs that you want to process. Here is one way to do so:</p>
 <pre>shell&gt; <b>mariadb-binlog binlog.000001 binlog.000002 | mariadb -u root -p</b></pre> <p>Another approach is to write all the logs to a single file and then process the file:</p>
 <pre>shell&gt; <b>mariadb-binlog binlog.000001 &gt;  /tmp/statements.sql</b>
shell&gt; <b>mariadb-binlog binlog.000002 &gt;&gt; /tmp/statements.sql</b>
shell&gt; <b>mariadb -u root -p -e &quot;source /tmp/statements.sql&quot;</b></pre> <p><b>mariadb-binlog</b> can produce output that reproduces a LOAD DATA INFILE operation without the original data file. <b>mariadb-binlog</b> copies the data to a temporary file and writes a LOAD DATA LOCAL INFILE statement that refers to the file. The default location of the directory where these files are written is system-specific. To specify a directory explicitly, use the <b>--local-load</b> option.</p>
<p>Because <b>mariadb-binlog</b> converts LOAD DATA INFILE statements to LOAD DATA LOCAL INFILE statements (that is, it adds LOCAL), both the client and the server that you use to process the statements must be configured with the LOCAL capability enabled.</p>

<p><br/>
<b>Warning</b>
</p><p>The temporary files created for LOAD DATA LOCAL statements are <i>not</i> automatically deleted because they are needed until you actually execute those statements. You should delete the temporary files yourself after you no longer need the statement log. The files can be found in the temporary file directory and have names like <i>original_file_name-#-#</i>.</p>
 <h2>MARIADB-BINLOG HEX DUMP FORMAT</h2>
<p>The <b>--hexdump</b> option causes <b>mariadb-binlog</b> to produce a hex dump of the binary log contents:</p>
 <pre>shell&gt; <b>mariadb-binlog --hexdump master-bin.000001</b></pre> <p>The hex output consists of comment lines beginning with #, so the output might look like this for the preceding command:</p>
 <pre>/*!40019 SET @@session.max_delayed_threads=0*/;
/*!50003 SET @OLD_COMPLETION_TYPE=@@COMPLETION_TYPE,COMPLETION_TYPE=0*/;
# at 4
#051024 17:24:13 server id 1  end_log_pos 98
# Position  Timestamp   Type   Master ID        Size      Master Pos    Flags
# 00000004 9d fc 5c 43   0f   01 00 00 00   5e 00 00 00   62 00 00 00   00 00
# 00000017 04 00 35 2e 30 2e 31 35  2d 64 65 62 75 67 2d 6c |..5.0.15.debug.l|
# 00000027 6f 67 00 00 00 00 00 00  00 00 00 00 00 00 00 00 |og..............|
# 00000037 00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00 |................|
# 00000047 00 00 00 00 9d fc 5c 43  13 38 0d 00 08 00 12 00 |.......C.8......|
# 00000057 04 04 04 04 12 00 00 4b  00 04 1a                |.......K...|
#       Start: binlog v 4, server v 5.0.15-debug-log created 051024 17:24:13
#       at startup
ROLLBACK;</pre> <p>Hex dump output currently contains the elements in the following list. This format is subject to change. (For more information about binary log format, see <b>http://forge.mysql.com/wiki/MySQL_Internals_Binary_Log</b>.)</p>

<p>•Position: The byte position within the log file.</p>

<p>•Timestamp: The event timestamp. In the example shown, '9d fc 5c 43' is the representation of '051024 17:24:13' in hexadecimal.</p>

<p>•Type: The event type code. In the example shown, '0f' indicates a FORMAT_DESCRIPTION_EVENT. The following table lists the possible type codes.</p><table border="1" style="border-style: solid;"> <tr> <td>Type</td> <td>Name</td> <td>Meaning</td> </tr> <tr> <td>00</td> <td>UNKNOWN_EVENT</td> <td>This event should never be present in the log.</td> </tr> <tr> <td>01</td> <td>START_EVENT_V3</td> <td>This indicates the start of a log file written by MySQL 4 or earlier.</td> </tr> <tr> <td>02</td> <td>QUERY_EVENT</td> <td>The most common type of events. These contain statements executed on the master.</td> </tr> <tr> <td>03</td> <td>STOP_EVENT</td> <td>Indicates that master has stopped.</td> </tr> <tr> <td>04</td> <td>ROTATE_EVENT</td> <td>Written when the master switches to a new log file.</td> </tr> <tr> <td>05</td> <td>INTVAR_EVENT</td> <td>Used for AUTO_INCREMENT values or when the LAST_INSERT_ID() function is used in the statement.</td> </tr> <tr> <td>06</td> <td>LOAD_EVENT</td> <td>Used for LOAD DATA INFILE in MySQL 3.23.</td> </tr> <tr> <td>07</td> <td>SLAVE_EVENT</td> <td>Reserved for future use.</td> </tr> <tr> <td>08</td> <td>CREATE_FILE_EVENT</td> <td>Used for LOAD DATA INFILE statements. This indicates the start of execution of such a statement. A temporary file is created on the slave. Used in MySQL 4 only.</td> </tr> <tr> <td>09</td> <td>APPEND_BLOCK_EVENT</td> <td>Contains data for use in a LOAD DATA INFILE statement. The data is stored in the temporary file on the slave.</td> </tr> <tr> <td>0a</td> <td>EXEC_LOAD_EVENT</td> <td>Used for LOAD DATA INFILE statements. The contents of the temporary file is stored in the table on the slave. Used in MySQL 4 only.</td> </tr> <tr> <td>0b</td> <td>DELETE_FILE_EVENT</td> <td>Rollback of a LOAD DATA INFILE statement. The temporary file should be deleted on the slave.</td> </tr> <tr> <td>0c</td> <td>NEW_LOAD_EVENT</td> <td>Used for LOAD DATA INFILE in MySQL 4 and earlier.</td> </tr> <tr> <td>0d</td> <td>RAND_EVENT</td> <td>Used to send information about random values if the RAND() function is used in the statement.</td> </tr> <tr> <td>0e</td> <td>USER_VAR_EVENT</td> <td>Used to replicate user variables.</td> </tr> <tr> <td>0f</td> <td>FORMAT_DESCRIPTION_EVENT</td> <td>This indicates the start of a log file written by MySQL 5 or later.</td> </tr>
</table>
<table border="1" style="border-style: solid;"> <tr> <td>10</td> <td>XID_EVENT</td> <td>Event indicating commit of an XA transaction.</td> </tr> <tr> <td>11</td> <td>BEGIN_LOAD_QUERY_EVENT</td> <td>Used for LOAD DATA INFILE statements in MySQL 5 and later.</td> </tr> <tr> <td>12</td> <td>EXECUTE_LOAD_QUERY_EVENT</td> <td>Used for LOAD DATA INFILE statements in MySQL 5 and later.</td> </tr> <tr> <td>13</td> <td>TABLE_MAP_EVENT</td> <td>Information about a table definition. Used in MySQL 5.1.5 and later.</td> </tr> <tr> <td>14</td> <td>PRE_GA_WRITE_ROWS_EVENT</td> <td>Row data for a single table that should be created. Used in MySQL 5.1.5 to 5.1.17.</td> </tr> <tr> <td>15</td> <td>PRE_GA_UPDATE_ROWS_EVENT</td> <td>Row data for a single table that needs to be updated. Used in MySQL 5.1.5 to 5.1.17.</td> </tr> <tr> <td>16</td> <td>PRE_GA_DELETE_ROWS_EVENT</td> <td>Row data for a single table that should be deleted. Used in MySQL 5.1.5 to 5.1.17.</td> </tr> <tr> <td>17</td> <td>WRITE_ROWS_EVENT</td> <td>Row data for a single table that should be created. Used in MySQL 5.1.18 and later.</td> </tr> <tr> <td>18</td> <td>UPDATE_ROWS_EVENT</td> <td>Row data for a single table that needs to be updated. Used in MySQL 5.1.18 and later.</td> </tr> <tr> <td>19</td> <td>DELETE_ROWS_EVENT</td> <td>Row data for a single table that should be deleted. Used in MySQL 5.1.18 and later.</td> </tr> <tr> <td>1a</td> <td>INCIDENT_EVENT</td> <td>Something out of the ordinary happened. Added in MySQL 5.1.18.</td> </tr>
</table>
  <pre>•
Master ID: The server ID of the master that created the event.</pre>  <pre>•
Size: The size in bytes of the event.</pre>  <pre>•
Master Pos: The position of the next event in the original master log file.</pre>  <pre>•
Flags: 16 flags. Currently, the following flags are used. The others are reserved for future use.</pre>
<table border="1" style="border-style: solid;"> <tr> <td>Flag</td> <td>Name</td> <td>Meaning</td> </tr> <tr> <td>01</td> <td>LOG_EVENT_BINLOG_IN_USE_F</td> <td>Log file correctly closed. (Used only in FORMAT_DESCRIPTION_EVENT.) If this flag is set (if the flags are, for example, '01 00') in a FORMAT_DESCRIPTION_EVENT, the log file has not been properly closed. Most probably this is because of a master crash (for example, due to power failure).</td> </tr>
</table>
<table border="1" style="border-style: solid;"> <tr> <td>02</td> <td> </td> <td>Reserved for future use.</td> </tr> <tr> <td>04</td> <td>LOG_EVENT_THREAD_SPECIFIC_F</td> <td>Set if the event is dependent on the connection it was executed in (for example, '04 00'), for example, if the event uses temporary tables.</td> </tr>
</table>
<table border="1" style="border-style: solid;"> <tr> <td>08</td> <td>LOG_EVENT_SUPPRESS_USE_F</td> <td>Set in some circumstances when the event is not dependent on the default database.</td> </tr>
</table>
 <h2>MARIADB-BINLOG ROW EVENT DISPLAY</h2>
<p>The following examples illustrate how <b>mariadb-binlog</b> displays row events that specify data modifications. These correspond to events with the WRITE_ROWS_EVENT, UPDATE_ROWS_EVENT, and DELETE_ROWS_EVENT type codes. The <b>--base64-output=DECODE-ROWS</b> and <b>--verbose</b> options may be used to affect row event output.</p>
<p>Suppose that the server is using row-based binary logging and that you execute the following sequence of statements:</p>
 <pre>CREATE TABLE t
(
  id   INT NOT NULL,
  name VARCHAR(20) NOT NULL,
  date DATE NULL
) ENGINE = InnoDB;
START TRANSACTION;
INSERT INTO t VALUES(1, 'apple', NULL);
UPDATE t SET name = 'pear', date = '2009-01-01' WHERE id = 1;
DELETE FROM t WHERE id = 1;
COMMIT;</pre> <p>By default, <b>mariadb-binlog</b> displays row events encoded as base-64 strings using BINLOG statements. Omitting extraneous lines, the output for the row events produced by the preceding statement sequence looks like this:</p>
 <pre>shell&gt; <b>mariadb-binlog </b><b></b><i>log_file</i>
...
# at 218
#080828 15:03:08 server id 1  end_log_pos 258 	Write_rows: table id 17 flags: STMT_END_F
BINLOG 'fAS3SBMBAAAALAAAANoAAAAAABEAAAAAAAAABHRlc3QAAXQAAwMPCgIUAAQ=
fAS3SBcBAAAAKAAAAAIBAAAQABEAAAAAAAEAA//8AQAAAAVhcHBsZQ=='/*!*/;
...
# at 302
#080828 15:03:08 server id 1  end_log_pos 356 	Update_rows: table id 17 flags: STMT_END_F
BINLOG 'fAS3SBMBAAAALAAAAC4BAAAAABEAAAAAAAAABHRlc3QAAXQAAwMPCgIUAAQ=
fAS3SBgBAAAANgAAAGQBAAAQABEAAAAAAAEAA////AEAAAAFYXBwbGX4AQAAAARwZWFyIbIP'/*!*/;
...
# at 400
#080828 15:03:08 server id 1  end_log_pos 442 	Delete_rows: table id 17 flags: STMT_END_F
BINLOG 'fAS3SBMBAAAALAAAAJABAAAAABEAAAAAAAAABHRlc3QAAXQAAwMPCgIUAAQ=
fAS3SBkBAAAAKgAAALoBAAAQABEAAAAAAAEAA//4AQAAAARwZWFyIbIP'/*!*/;</pre> <p>To see the row events as comments in the form of “pseudo-SQL” statements, run <b>mariadb-binlog</b> with the <b>--verbose</b> or <b>-v</b> option. The output will contain lines beginning with ###:</p>
 <pre>shell&gt; <b>mariadb-binlog -v </b><b></b><i>log_file</i>
...
# at 218
#080828 15:03:08 server id 1  end_log_pos 258 	Write_rows: table id 17 flags: STMT_END_F
BINLOG 'fAS3SBMBAAAALAAAANoAAAAAABEAAAAAAAAABHRlc3QAAXQAAwMPCgIUAAQ=
fAS3SBcBAAAAKAAAAAIBAAAQABEAAAAAAAEAA//8AQAAAAVhcHBsZQ=='/*!*/;
### INSERT INTO test.t
### SET
###   @1=1
###   @2='apple'
###   @3=NULL
...
# at 302
#080828 15:03:08 server id 1  end_log_pos 356 	Update_rows: table id 17 flags: STMT_END_F
BINLOG 'fAS3SBMBAAAALAAAAC4BAAAAABEAAAAAAAAABHRlc3QAAXQAAwMPCgIUAAQ=
fAS3SBgBAAAANgAAAGQBAAAQABEAAAAAAAEAA////AEAAAAFYXBwbGX4AQAAAARwZWFyIbIP'/*!*/;
### UPDATE test.t
### WHERE
###   @1=1
###   @2='apple'
###   @3=NULL
### SET
###   @1=1
###   @2='pear'
###   @3='2009:01:01'
...
# at 400
#080828 15:03:08 server id 1  end_log_pos 442 	Delete_rows: table id 17 flags: STMT_END_F
BINLOG 'fAS3SBMBAAAALAAAAJABAAAAABEAAAAAAAAABHRlc3QAAXQAAwMPCgIUAAQ=
fAS3SBkBAAAAKgAAALoBAAAQABEAAAAAAAEAA//4AQAAAARwZWFyIbIP'/*!*/;
### DELETE FROM test.t
### WHERE
###   @1=1
###   @2='pear'
###   @3='2009:01:01'</pre> <p>Specify <b>--verbose</b> or <b>-v</b> twice to also display data types and some metadata for each column. The output will contain an additional comment following each column change:</p>
 <pre>shell&gt; <b>mariadb-binlog -vv </b><b></b><i>log_file</i>
...
# at 218
#080828 15:03:08 server id 1  end_log_pos 258 	Write_rows: table id 17 flags: STMT_END_F
BINLOG 'fAS3SBMBAAAALAAAANoAAAAAABEAAAAAAAAABHRlc3QAAXQAAwMPCgIUAAQ=
fAS3SBcBAAAAKAAAAAIBAAAQABEAAAAAAAEAA//8AQAAAAVhcHBsZQ=='/*!*/;
### INSERT INTO test.t
### SET
###   @1=1 /* INT meta=0 nullable=0 is_null=0 */
###   @2='apple' /* VARSTRING(20) meta=20 nullable=0 is_null=0 */
###   @3=NULL /* VARSTRING(20) meta=0 nullable=1 is_null=1 */
...
# at 302
#080828 15:03:08 server id 1  end_log_pos 356 	Update_rows: table id 17 flags: STMT_END_F
BINLOG 'fAS3SBMBAAAALAAAAC4BAAAAABEAAAAAAAAABHRlc3QAAXQAAwMPCgIUAAQ=
fAS3SBgBAAAANgAAAGQBAAAQABEAAAAAAAEAA////AEAAAAFYXBwbGX4AQAAAARwZWFyIbIP'/*!*/;
### UPDATE test.t
### WHERE
###   @1=1 /* INT meta=0 nullable=0 is_null=0 */
###   @2='apple' /* VARSTRING(20) meta=20 nullable=0 is_null=0 */
###   @3=NULL /* VARSTRING(20) meta=0 nullable=1 is_null=1 */
### SET
###   @1=1 /* INT meta=0 nullable=0 is_null=0 */
###   @2='pear' /* VARSTRING(20) meta=20 nullable=0 is_null=0 */
###   @3='2009:01:01' /* DATE meta=0 nullable=1 is_null=0 */
...
# at 400
#080828 15:03:08 server id 1  end_log_pos 442 	Delete_rows: table id 17 flags: STMT_END_F
BINLOG 'fAS3SBMBAAAALAAAAJABAAAAABEAAAAAAAAABHRlc3QAAXQAAwMPCgIUAAQ=
fAS3SBkBAAAAKgAAALoBAAAQABEAAAAAAAEAA//4AQAAAARwZWFyIbIP'/*!*/;
### DELETE FROM test.t
### WHERE
###   @1=1 /* INT meta=0 nullable=0 is_null=0 */
###   @2='pear' /* VARSTRING(20) meta=20 nullable=0 is_null=0 */
###   @3='2009:01:01' /* DATE meta=0 nullable=1 is_null=0 */</pre> <p>You can tell <b>mariadb-binlog</b> to suppress the BINLOG statements for row events by using the <b>--base64-output=DECODE-ROWS</b> option. This is similar to <b>--base64-output=NEVER</b> but does not exit with an error if a row event is found. The combination of <b>--base64-output=DECODE-ROWS</b> and <b>--verbose</b> provides a convenient way to see row events only as SQL statements:</p>
 <pre>shell&gt; <b>mariadb-binlog -v --base64-output=DECODE-ROWS </b><b></b><i>log_file</i>
...
# at 218
#080828 15:03:08 server id 1  end_log_pos 258 	Write_rows: table id 17 flags: STMT_END_F
### INSERT INTO test.t
### SET
###   @1=1
###   @2='apple'
###   @3=NULL
...
# at 302
#080828 15:03:08 server id 1  end_log_pos 356 	Update_rows: table id 17 flags: STMT_END_F
### UPDATE test.t
### WHERE
###   @1=1
###   @2='apple'
###   @3=NULL
### SET
###   @1=1
###   @2='pear'
###   @3='2009:01:01'
...
# at 400
#080828 15:03:08 server id 1  end_log_pos 442 	Delete_rows: table id 17 flags: STMT_END_F
### DELETE FROM test.t
### WHERE
###   @1=1
###   @2='pear'
###   @3='2009:01:01'</pre> 

<p><br/>
<b>Note</b>
</p><p>You should not suppress BINLOG statements if you intend to re-execute <b>mariadb-binlog</b> output.</p>
 <p>The SQL statements produced by <b>--verbose</b> for row events are much more readable than the corresponding BINLOG statements. However, they do not correspond exactly to the original SQL statements that generated the events. The following limitations apply:</p>

<p>•The original column names are lost and replaced by @<i>N</i>, where <i>N</i> is a column number.</p>

<p>•Character set information is not available in the binary log, which affects string column display:</p>
<p>•There is no distinction made between corresponding binary and nonbinary string types (BINARY and CHAR, VARBINARY and VARCHAR, BLOB and TEXT). The output uses a data type of STRING for fixed-length strings and VARSTRING for variable-length strings.</p>

<p>•For multi-byte character sets, the maximum number of bytes per character is not present in the binary log, so the length for string types is displayed in bytes rather than in characters. For example, STRING(4) will be used as the data type for values from either of these column types:</p> <pre>CHAR(4) CHARACTER SET latin1
CHAR(2) CHARACTER SET ucs2</pre> 
<p>•Due to the storage format for events of type UPDATE_ROWS_EVENT, UPDATE statements are displayed with the WHERE clause preceding the SET clause.</p> <p>Proper interpretation of row events requires the information from the format description event at the beginning of the binary log. Because <b>mariadb-binlog</b> does not know in advance whether the rest of the log contains row events, by default it displays the format description event using a BINLOG statement in the initial part of the output.</p>
<p>If the binary log is known not to contain any events requiring a BINLOG statement (that is, no row events), the <b>--base64-output=NEVER</b> option can be used to prevent this header from being written.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Bug#42941</dd>
</dl>
<p>http://bugs.mysql.com/bug.php?id=42941</p> <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
