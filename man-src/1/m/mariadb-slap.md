---
title: "mariadb-slap(1)"
name: "mariadb-slap"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-slap/"
description: "mariadb-slap – load emulation client (mariadb-slap is now a symlink to mariadb-slap)"
---

<p>mariadb-slap – load emulation client (mariadb-slap is now a symlink to mariadb-slap)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-slap [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mariadb-slap</b> is a diagnostic program designed to emulate client load for a MariaDB server and to report the timing of each stage. It works as if multiple clients are accessing the server.</p>
<p>Invoke <b>mariadb-slap</b> like this:</p>
 <pre>shell&gt; <b>mariadb-slap [</b><b></b><i>options</i><b>]</b></pre> <p>Some options such as <b>--create</b> or <b>--query</b> enable you to specify a string containing an SQL statement or a file containing statements. If you specify a file, by default it must contain one statement per line. (That is, the implicit statement delimiter is the newline character.) Use the <b>--delimiter</b> option to specify a different delimiter, which enables you to specify statements that span multiple lines or place multiple statements on a single line. You cannot include comments in a file; <b>mariadb-slap</b> does not understand them.</p>
<p><b>mariadb-slap</b> runs in three stages:</p>

<p>1.Create schema, table, and optionally any stored programs or data you want to using for the test. This stage uses a single client connection.</p>

<p>2.Run the load test. This stage can use many client connections.</p>

<p>3.Clean up (disconnect, drop table if specified). This stage uses a single client connection.</p>
<p>Examples:</p>
<p>Supply your own create and query SQL statements, with 50 clients querying and 200 selects for each:</p>
 <pre>mariadb-slap --delimiter=&quot;;&quot; \
  --create=&quot;CREATE TABLE a (b int);INSERT INTO a VALUES (23)&quot; \
  --query=&quot;SELECT * FROM a&quot; --concurrency=50 --iterations=200</pre> <p>Let <b>mariadb-slap</b> build the query SQL statement with a table of two INT columns and three VARCHAR columns. Use five clients querying 20 times each. Do not create the table or insert the data (that is, use the previous test's schema and data):</p>
 <pre>mariadb-slap --concurrency=5 --iterations=20 \
  --number-int-cols=2 --number-char-cols=3 \
  --auto-generate-sql</pre> <p>Tell the program to load the create, insert, and query SQL statements from the specified files, where the create.sql file has multiple table creation statements delimited by ';' and multiple insert statements delimited by ';'. The <b>--query</b> file will have multiple queries delimited by ';'. Run all the load statements, then run all the queries in the query file with five clients (five times each):</p>
 <pre>mariadb-slap --concurrency=5 \
  --iterations=5 --query=query.sql --create=create.sql \
  --delimiter=&quot;;&quot;</pre> <p><b>mariadb-slap</b> supports the following options, which can be specified on the command line or in the [mariadb-slap] and [client] option file groups. <b>mariadb-slap</b> also supports the options for processing option files.</p>

<p>•<b>--help</b>, <b>-?</b></p><p>Display a help message and exit.</p> 
<p>•<b>--auto-generate-sql</b>, <b>-a</b></p><p>Generate SQL statements automatically when they are not supplied in files or via command options.</p> 
<p>•<b>--auto-generate-sql-add-autoincrement</b></p><p>Add an AUTO_INCREMENT column to automatically generated tables.</p> 
<p>•<b>--auto-generate-sql-execute-number=</b><b></b><i>N</i></p><p>Specify how many queries to generate automatically.</p> 
<p>•<b>--auto-generate-sql-guid-primary</b></p><p>Add a GUID-based primary key to automatically generated tables.</p> 
<p>•<b>--auto-generate-sql-load-type=</b><b></b><i>type</i></p><p>Specify the test load type. The allowable values are read (scan tables), write (insert into tables), key (read primary keys), update (update primary keys), or mixed (half inserts, half scanning selects). The default is mixed.</p> 
<p>•<b>--auto-generate-sql-secondary-indexes=</b><b></b><i>N</i></p><p>Specify how many secondary indexes to add to automatically generated tables. By default, none are added.</p> 
<p>•<b>--auto-generate-sql-unique-query-number=</b><b></b><i>N</i></p><p>How many different queries to generate for automatic tests. For example, if you run a key test that performs 1000 selects, you can use this option with a value of 1000 to run 1000 unique queries, or with a value of 50 to perform 50 different selects. The default is 10.</p> 
<p>•<b>--auto-generate-sql-unique-write-number=</b><b></b><i>N</i></p><p>How many different queries to generate for <b>--auto-generate-sql-write-number</b>. The default is 10.</p> 
<p>•<b>--auto-generate-sql-write-number=</b><b></b><i>N</i></p><p>How many row inserts to perform on each thread. The default is 100.</p> 
<p>•<b>--commit=</b><b></b><i>N</i></p><p>How many statements to execute before committing. The default is 0 (no commits are done).</p> 
<p>•<b>--compress</b>, <b>-C</b></p><p>Compress all information sent between the client and the server if both support compression.</p> 
<p>•<b>--concurrency=</b><b></b><i>N</i>, <b>-c </b><b></b><i>N</i></p><p>The number of clients to simulate when issuing the SELECT statement.</p> 
<p>•<b>--create=</b><b></b><i>value</i></p><p>The file or string containing the statement to use for creating the table.</p> 
<p>•<b>--create-schema=</b><b></b><i>value</i></p><p>The schema in which to run the tests.</p> 
<p>•<b>--csv[=</b><b></b><i>file_name</i><b>]</b></p><p>Generate output in comma-separated values format. The output goes to the named file, or to the standard output if no file is given.</p> 
<p>•<b>--debug[=</b><b></b><i>debug_options</i><b>]</b>, <b>-# [</b><b></b><i>debug_options</i><b>]</b></p><p>Write a debugging log. A typical <i>debug_options</i> string is 'd:t:o,<i>file_name</i>'. The default is 'd:t:o,/tmp/mariadb-slap.trace'.</p> 
<p>•<b>--debug-check</b></p><p>Print some debugging information when the program exits.</p> 
<p>•<b>--debug-info</b>, <b>-T</b></p><p>Print debugging information and memory and CPU usage statistics when the program exits.</p> 
<p>•<b>--default-auth=</b><b></b><i>name</i></p><p>Default authentication client-side plugin to use.</p> 
<p>•<b>--defaults-extra-file=</b><b></b><i>filename</i></p><p>Set <b></b><i>filename</i> as the file to read default options from after the global defaults files has been read. Must be given as first option.</p> 
<p>•<b>--defaults-file=</b><b></b><i>filename</i></p><p>Set <b></b><i>filename</i> as the file to read default options from, override global defaults files. Must be given as first option.</p> 
<p>•<b>--delimiter=</b><b></b><i>str</i>, <b>-F </b><b></b><i>str</i></p><p>The delimiter to use in SQL statements supplied in files or via command options.</p> 
<p>•<b>--detach=</b><b></b><i>N</i></p><p>Detach (close and reopen) each connection after each <i>N</i> statements. The default is 0 (connections are not detached).</p> 
<p>•<b>--engine=</b><b></b><i>engine_name</i>, <b>-e </b><b></b><i>engine_name</i></p><p>Comma separated list of storage engines to use for creating the table. The test is run for each engine. You can also specify an option for an engine after a colon, for example <b>memory:max_row=2300</b>.</p> 
<p>•<b>--host=</b><b></b><i>host_name</i>, <b>-h </b><b></b><i>host_name</i></p><p>Connect to the MariaDB server on the given host.</p> 
<p>•<b>--init-command=str</b></p><p>SQL Command to execute when connecting to MariaDB server. Will automatically be re-executed when reconnecting.</p> 
<p>•<b>--iterations=</b><b></b><i>N</i>, <b>-i </b><b></b><i>N</i></p><p>The number of times to run the tests.</p> 
<p>•<b>--no-defaults</b></p><p>Do not read default options from any option file. This must be given as the first argument.</p> 
<p>•<b>--no-drop</b></p><p>Do not drop any schema created during the test after the test is complete.</p> 
<p>•<b>--number-char-cols=</b><b></b><i>N</i>, <b>-x </b><b></b><i>N</i></p><p>The number of VARCHAR columns to use if <b>--auto-generate-sql</b> is specified.</p> 
<p>•<b>--number-int-cols=</b><b></b><i>N</i>, <b>-y </b><b></b><i>N</i></p><p>The number of INT columns to use if <b>--auto-generate-sql</b> is specified.</p> 
<p>•<b>--number-of-queries=</b><b></b><i>N</i></p><p>Limit each client to approximately this many queries. Query counting takes into account the statement delimiter. For example, if you invoke <b>mariadb-slap</b> as follows, the ; delimiter is recognized so that each instance of the query string counts as two queries. As a result, 5 rows (not 10) are inserted.</p>
 <pre>shell&gt; <b>mariadb-slap --delimiter=&quot;;&quot; --number-of-queries=10</b>
         <b>--query=&quot;use test;insert into t values(null)&quot;</b></pre> 
<p>•<b>--only-print</b></p><p>Do not connect to databases. <b>mariadb-slap</b> only prints what it would have done.</p> 
<p>•<b>--password[=</b><b></b><i>password</i><b>]</b>, <b>-p[</b><b></b><i>password</i><b>]</b></p><p>The password to use when connecting to the server. If you use the short option form (<b>-p</b>), you <i>cannot</i> have a space between the option and the password. If you omit the <i>password</i> value following the <b>--password</b> or <b>-p</b> option on the command line, <b>mariadb-slap</b> prompts for one.</p>
<p>Specifying a password on the command line should be considered insecure. You can use an option file to avoid giving the password on the command line.</p> 
<p>•<b>--pipe</b>, <b>-W</b></p><p>On Windows, connect to the server via a named pipe. This option applies only if the server supports named-pipe connections.</p> 
<p>•<b>--plugin-dir=</b><i>dir_name</i></p><p>Directory for client-side plugins.</p> 
<p>•<b>--port=</b><b></b><i>port_num</i>, <b>-P </b><b></b><i>port_num</i></p><p>The TCP/IP port number to use for the connection. Forces --protocol=tcp when specified on the command line without other connection properties.</p> 
<p>•<b>--post-query=</b><b></b><i>value</i></p><p>The file or string containing the statement to execute after the tests have completed. This execution is not counted for timing purposes.</p> 
<p>•<b>--post-system=</b><b></b><i>str</i></p><p>The string to execute via system() after the tests have completed. This execution is not counted for timing purposes.</p> 
<p>•<b>--pre-query=</b><b></b><i>value</i></p><p>The file or string containing the statement to execute before running the tests. This execution is not counted for timing purposes.</p> 
<p>•<b>--pre-system=</b><b></b><i>str</i></p><p>The string to execute via system() before running the tests. This execution is not counted for timing purposes.</p> 
<p>•<b>--print-defaults</b></p><p>Print the program argument list and exit. This must be given as the first argument.</p> 
<p>•<b>--protocol={TCP|SOCKET|PIPE|MEMORY}</b></p><p>The connection protocol to use for connecting to the server. It is useful when the other connection parameters normally would cause a protocol to be used other than the one you want.</p> 
<p>•<b>--query=</b><b></b><i>value</i>, <b>-q </b><b></b><i>value</i></p><p>The file or string containing the SELECT statement to use for retrieving data.</p> 
<p>•<b>--shared-memory-base-name=</b><b></b><i>name</i></p><p>On Windows, the shared-memory name to use, for connections made via shared memory to a local server. This option applies only if the server supports shared-memory connections.</p> 
<p>•<b>--silent</b>, <b>-s</b></p><p>Silent mode. No output.</p> 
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
<p>•<b>--verbose</b>, <b>-v</b></p><p>Verbose mode. Print more information about what the program does. This option can be used multiple times to increase the amount of information.</p> 
<p>•<b>--version</b>, <b>-V</b></p><p>Display version information and exit.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
