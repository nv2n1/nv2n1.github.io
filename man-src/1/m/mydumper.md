---
title: "mydumper(1)"
name: "mydumper"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mydumper/"
description: "mydumper – multi-threaded MySQL dumping"
---

<p>mydumper – multi-threaded MySQL dumping</p> <h2>SYNOPSIS</h2>
<pre><code>mydumper [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>mydumper</b> is a tool used for backing up MySQL database servers much faster than the mysqldump tool distributed with MySQL. It also has the capability to retrieve the binary logs from the remote server at the same time as the dump itself. The advantages of mydumper are:</p> <ul> <li>Parallelism (hence, speed) and performance (avoids expensive character set conversion routines, efficient code overall)</li> <li>Easier to manage output (separate files for tables, dump metadata, etc, easy to view/parse data)</li> <li>Consistency - maintains snapshot across all threads, provides accurate master and slave log positions, etc</li> <li>Manageability - supports PCRE for specifying database and tables inclusions and exclusions</li>
</ul>
<h2>OPTIONS</h2>
<p>The <b>mydumper</b> tool has several available options:</p> <dl> 
<dt><b>--help, -?</b></dt> 
<dd>Show help text</dd>
</dl><dl> 
<dt><b>--defaults-file</b></dt> 
<dd>Use the given option file. If the file does not exist or is otherwise inaccessible, no failure occurs</dd>
</dl><dl> 
<dt><b>--host, -h</b></dt> 
<dd>Hostname of MySQL server to connect to (default localhost)</dd>
</dl><dl> 
<dt><b>--user, -u</b></dt> 
<dd>MySQL username with the correct privileges to execute the dump</dd>
</dl><dl> 
<dt><b>--password, -p</b></dt> 
<dd>The corresponding password for the MySQL user</dd>
</dl><dl> 
<dt><b>--port, -P</b></dt> 
<dd>The port for the MySQL connection. <p><b>NOTE:</b></p> </dd>
</dl> <p>For localhost TCP connections use 127.0.0.1 for <i>--host</i>.</p><dl> 
<dt><b>--socket, -S</b></dt> 
<dd>The UNIX domain socket file to use for the connection</dd>
</dl><dl> 
<dt><b>--database, -B</b></dt> 
<dd>Database to dump</dd>
</dl><dl> 
<dt><b>--tables-list, -T</b></dt> 
<dd>A comma separated list of tables to dump</dd>
</dl><dl> 
<dt><b>--threads, -t</b></dt> 
<dd>The number of threads to use for dumping data, default is 4 <p><b>NOTE:</b></p> </dd>
</dl> <p>Other threads are used in mydumper, this option does not control these</p><dl> 
<dt><b>--outputdir, -o</b></dt> 
<dd>Output directory name, default is export-YYYYMMDD-HHMMSS</dd>
</dl><dl> 
<dt><b>--statement-size, -s</b></dt> 
<dd>The maximum size for an insert statement before breaking into a new statement, default 1,000,000 bytes</dd>
</dl><dl> 
<dt><b>--rows, -r</b></dt> 
<dd>Split table into chunks of this many rows, default unlimited</dd>
</dl><dl> 
<dt><b>--compress, -c</b></dt> 
<dd>Compress the output files</dd>
</dl><dl> 
<dt><b>--compress-input, -C</b></dt> 
<dd>Use client protocol compression for connections to the MySQL server</dd>
</dl><dl> 
<dt><b>--build-empty-files, -e</b></dt> 
<dd>Create empty dump files if there is no data to dump</dd>
</dl><dl> 
<dt><b>--regex, -x</b></dt> 
<dd>A regular expression to match against database and table</dd>
</dl><dl> 
<dt><b>--omit-from-file, -O</b></dt> 
<dd>File containing a list of database.table entries to skip, one per line; the skipped entries have precedence over patterns specified by the regex option</dd>
</dl><dl> 
<dt><b>--ignore-engines, -i</b></dt> 
<dd>Comma separated list of storage engines to ignore</dd>
</dl><dl> 
<dt><b>--no-schemas, -m</b></dt> 
<dd>Do not dump schemas with the data</dd>
</dl><dl> 
<dt><b>--no-data, -d</b></dt> 
<dd>Do not dump table data</dd>
</dl><dl> 
<dt><b>--triggers, -G</b></dt> 
<dd>Dump triggers</dd>
</dl><dl> 
<dt><b>--events, -E</b></dt> 
<dd>Dump events</dd>
</dl><dl> 
<dt><b>--routines, -R</b></dt> 
<dd>Dump stored procedures and functions</dd>
</dl><dl> 
<dt><b>--no-views, -W</b></dt> 
<dd>Do not dump views</dd>
</dl><dl> 
<dt><b>--long-query-guard, -l</b></dt> 
<dd>Timeout for long query execution in seconds, default 60</dd>
</dl><dl> 
<dt><b>--kill-long-queries, -K</b></dt> 
<dd>Kill long running queries instead of aborting the dump</dd>
</dl><dl> 
<dt><b>--version, -V</b></dt> 
<dd>Show the program version and exit</dd>
</dl><dl> 
<dt><b>--verbose, -v</b></dt> 
<dd>The verbosity of messages. 0 = silent, 1 = errors, 2 = warnings, 3 = info. Default is 2.</dd>
</dl><dl> 
<dt><b>--binlogs, -b</b></dt> 
<dd>Get the binlogs from the server as well as the dump files (You need to compile with -DWITH_BINLOG=ON)</dd>
</dl><dl> 
<dt><b>--daemon, -D</b></dt> 
<dd>Enable daemon mode</dd>
</dl><dl> 
<dt><b>--snapshot-interval, -I</b></dt> 
<dd>Interval between each dump snapshot (in minutes), requires <i>--daemon</i>, default 60 (minutes)</dd>
</dl><dl> 
<dt><b>--logfile, -L</b></dt> 
<dd>A file to log mydumper output to instead of console output. Useful for daemon mode.</dd>
</dl><dl> 
<dt><b>--no-locks, -k</b></dt> 
<dd>Do not execute the temporary shared read lock. <p><b>WARNING:</b></p> </dd>
</dl> <p>This will cause inconsistent backups.</p><dl> 
<dt><b>--no-backup-locks</b></dt> 
<dd>Do not use Percona Backup Locks</dd>
</dl><dl> 
<dt><b>--[skip-]tz-utc</b></dt> 
<dd>SET TIME_ZONE=’+00:00’ at top of dump to allow dumping of TIMESTAMP data when a server has data in different time zones or data is being moved between servers with different time zones, defaults to on use –skip-tz-utc to disable.</dd>
</dl><dl> 
<dt><b>--less-locking</b></dt> 
<dd>Minimize locking time on InnoDB tables grabbing a LOCK TABLE … READ on all non-innodb tables.</dd>
</dl><dl> 
<dt><b>--chunk-filesize -F</b></dt> 
<dd>Split tables into chunks of this output file size. This value is in MB</dd>
</dl><dl> 
<dt><b>--success-on-1146</b></dt> 
<dd>Not increment error count and Warning instead of Critical in case of table doesn’t exist</dd>
</dl><dl> 
<dt><b>--use-savepoints</b></dt> 
<dd>Use savepoints to reduce metadata locking issues, needs SUPER privilege</dd>
</dl><dl> 
<dt><b>--complete-insert</b></dt> 
<dd>Use complete INSERT statements that include column names.</dd>
</dl><h2>AUTHOR</h2>
<p>Andrew Hutchings</p> <h2>COPYRIGHT</h2>
<p>2011, Andrew Hutchings</p>
