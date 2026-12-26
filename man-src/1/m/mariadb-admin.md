---
title: "mariadb-admin(1)"
name: "mariadb-admin"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-admin/"
description: "mariadb-admin – client for administering a MariaDB server (mariadb-admin is now a symlink to mariadb-admin)"
---

<p>mariadb-admin – client for administering a MariaDB server (mariadb-admin is now a symlink to mariadb-admin)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-admin [options]
    command [command-arg]
    [command [command-arg]]
  ...</code></pre><h2>DESCRIPTION</h2>
<p><b>mariadb-admin</b> is a client for performing administrative operations. You can use it to check the server's configuration and current status, to create and drop databases, and more.</p>
<p>Invoke <b>mariadb-admin</b> like this:</p>
 <pre>shell&gt; <b>mariadb-admin [</b><b></b><i>options</i><b>] </b><b></b><i>command</i><b> [</b><b></b><i>command-arg</i><b>] [</b><b></b><i>command</i><b> [</b><b></b><i>command-arg</i><b>]] ...</b></pre> <p><b>mariadb-admin</b> supports the following commands. Some of the commands take an argument following the command name.</p>

<p>•create <i>db_name</i></p><p>Create a new database named <i>db_name</i>.</p> 
<p>•debug</p><p>Tell the server to write debug information to the error log.</p>
<p>This also includes information about the Event Scheduler.</p> 
<p>•drop <i>db_name</i></p><p>Delete the database named <i>db_name</i> and all its tables.</p> 
<p>•extended-status</p><p>Display the server status variables and their values.</p> 
<p>•flush-all-statistics</p><p>Flush all statistics tables.</p> 
<p>•flush-all-status</p><p>Flush all status and statistics.</p> 
<p>•flush-binary-log</p><p>Flush the binary log.</p> 
<p>•flush-client-statistics</p><p>Flush client statistics.</p> 
<p>•flush-engine-log</p><p>Flush engine log.</p> 
<p>•flush-error-log</p><p>Flush error log.</p> 
<p>•flush-general-log</p><p>Flush general query log.</p> 
<p>•flush-hosts</p><p>Flush all information in the host cache.</p> 
<p>•flush-index-statistics</p><p>Flush index statistics.</p> 
<p>•flush-logs</p><p>Flush all logs.</p> 
<p>•flush-privileges</p><p>Reload the grant tables (same as reload).</p> 
<p>•flush-relay-log</p><p>Flush relay log.</p> 
<p>•flush-slow-log</p><p>Flush slow query log.</p> 
<p>•flush-ssl</p><p>Flush SSL certificates.</p> 
<p>•flush-status</p><p>Clear status variables.</p> 
<p>•flush-table-statistics</p><p>Flush table statistics.</p> 
<p>•flush-tables</p><p>Flush all tables.</p> 
<p>•flush-threads</p><p>Flush the thread cache.</p> 
<p>•flush-user-resources</p><p>Flush user resources.</p> 
<p>•kill <i>id</i>,<i>id</i>,...</p><p>Kill server threads. If multiple thread ID values are given, there must be no spaces in the list.</p> 
<p>•old-password <i>new-password</i></p><p>This is like the password command but stores the password using the old (pre MySQL 4.1) password-hashing format.</p> 
<p>•password <i>new-password</i></p><p>Set a new password. This changes the password to <i>new-password</i> for the account that you use with <b>mariadb-admin</b> for connecting to the server. Thus, the next time you invoke <b>mariadb-admin</b> (or any other client program) using the same account, you will need to specify the new password.</p>
<p>If the <i>new-password</i> value contains spaces or other characters that are special to your command interpreter, you need to enclose it within quotes. On Windows, be sure to use double quotes rather than single quotes; single quotes are not stripped from the password, but rather are interpreted as part of the password. For example:</p>
 <pre>shell&gt; <b>mariadb-admin password &quot;my new password&quot;</b></pre> 
<p><br/>
<b>Caution</b>
<br/>
Do not use this command used if the server was started with the <b>--skip-grant-tables</b> option. No password change will be applied. This is true even if you precede the password command with flush-privileges on the same command line to re-enable the grant tables because the flush operation occurs after you connect. However, you can use <b>mariadb-admin flush-privileges</b> to re-enable the grant table and then use a separate <b>mariadb-admin password</b> command to change the password.</p> 
<p>•ping</p><p>Check whether the server is alive. The return status from <b>mariadb-admin</b> is 0 if the server is running, 1 if it is not. This is 0 even in case of an error such as Access denied, because this means that the server is running but refused the connection, which is different from the server not running.</p> 
<p>•processlist</p><p>Show a list of active server threads. This is like the output of the SHOW PROCESSLIST statement. If the <b>--verbose</b> option is given, the output is like that of SHOW FULL PROCESSLIST.</p> 
<p>•reload</p><p>Reload the grant tables.</p> 
<p>•refresh</p><p>Flush all tables and close and open log files.</p> 
<p>•shutdown</p><p>Stop the server.</p> 
<p>•start-all-slaves</p><p>Start all slaves.</p> 
<p>•start-slave</p><p>Start replication on a slave server.</p> 
<p>•status</p><p>Display a short server status message.</p> 
<p>•stop-all-slaves</p><p>Stop all slaves.</p> 
<p>•stop-slave</p><p>Stop replication on a slave server.</p> 
<p>•variables</p><p>Display the server system variables and their values.</p> 
<p>•version</p><p>Display version information from the server.</p> <p>All commands can be shortened to any unique prefix. For example:</p>
 <pre>shell&gt; <b>mariadb-admin proc stat</b>
+----+-------+-----------+----+---------+------+-------+------------------+
| Id | User  | Host      | db | Command | Time | State | Info             |
+----+-------+-----------+----+---------+------+-------+------------------+
| 51 | monty | localhost |    | Query   | 0    |       | show processlist |
+----+-------+-----------+----+---------+------+-------+------------------+
Uptime: 1473624  Threads: 1  Questions: 39487
Slow queries: 0  Opens: 541  Flush tables: 1
Open tables: 19  Queries per second avg: 0.0268</pre> 
<p>The <b>mariadb-admin status</b> command result displays the following values:</p>

<p>•Uptime</p><p>The number of seconds the MariaDB server has been running.</p> 
<p>•Threads</p><p>The number of active threads (clients).</p> 
<p>•Questions</p><p>The number of questions (queries) from clients since the server was started.</p> 
<p>•Slow queries</p><p>The number of queries that have taken more than log_slow_query_time seconds.</p> 
<p>•Opens</p><p>The number of tables the server has opened.</p> 
<p>•Flush tables</p><p>The number of flush-*, refresh, and reload commands the server has executed.</p> 
<p>•Open tables</p><p>The number of tables that currently are open.</p> 
<p>•Memory in use</p><p>The amount of memory allocated directly by <b>mariadbd</b>. This value is displayed only when MariaDB has been compiled with <b>--with-debug=full</b>.</p> 
<p>•Maximum memory used</p><p>The maximum amount of memory allocated directly by <b>mariadbd</b>. This value is displayed only when MariaDB has been compiled with <b>--with-debug=full</b>.</p> <p>If you execute <b>mariadb-admin shutdown</b> when connecting to a local server using a Unix socket file, <b>mariadb-admin</b> waits until the server's process ID file has been removed, to ensure that the server has stopped properly.</p>
<p><b>mariadb-admin</b> supports the following options, which can be specified on the command line or in the [mariadb-admin] and [client] option file groups.</p>

<p>•<b>--help</b>, <b>-?</b></p><p>Display help and exit.</p> 
<p>•<b>--character-sets-dir=</b><b></b><i>path</i></p><p>The directory where character sets are installed.</p> 
<p>•<b>--compress</b>, <b>-C</b></p><p>Compress all information sent between the client and the server if both support compression.</p> 
<p>•<b>--connect-timeout=</b><b></b><i>timeout</i></p><p>Equivalent to <b>--connect_timeout</b>, see the end of this section.</p> 
<p>•<b>--count=</b><b></b><i>N</i>, <b>-c </b><b></b><i>N</i></p><p>The number of iterations to make for repeated command execution if the <b>--sleep</b> option is given.</p> 
<p>•<b>--debug[=</b><b></b><i>debug_options</i><b>]</b>, <b>-# [</b><b></b><i>debug_options</i><b>]</b></p><p>Write a debugging log. A typical <i>debug_options</i> string is 'd:t:o,<i>file_name</i>'. The default is 'd:t:o,/tmp/mariadb-admin.trace'.</p> 
<p>•<b>--debug-check</b></p><p>Check memory and open file usage at exit..</p> 
<p>•<b>--debug-info</b></p><p>Print debugging information and memory and CPU usage statistics when the program exits.</p> 
<p>•<b>--default-auth</b></p><p>Default authentication client-side plugin to use.</p> 
<p>•<b>--default-character-set=</b><b></b><i>charset_name</i></p><p>Use <i>charset_name</i> as the default character set.</p> 
<p>•<b>--defaults-extra-file=</b><b></b><i>filename</i></p><p>Set <b></b><i>filename</i> as the file to read default options from after the global defaults files has been read. Must be given as first option.</p> 
<p>•<b>--defaults-file=</b><b></b><i>filename</i></p><p>Set <b></b><i>filename</i> as the file to read default options from, override global defaults files. Must be given as first option.</p> 
<p>•<b>--force</b>, <b>-f</b></p><p>Do not ask for confirmation for the drop <i>db_name</i> command. With multiple commands, continue even if an error occurs.</p> 
<p>•<b>--host=</b><b></b><i>host_name</i>, <b>-h </b><b></b><i>host_name</i></p><p>Connect to the MariaDB server on the given host.</p> 
<p>•<b>--local</b>, <b>-l</b></p><p>Suppress the SQL command(s) from being written to the binary log by using FLUSH LOCAL or enabling sql_log_bin=0 for the session.</p> 
<p>•<b>--no-beep</b>, <b>-b</b></p><p>Suppress the warning beep that is emitted by default for errors such as a failure to connect to the server.</p> 
<p>•<b>--no-defaults</b></p><p>Do not read default options from any option file. This must be given as the first argument.</p> 
<p>•<b>--password[=</b><b></b><i>password</i><b>]</b>, <b>-p[</b><b></b><i>password</i><b>]</b></p><p>The password to use when connecting to the server. If you use the short option form (<b>-p</b>), you <i>cannot</i> have a space between the option and the password. If you omit the <i>password</i> value following the <b>--password</b> or <b>-p</b> option on the command line, <b>mariadb-admin</b> prompts for one.</p>
<p>Specifying a password on the command line should be considered insecure.</p> 
<p>•<b>--pipe</b>, <b>-W</b></p><p>On Windows, connect to the server via a named pipe. This option applies only if the server supports named-pipe connections.</p> 
<p>•<b>--port=</b><b></b><i>port_num</i>, <b>-P </b><b></b><i>port_num</i></p><p>The TCP/IP port number to use for the connection or 0 for default to, in order of preference, my.cnf, $MYSQL_TCP_PORT, /etc/services, built-in default (3306). Forces --protocol=tcp when specified on the command line without other connection properties.</p> 
<p>•<b>--print-defaults</b></p><p>Print the program argument list and exit. This must be given as the first argument.</p> 
<p>•<b>--protocol={TCP|SOCKET|PIPE|MEMORY}</b></p><p>The connection protocol to use for connecting to the server. It is useful when the other connection parameters normally would cause a protocol to be used other than the one you want.</p> 
<p>•<b>--relative</b>, <b>-r</b></p><p>Show the difference between the current and previous values when used with the <b>--sleep</b> option. Currently, this option works only with the extended-status command.</p> 
<p>•<b>--shutdown-timeout</b><b></b><i>timeout</i></p><p>Equivalent of <b>--shutdown_timeout</b>, see the end of this section.</p> 
<p>•<b>--silent</b>, <b>-s</b></p><p>Exit silently if a connection to the server cannot be established.</p> 
<p>•<b>--sleep=</b><b></b><i>delay</i>, <b>-i </b><b></b><i>delay</i></p><p>Execute commands repeatedly, sleeping for <i>delay</i> seconds in between. The <b>--count</b> option determines the number of iterations. If <b>--count</b> is not given, <b>mariadb-admin</b> executes commands indefinitely until interrupted.</p> 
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
<p>•<b>--tls-version=</b><b></b><i>name</i>,</p><p>Accepts a comma-separated list of TLS protocol versions. A TLS protocol version will only be enabled if it is present in this list. All other TLS protocol versions will not be permitted.</p> 
<p>•<b>--user=</b><b></b><i>user_name</i>, <b>-u </b><b></b><i>user_name</i></p><p>The MariaDB user name to use when connecting to the server.</p> 
<p>•<b>--verbose</b>, <b>-v</b></p><p>Verbose mode. Print more information about what the program does.</p> 
<p>•<b>--version</b>, <b>-V</b></p><p>Display version information and exit.</p> 
<p>•<b>--vertical</b>, <b>-E</b></p><p>Print output vertically. This is similar to <b>--relative</b>, but prints output vertically.</p> 
<p>•<b>--wait[=</b><b></b><i>count</i><b>]</b>, <b>-w[</b><b></b><i>count</i><b>]</b></p><p>If the connection cannot be established, wait and retry instead of aborting. If a <i>count</i> value is given, it indicates the number of times to retry. The default is one time.</p> 
<p>•<b>--wait-for-all-slaves</b></p><p>Wait for the last binlog event to be sent to all connected slaves before shutting down. This option is off by default.</p> <p>You can also set the following variables by using <b>--</b><b></b><i>var_name</i><b>=</b><b></b><i>value</i></p>

<p>•connect_timeout</p><p>The maximum number of seconds before connection timeout. The default value is 43200 (12 hours).</p> 
<p>•shutdown_timeout</p><p>The maximum number of seconds to wait for server shutdown. The default value is 3600 (1 hour).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
