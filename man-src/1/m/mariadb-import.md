---
title: "mariadb-import(1)"
name: "mariadb-import"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-import/"
description: "mariadb-import – a data import program (mariadb-import is now a symlink to mariadb-import)"
---

<p>mariadb-import – a data import program (mariadb-import is now a symlink to mariadb-import)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-import [options]
    db_name textfile1 ...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mariadb-import</b> client provides a command-line interface to the LOAD DATA INFILE SQL statement. Most options to <b>mariadb-import</b> correspond directly to clauses of LOAD DATA INFILE syntax.</p>
<p>Invoke <b>mariadb-import</b> like this:</p>
 <pre>shell&gt; <b>mariadb-import [</b><b></b><i>options</i><b>] </b><b></b><i>db_name</i><b> </b><b></b><i>textfile1</i><b> [</b><b></b><i>textfile2</i><b> ...]</b></pre> <p>For each text file named on the command line, <b>mariadb-import</b> strips any extension from the file name and uses the result to determine the name of the table into which to import the file's contents. For example, files named patient.txt, patient.text, and patient all would be imported into a table named patient.</p>
<p><b>mariadb-import</b> supports the following options, which can be specified on the command line or in the [mariadb-import] and [client] option file groups. <b>mariadb-import</b> also supports the options for processing option files.</p>

<p>•<b>--help</b>, <b>-?</b></p><p>Display a help message and exit.</p> 
<p>•<b>--character-sets-dir=</b><b></b><i>path</i></p><p>The directory where character sets are installed.</p> 
<p>•<b>--columns=</b><b></b><i>column_list</i>, <b>-c </b><b></b><i>column_list</i></p><p>This option takes a comma-separated list of column names as its value. The order of the column names indicates how to match data file columns with table columns.</p> 
<p>•<b>--compress</b>, <b>-C</b></p><p>Compress all information sent between the client and the server if both support compression.</p> 
<p>•<b>--debug[=</b><b></b><i>debug_options</i><b>]</b>, <b>-# [</b><b></b><i>debug_options</i><b>]</b></p><p>Write a debugging log. A typical <i>debug_options</i> string is 'd:t:o,<i>file_name</i>'. The default is 'd:t:o'.</p> 
<p>•<b>--debug-check</b></p><p>Print some debugging information when the program exits.</p> 
<p>•<b>--debug-info</b></p><p>Print debugging information and memory and CPU usage statistics when the program exits.</p> 
<p>•<b>--default-auth=</b><i>plugin_name</i></p><p>Default authentication client-side plugin to use.</p> 
<p>•<b>--default-character-set=</b><b></b><i>charset_name</i></p><p>Use <i>charset_name</i> as the default character set.</p> 
<p>•<b>--defaults-extra-file=</b><b></b><i>filename</i></p><p>Set <b></b><i>filename</i> as the file to read default options from after the global defaults files has been read. Must be given as first option.</p> 
<p>•<b>--defaults-file=</b><b></b><i>filename</i></p><p>Set <b></b><i>filename</i> as the file to read default options from, override global defaults files. Must be given as first option.</p> 
<p>•<b>--delete</b>, <b>-d</b></p><p>Empty the table before importing the text file.</p> 
<p>•<b>--fields-terminated-by=...</b>, <b>--fields-enclosed-by=...</b>, <b>--fields-optionally-enclosed-by=...</b>, <b>--fields-escaped-by=...</b></p><p>These options have the same meaning as the corresponding clauses for LOAD DATA INFILE.</p> 
<p>•<b>--force</b>, <b>-f</b></p><p>Ignore errors. For example, if a table for a text file does not exist, continue processing any remaining files. Without <b>--force</b>, <b>mariadb-import</b> exits if a table does not exist.</p> 
<p>•<b>--host=</b><b></b><i>host_name</i>, <b>-h </b><b></b><i>host_name</i></p><p>Import data to the MariaDB server on the given host. The default host is localhost.</p> 
<p>•<b>--ignore</b>, <b>-i</b></p><p>See the description for the <b>--replace</b> option.</p> 
<p>•<b>--ignore-foreign-keys</b>, <b>-k</b></p><p>Disable foreign key checks while importing the data.</p> 
<p>•<b>--ignore-lines=</b><b></b><i>N</i></p><p>Ignore the first <i>N</i> lines of the data file.</p> 
<p>•<b>--innodb-optimize-keys</b></p><p>Create secondary indexes after data load, which speeds up loading (InnoDB only). Defaults to on; use --skip-innodb-optimize-keys to disable.</p> 
<p>•<b>--lines-terminated-by=...</b></p><p>This option has the same meaning as the corresponding clause for LOAD DATA INFILE. For example, to import Windows files that have lines terminated with carriage return/linefeed pairs, use <b>--lines-terminated-by=&quot;\r\n&quot;</b>. (You might have to double the backslashes, depending on the escaping conventions of your command interpreter.).</p> 
<p>•<b>--local</b>, <b>-L</b></p><p>Read input files locally from the client host.</p> 
<p>•<b>--lock-tables</b>, <b>-l</b></p><p>Lock <i>all</i> tables for writing before processing any text files. This ensures that all tables are synchronized on the server.</p> 
<p>•<b>--low-priority</b></p><p>Use LOW_PRIORITY when loading the table. This affects only storage engines that use only table-level locking (such as MyISAM, MEMORY, and MERGE).</p> 
<p>•<b>--no-defaults</b></p><p>Do not read default options from any option file. This must be given as the first argument.</p> 
<p>•<b>--parallel=</b><b></b><i>N</i>, <b>-j </b><b></b><i>N</i></p><p>Number of LOAD DATA jobs executed in parallel. --use-threads is a synonym.</p> 
<p>•<b>--password[=</b><b></b><i>password</i><b>]</b>, <b>-p[</b><b></b><i>password</i><b>]</b></p><p>The password to use when connecting to the server. If you use the short option form (<b>-p</b>), you <i>cannot</i> have a space between the option and the password. If you omit the <i>password</i> value following the <b>--password</b> or <b>-p</b> option on the command line, <b>mariadb-import</b> prompts for one.</p>
<p>Specifying a password on the command line should be considered insecure. You can use an option file to avoid giving the password on the command line.</p> 
<p>•<b>--pipe</b>, <b>-W</b></p><p>On Windows, connect to the server via a named pipe. This option applies only if the server supports named-pipe connections.</p> 
<p>•<b>--plugin-dir=</b><b></b><i>name</i></p><p> <br/> Directory for client-side plugins.</p> 
<p>•<b>--port=</b><b></b><i>port_num</i>, <b>-P </b><b></b><i>port_num</i></p><p>The TCP/IP port number to use for the connection. Forces --protocol=tcp when specified on the command line without other connection properties.</p> 
<p>•<b>--protocol={TCP|SOCKET|PIPE|MEMORY}</b></p><p>The connection protocol to use for connecting to the server. It is useful when the other connection parameters normally would cause a protocol to be used other than the one you want.</p> 
<p>•<b>--print-defaults</b></p><p>Print the program argument list and exit. This must be given as the first argument.</p> 
<p>•<b>--replace</b>, <b>-r</b></p><p>The <b>--replace</b> and <b>--ignore</b> options control handling of input rows that duplicate existing rows on unique key values. If you specify <b>--replace</b>, new rows replace existing rows that have the same unique key value. If you specify <b>--ignore</b>, input rows that duplicate an existing row on a unique key value are skipped. If you do not specify either option, an error occurs when a duplicate key value is found, and the rest of the text file is ignored.</p> 
<p>•<b>--silent</b>, <b>-s</b></p><p>Silent mode. Produce output only when errors occur.</p> 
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
<p>•<b>--user=</b><b></b><i>user_name</i>, <b>-u </b><b></b><i>user_name</i></p><p>The MariaDB user name to use when connecting to the server.</p> 
<p>•<b>--use-threads=</b><b></b><i>N</i></p><p>Load files in parallel using <i>N</i> threads. Synonym for -j, --parallel=num</p> 
<p>•<b>--verbose</b>, <b>-v</b></p><p>Verbose mode. Print more information about what the program does.</p> 
<p>•<b>--version</b>, <b>-V</b></p><p>Display version information and exit.</p> <p>Here is a sample session that demonstrates use of <b>mariadb-import</b>:</p>
 <pre>shell&gt; <b>mariadb -e 'CREATE TABLE imptest(id INT, n VARCHAR(30))' test</b>
shell&gt; <b>ed</b>
a
100     Max Sydow
101     Count Dracula
.
w imptest.txt
32
q
shell&gt; <b>od -c imptest.txt</b>
0000000   1   0   0  \t   M   a   x       S   y   d   o   w  \n   1   0
0000020   1  \t   C   o   u   n   t       D   r   a   c   u   l   a  \n
0000040
shell&gt; <b>mariadb-import --local test imptest.txt</b>
test.imptest: Records: 2  Deleted: 0  Skipped: 0  Warnings: 0
shell&gt; <b>mariadb -e 'SELECT * FROM imptest' test</b>
+------+---------------+
| id   | n             |
+------+---------------+
|  100 | Max Sydow     |
|  101 | Count Dracula |
+------+---------------+</pre> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
