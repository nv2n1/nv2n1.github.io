---
title: "mariadb-optimize(1)"
name: "mariadb-optimize"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-optimize/"
description: "mariadb-check – a table maintenance program (mariadb-check is now a symlink to mariadb-check)"
---

<p>mariadb-check – a table maintenance program (mariadb-check is now a symlink to mariadb-check)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-check [options]
    [db_name [tbl_name ...]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mariadb-check</b> client performs table maintenance: It checks, repairs, optimizes, or analyzes tables.</p>
<p>Each table is locked and therefore unavailable to other sessions while it is being processed, although for check operations, the table is locked with a READ lock only. Table maintenance operations can be time-consuming, particularly for large tables. If you use the <b>--databases</b> or <b>--all-databases</b> option to process all tables in one or more databases, an invocation of <b>mariadb-check</b> might take a long time. (This is also true for <b>mariadb-upgrade</b> because that program invokes <b>mariadb-check</b> to check all tables and repair them if necessary.)</p>
<p><b>mariadb-check</b> is similar in function to <b>myisamchk</b>, but works differently. The main operational difference is that <b>mariadb-check</b> must be used when the <b>mariadbd</b> server is running, whereas <b>myisamchk</b> should be used when it is not. The benefit of using <b>mariadb-check</b> is that you do not have to stop the server to perform table maintenance.</p>
<p><b>mariadb-check</b> uses the SQL statements CHECK TABLE, REPAIR TABLE, ANALYZE TABLE, and OPTIMIZE TABLE in a convenient way for the user. It determines which statements to use for the operation you want to perform, and then sends the statements to the server to be executed.</p>
<p>The MyISAM storage engine supports all four maintenance operations, so <b>mariadb-check</b> can be used to perform any of them on MyISAM tables. Other storage engines do not necessarily support all operations. In such cases, an error message is displayed. For example, if test.t is a MEMORY table, an attempt to check it produces this result:</p>
 <pre>shell&gt; <b>mariadb-check test t</b>
test.t
note     : The storage engine for the table doesn't support check</pre> <p>If <b>mariadb-check</b> is unable to repair a table, see the MariaDB Documentation for manual table repair strategies. This will be the case, for example, for InnoDB tables, which can be checked with CHECK TABLE, but not repaired with REPAIR TABLE.</p>
<p>The use of <b>mariadb-check</b> with partitioned tables is not supported.</p>

<p><br/>
<b>Caution</b>
</p><p>It is best to make a backup of a table before performing a table repair operation; under some circumstances the operation might cause data loss. Possible causes include but are not limited to file system errors.</p>
 <p>There are three general ways to invoke <b>mariadb-check</b>:</p>
 <pre>shell&gt; <b>mariadb-check [</b><b></b><i>options</i><b>] </b><b></b><i>db_name</i><b> [</b><b></b><i>tbl_name</i><b> ...]</b>
shell&gt; <b>mariadb-check [</b><b></b><i>options</i><b>] --databases </b><b></b><i>db_name</i><b> ...</b>
shell&gt; <b>mariadb-check [</b><b></b><i>options</i><b>] --all-databases</b></pre> <p>If you do not name any tables following <i>db_name</i> or if you use the <b>--databases</b> or <b>--all-databases</b> option, entire databases are checked.</p>
<p><b>mariadb-check</b> has a special feature compared to other client programs. The default behavior of checking tables (<b>--check</b>) can be changed by renaming the binary. If you want to have a tool that repairs tables by default, you should just make a copy of <b>mariadb-check</b> named <b>mariadb-repair</b>, or make a symbolic link to <b>mariadb-check</b> named <b>mariadb-repair</b>. If you invoke <b>mariadb-repair</b>, it repairs tables.</p>
<p>The following names can be used to change <b>mariadb-check</b> default behavior.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>mariadb-repair</b></td> <td>The default option is <b>--repair</b></td> </tr> <tr> <td><b>mysqlanalyze</b></td> <td>The default option is <b>--analyze</b></td> </tr> <tr> <td><b>mysqloptimize</b></td> <td>The default option is <b>--optimize</b></td> </tr>
</table>

<p><b>mariadb-check</b> supports the following options, which can be specified on the command line or in the [mariadb-check] and [client] option file groups. The <b>-c</b>, <b>-r</b>, <b>-a</b> and <b>-o</b> options are exclusive to each other.</p>

<p>•<b>--help</b>, <b>-?</b></p><p>Display a help message and exit.</p> 
<p>•<b>--all-databases</b>, <b>-A</b></p><p>Check all tables in all databases. This is the same as using the <b>--databases</b> option and naming all the databases on the command line.</p> 
<p>•<b>--all-in-1</b>, <b>-1</b></p><p>Instead of issuing a statement for each table, execute a single statement for each database that names all the tables from that database to be processed.</p> 
<p>•<b>--analyze</b>, <b>-a</b></p><p>Analyze the tables.</p> 
<p>•<b>--auto-repair</b></p><p>If a checked table is corrupted, automatically fix it. Any necessary repairs are done after all tables have been checked.</p> 
<p>•<b>--character-sets-dir=</b><b></b><i>path</i></p><p>The directory where character sets are installed.</p> 
<p>•<b>--check</b>, <b>-c</b></p><p>Check the tables for errors. This is the default operation.</p> 
<p>•<b>--check-only-changed</b>, <b>-C</b></p><p>Check only tables that have changed since the last check or that have not been closed properly.</p> 
<p>•<b>--check-upgrade</b>, <b>-g</b></p><p>Invoke CHECK TABLE with the FOR UPGRADE option to check tables for incompatibilities with the current version of the server. This option automatically enables the <b>--fix-db-names</b> and <b>--fix-table-names</b> options.</p> 
<p>•<b>--compress</b></p><p>Compress all information sent between the client and the server if both support compression.</p> 
<p>•<b>--databases</b>, <b>-B</b></p><p>Process all tables in the named databases. Normally, <b>mariadb-check</b> treats the first name argument on the command line as a database name and following names as table names. With this option, it treats all name arguments as database names.</p> 
<p>•<b>--debug[=</b><b></b><i>debug_options</i><b>]</b>, <b>-# [</b><b></b><i>debug_options</i><b>]</b></p><p>Write a debugging log. A typical <i>debug_options</i> string is 'd:t:o,<i>file_name</i>'. The default is 'd:t:o'.</p> 
<p>•<b>--debug-check</b></p><p>Print some debugging information when the program exits.</p> 
<p>•<b>--debug-info</b></p><p>Print debugging information and memory and CPU usage statistics when the program exits.</p> 
<p>•<b>--default-auth=</b><b></b><i>name</i></p><p>Default authentication client-side plugin to use.</p> 
<p>•<b>--default-character-set=</b><b></b><i>charset_name</i></p><p>Use <i>charset_name</i> as the default character set.</p> 
<p>•<b>--defaults-extra-file=</b><b></b><i>filename</i></p><p>Set <b></b><i>filename</i> as the file to read default options from after the global defaults files has been read. Must be given as first option.</p> 
<p>•<b>--defaults-file=</b><b></b><i>filename</i></p><p>Set <b></b><i>filename</i> as the file to read default options from, override global defaults files. Must be given as first option.</p> 
<p>•<b>--extended</b>, <b>-e</b></p><p>If you are using this option to check tables, it ensures that they are 100% consistent but takes a long time.</p>
<p>If you are using this option to repair tables, it will force using the old, slow, repair with keycache method, instead of the much faster repair by sorting.</p> 
<p>•<b>--fast</b>, <b>-F</b></p><p>Check only tables that have not been closed properly.</p> 
<p>•<b>--fix-db-names</b></p><p>Convert database names to the format used since MySQL 5.1. Only database names that contain special characters are affected.</p> 
<p>•<b>--fix-table-names</b></p><p>Convert table names (including views) to the format used since MySQL 5.1. Only table names that contain special characters are affected.</p> 
<p>•<b>--flush</b>,</p><p>Flush each table after check. This is useful if you don't want to have the checked tables take up space in the caches after the check.</p> 
<p>•<b>--force</b>, <b>-f</b></p><p>Continue even if an SQL error occurs.</p> 
<p>•<b>--host=</b><b></b><i>host_name</i>, <b>-h </b><b></b><i>host_name</i></p><p>Connect to the MariaDB server on the given host.</p> 
<p>•<b>--medium-check</b>, <b>-m</b></p><p>Do a check that is faster than an <b>--extended</b> operation. This finds only 99.99% of all errors, which should be good enough in most cases.</p> 
<p>•<b>--no-defaults</b></p><p>Do not read default options from any option file. This must be given as the first argument.</p> 
<p>•<b>--optimize</b>, <b>-o</b></p><p>Optimize the tables.</p> 
<p>•<b>--password[=</b><b></b><i>password</i><b>]</b>, <b>-p[</b><b></b><i>password</i><b>]</b></p><p>The password to use when connecting to the server. If you use the short option form (<b>-p</b>), you <i>cannot</i> have a space between the option and the password. If you omit the <i>password</i> value following the <b>--password</b> or <b>-p</b> option on the command line, <b>mariadb-check</b> prompts for one.</p>
<p>Specifying a password on the command line should be considered insecure. You can use an option file to avoid giving the password on the command line.</p> 
<p>•<b>--persistent</b>, <b>-Z</b></p><p>Used with ANALYZE TABLE to append the option PERSISENT FOR ALL.</p> 
<p>•<b>--pipe</b>, <b>-W</b></p><p>On Windows, connect to the server via a named pipe. This option applies only if the server supports named-pipe connections.</p> 
<p>•<b>--plugin-dir=</b><b></b><i>name</i></p><p> <br/> Directory for client-side plugins.</p> 
<p>•<b>--port=</b><b></b><i>port_num</i>, <b>-P </b><b></b><i>port_num</i></p><p>The TCP/IP port number to use for the connection. Forces --protocol=tcp when specified on the command line without other connection properties.</p> 
<p>•<b>--print-defaults</b></p><p>Print the program argument list and exit. This must be given as the first argument.</p> 
<p>•<b>--process-tables</b></p><p>Perform the requested operation on tables. Defaults to on; use <b>--skip-process-tables</b> to disable.</p> 
<p>•<b>--process-views=</b><b></b><i>val</i></p><p>Perform the requested operation (only CHECK VIEW or REPAIR VIEW). Possible values are NO, YES (correct the checksum, if necessary, add the mariadb-version field), UPGRADE_FROM_MYSQL (same as YES and toggle the algorithm MERGE&lt;-&gt;TEMPTABLE.</p> 
<p>•<b>--protocol={TCP|SOCKET|PIPE|MEMORY}</b></p><p>The connection protocol to use for connecting to the server. It is useful when the other connection parameters normally would cause a protocol to be used other than the one you want.</p> 
<p>•<b>--quick</b>, <b>-q</b></p><p>If you are using this option to check tables, it prevents the check from scanning the rows to check for incorrect links. This is the fastest check method.</p>
<p>If you are using this option to repair tables, it tries to repair only the index tree. This is the fastest repair method.</p> 
<p>•<b>--repair</b>, <b>-r</b></p><p>Perform a repair that can fix almost anything except unique keys that are not unique.</p> 
<p>•<b>--silent</b>, <b>-s</b></p><p>Silent mode. Print only error messages.</p> 
<p>•<b>--skip-database=</b><b></b><i>db_name</i></p><p>Don't process the database (case-sensitive) specified as argument.</p> 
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
<p>•<b>--tables</b></p><p>Override the <b>--databases</b> or <b>-B</b> option. All name arguments following the option are regarded as table names.</p> 
<p>•<b>--use-frm</b></p><p>For repair operations on MyISAM tables, get the table structure from the .frm file so that the table can be repaired even if the .MYI header is corrupted.</p> 
<p>•<b>--user=</b><b></b><i>user_name</i>, <b>-u </b><b></b><i>user_name</i></p><p>The MariaDB user name to use when connecting to the server.</p> 
<p>•<b>--verbose</b>, <b>-v</b></p><p>Verbose mode. Print information about the various stages of program operation. Using one <b>--verbose</b> option will give you more information about what mariadb-check is doing.</p>
<p>Using two <b>--verbose</b> options will also give you connection information.</p>
<p>Using it 3 times will print out all CHECK, RENAME and ALTER TABLE during the check phase.</p> 
<p>•<b>--version</b>, <b>-V</b></p><p>Display version information and exit.</p> 
<p>•<b>--write-binlog</b></p><p>This option is enabled by default, so that ANALYZE TABLE, OPTIMIZE TABLE, and REPAIR TABLE statements generated by <b>mariadb-check</b> are written to the binary log. Use <b>--skip-write-binlog</b> to cause NO_WRITE_TO_BINLOG to be added to the statements so that they are not logged. Use the <b>--skip-write-binlog</b> when these statements should not be sent to replication slaves or run when using the binary logs for recovery from backup.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
