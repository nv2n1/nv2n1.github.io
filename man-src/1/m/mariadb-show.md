---
title: "mariadb-show(1)"
name: "mariadb-show"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-show/"
description: "mariadb-show – display database, table, and column information (mariadb-show is now a symlink to mariadb-show)"
---

<p>mariadb-show – display database, table, and column information (mariadb-show is now a symlink to mariadb-show)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-show [options]
    [db_name [tbl_name
    [col_name]]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mariadb-show</b> client can be used to quickly see which databases exist, their tables, or a table's columns or indexes.</p>
<p><b>mariadb-show</b> provides a command-line interface to several SQL SHOW statements. The same information can be obtained by using those statements directly. For example, you can issue them from the <b>mariadb</b> client program.</p>
<p>Invoke <b>mariadb-show</b> like this:</p>
 <pre>shell&gt; <b>mariadb-show [</b><b></b><i>options</i><b>] [</b><b></b><i>db_name</i><b> [</b><b></b><i>tbl_name</i><b> [</b><b></b><i>col_name</i><b>]]]</b></pre> 
<p>•If no database is given, a list of database names is shown.</p>

<p>•If no table is given, all matching tables in the database are shown.</p>

<p>•If no column is given, all matching columns and column types in the table are shown.</p>
<p>The output displays only the names of those databases, tables, or columns for which you have some privileges.</p>
<p>If the last argument contains shell or SQL wildcard characters (“*”, “?”, “%”, or “_”), only those names that are matched by the wildcard are shown. If a database name contains any underscores, those should be escaped with a backslash (some Unix shells require two) to get a list of the proper tables or columns. “*” and “?” characters are converted into SQL “%” and “_” wildcard characters. This might cause some confusion when you try to display the columns for a table with a “_” in the name, because in this case, <b>mariadb-show</b> shows you only the table names that match the pattern. This is easily fixed by adding an extra “%” last on the command line as a separate argument.</p>
<p><b>mariadb-show</b> supports the following options, which can be specified on the command line or in the [mariadb-show] and [client] option file groups. <b>mariadb-show</b> also supports the options for processing option files described.</p>

<p>•<b>--help</b>, <b>-?</b></p><p>Display a help message and exit.</p> 
<p>•<b>--character-sets-dir=</b><b></b><i>path</i>, <b>-c</b> <i>path</i></p><p>The directory where character sets are installed.</p> 
<p>•<b>--compress</b>, <b>-C</b></p><p>Compress all information sent between the client and the server if both support compression.</p> 
<p>•<b>--count</b></p><p>Show the number of rows per table. This can be slow for non-MyISAM tables.</p> 
<p>•<b>--debug[=</b><b></b><i>debug_options</i><b>]</b>, <b>-# [</b><b></b><i>debug_options</i><b>]</b></p><p>Write a debugging log. A typical <i>debug_options</i> string is 'd:t:o,<i>file_name</i>'. The default is 'd:t:o'.</p> 
<p>•<b>--debug-check</b></p><p>Print some debugging information when the program exits.</p> 
<p>•<b>--debug-info</b></p><p>Print debugging information and memory and CPU usage statistics when the program exits.</p> 
<p>•<b>--default-auth=</b><b></b><i>name</i></p><p>Default authentication client-side plugin to use.</p> 
<p>•<b>--default-character-set=</b><b></b><i>charset_name</i></p><p>Use <i>charset_name</i> as the default character set.</p> 
<p>•<b>--defaults-extra-file=</b><b></b><i>filename</i></p><p>Set <b></b><i>filename</i> as the file to read default options from after the global defaults files has been read. Must be given as first option.</p> 
<p>•<b>--defaults-file=</b><b></b><i>filename</i></p><p>Set <b></b><i>filename</i> as the file to read default options from, override global defaults files. Must be given as first option.</p> 
<p>•<b>--defaults-group-suffix=</b><b></b><i>suffix</i></p><p>In addition to the groups named on the command line, read groups that have the given suffix.</p> 
<p>•<b>--host=</b><b></b><i>host_name</i>, <b>-h </b><b></b><i>host_name</i></p><p>Connect to the MariaDB server on the given host.</p> 
<p>•<b>--keys</b>, <b>-k</b></p><p>Show table indexes.</p> 
<p>•<b>--no-defaults</b></p><p>Do not read default options from any option file. This must be given as the first argument.</p> 
<p>•<b>--password[=</b><b></b><i>password</i><b>]</b>, <b>-p[</b><b></b><i>password</i><b>]</b></p><p>The password to use when connecting to the server. If you use the short option form (<b>-p</b>), you <i>cannot</i> have a space between the option and the password. If you omit the <i>password</i> value following the <b>--password</b> or <b>-p</b> option on the command line, <b>mariadb-show</b> prompts for one.</p>
<p>Specifying a password on the command line should be considered insecure. You can use an option file to avoid giving the password on the command line.</p> 
<p>•<b>--pipe</b>, <b>-W</b></p><p>On Windows, connect to the server via a named pipe. This option applies only if the server supports named-pipe connections.</p> 
<p>•<b>--plugin-dir=</b><i>dir_name</i></p><p>Directory for client-side plugins.</p> 
<p>•<b>--port=</b><b></b><i>port_num</i>, <b>-P </b><b></b><i>port_num</i></p><p>The TCP/IP port number to use for the connection. Forces --protocol=tcp when specified on the command line without other connection properties.</p> 
<p>•<b>--protocol={TCP|SOCKET|PIPE|MEMORY}</b></p><p>The connection protocol to use for connecting to the server. It is useful when the other connection parameters normally would cause a protocol to be used other than the one you want.</p> 
<p>•<b>--print-defaults</b></p><p>Print the program argument list and exit. This must be given as the first argument.</p> 
<p>•<b>--show-table-type</b>, <b>-t</b></p><p>Show a column indicating the table type, as in SHOW FULL TABLES. The type is BASE TABLE or VIEW.</p> 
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
<p>•<b>--status</b>, <b>-i</b></p><p>Display extra information about each table.</p> 
<p>•<b>--user=</b><b></b><i>user_name</i>, <b>-u </b><b></b><i>user_name</i></p><p>The MariaDB user name to use when connecting to the server.</p> 
<p>•<b>--verbose</b>, <b>-v</b></p><p>Verbose mode. Print more information about what the program does. This option can be used multiple times to increase the amount of information.</p> 
<p>•<b>--version</b>, <b>-V</b></p><p>Display version information and exit.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
