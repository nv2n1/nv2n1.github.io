---
title: "mariadb-test-embedded(1)"
name: "mariadb-test-embedded"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-test-embedded/"
description: "mariadb-test – program to run test cases (mariadb-test is now a symlink to mariadb-test) mariadb-test-embedded – program to run embedded test cases"
---

<p>mariadb-test – program to run test cases (mariadb-test is now a symlink to mariadb-test) <br/> mariadb-test-embedded - program to run embedded test cases</p> <h2>SYNOPSIS</h2>
<p>mariadb-test [options] [db_name]</p><p>mariadb-test-embedded [options] [db_name]</p><h2>DESCRIPTION</h2>
<p>The <b>mariadb-test</b> program runs a test case against a MariaDB server and optionally compares the output with a result file. This program reads input written in a special test language. Typically, you invoke <b>mariadb-test</b> via <b>mariadb-test-run.pl</b> rather than invoking it directly.</p>
<p><b>mariadb-test-embedded</b> is similar but is built with support for the libmariadbd embedded server.</p>
<p>Features of <b>mariadb-test</b>:</p>

<p>•Can send SQL statements to MariaDB servers for execution</p>

<p>•Can execute external shell commands</p>

<p>•Can test whether the result from an SQL statement or shell command is as expected</p>

<p>•Can connect to one or more standalone <b>mariadbd</b> servers and switch between connections</p>

<p>•Can connect to an embedded server (libmariadbd), if MariaDB is compiled with support for libmariadbd. (In this case, the executable is named <b>mariadb-test-embedded</b> rather than <b>mariadb-test</b>.)</p>
<p>By default, <b>mariadb-test</b> reads the test case on the standard input. To run <b>mariadb-test</b> this way, you normally invoke it like this:</p>
 <pre>shell&gt; <b>mariadb-test [</b><b></b><i>options</i><b>] [</b><b></b><i>db_name</i><b>] &lt; </b><b></b><i>test_file</i></pre> <p>You can also name the test case file with a <b>--test-file=</b><b></b><i>file_name</i> option.</p>
<p>The exit value from <b>mariadb-test</b> is 0 for success, 1 for failure, and 62 if it skips the test case (for example, if after checking some preconditions it decides not to run the test).</p>
<p><b>mariadb-test</b> supports the following options:</p>

<p>•<b>--help</b>, <b>-?</b></p><p>Display a help message and exit.</p> 
<p>•<b>--basedir=</b><b></b><i>dir_name</i>, <b>-b </b><b></b><i>dir_name</i></p><p>The base directory for tests.</p> 
<p>•<b>--character-sets-dir=</b><b></b><i>path</i></p><p>The directory where character sets are installed.</p> 
<p>•<b>--compress</b>, <b>-C</b></p><p>Compress all information sent between the client and the server if both support compression.</p> 
<p>•<b>--connect-timeout=</b><i>num</i></p><p>This can be used to set the MYSQL_OPT_CONNECT_TIMEOUT parameter of mysql_options to change the number of seconds before an unsuccessful connection attempt times out.</p> 
<p>•<b>--continue-on-error</b></p><p>Continue test even if we got an error. This is mostly useful when testing a storage engine to see what from a test file it can execute, or to find all syntax errors in a newly created big test file.</p> 
<p>•<b>--cursor-protocol</b></p><p>Use cursors for prepared statements.</p> 
<p>•<b>--database=</b><b></b><i>db_name</i>, <b>-D </b><b></b><i>db_name</i></p><p>The default database to use.</p> 
<p>•<b>--debug[=</b><b></b><i>debug_options</i><b>]</b>, <b>-#[</b><b></b><i>debug_options</i><b>]</b></p><p>Write a debugging log if MariaDB is built with debugging support. The default <i>debug_options</i> value is 'd:t:S:i:O,/tmp/mariadb-test.trace'.</p> 
<p>•<b>--debug-check</b></p><p>Print some debugging information when the program exits.</p> 
<p>•<b>--debug-info</b></p><p>Print debugging information and memory and CPU usage statistics when the program exits.</p> 
<p>•<b>--host=</b><b></b><i>host_name</i>, <b>-h </b><b></b><i>host_name</i></p><p>Connect to the MariaDB server on the given host.</p> 
<p>•<b>--logdir=</b><b></b><i>dir_name</i></p><p>The directory to use for log files.</p> 
<p>•<b>--mark-progress</b></p><p>Write the line number and elapsed time to <i>test_file</i>.progress.</p> 
<p>•<b>--max-connect-retries=</b><b></b><i>num</i></p><p>The maximum number of connection attempts when connecting to server.</p> 
<p>•<b>--max-connections=</b><b></b><i>num</i></p><p>The maximum number of simultaneous server connections per client (that is, per test). If not set, the maximum is 128. Minimum allowed limit is 8, maximum is 5120.</p> 
<p>•<b>--no-defaults</b></p><p>Do not read default options from any option files. If used, this must be the first option.</p> 
<p>•<b>--non-blocking-api</b></p><p>Use the non-blocking client API for communication.</p> 
<p>•<b>--overlay-dir=</b><i>dir_name</i></p><p>Overlay directory.</p> 
<p>•<b>--password[=</b><b></b><i>password</i><b>]</b>, <b>-p[</b><b></b><i>password</i><b>]</b></p><p>The password to use when connecting to the server. If you use the short option form (<b>-p</b>), you <i>cannot</i> have a space between the option and the password. If you omit the <i>password</i> value following the <b>--password</b> or <b>-p</b> option on the command line, you are prompted for one.</p> 
<p>•<b>--plugin-dir=</b><i>dir_name</i></p><p>Directory for client-side plugins.</p> 
<p>•<b>--port=</b><b></b><i>port_num</i>, <b>-P </b><b></b><i>port_num</i></p><p>The TCP/IP port number to use for the connection or 0 for default to, in order of preference, my.cnf, $MYSQL_TCP_PORT, /etc/services, built-in default (3306).</p> 
<p>•<b>--prologue=</b><b></b><i>name</i></p><p>Include the contents of the given file before processing the contents of the test file. The included file should have the same format as other <b>mariadb-test</b> test files. This option has the same effect as putting a --source <i>file_name</i> command as the first line of the test file.</p> 
<p>•<b>--protocol={TCP|SOCKET|PIPE|MEMORY}</b></p><p>The connection protocol to use for connecting to the server. It is useful when the other connection parameters normally would cause a protocol to be used other than the one you want.</p> 
<p>•<b>--ps-protocol</b></p><p>Use the prepared-statement protocol for communication.</p> 
<p>•<b>--quiet</b></p><p>Suppress all normal output. This is a synonym for <b>--silent</b>.</p> 
<p>•<b>--record</b>, <b>-r</b></p><p>Record the output that results from running the test file into the file named by the <b>--result-file</b> option, if that option is given. It is an error to use this option without also using <b>--result-file</b>.</p> 
<p>•<b>--result-file=</b><b></b><i>file_name</i>, <b>-R </b><b></b><i>file_name</i></p><p>This option specifies the file for test case expected results. <b>--result-file</b>, together with <b>--record</b>, determines how <b>mariadb-test</b> treats the test actual and expected results for a test case:</p>

<p>•If the test produces no results, <b>mariadb-test</b> exits with an error message to that effect, unless <b>--result-file</b> is given and the named file is an empty file.</p>

<p>•Otherwise, if <b>--result-file</b> is not given, <b>mariadb-test</b> sends test results to the standard output.</p>

<p>•With <b>--result-file</b> but not <b>--record</b>, <b>mariadb-test</b> reads the expected results from the given file and compares them with the actual results. If the results do not match, <b>mariadb-test</b> writes a .reject file in the same directory as the result file, outputs a diff of the two files, and exits with an error.</p>

<p>•With both <b>--result-file</b> and <b>--record</b>, <b>mariadb-test</b> updates the given file by writing the actual test results to it.</p> 
<p>•<b>--result-format-version=</b><i>#</i></p><p>Version of the result file format to use.</p> 
<p>•<b>--server-arg=</b><b></b><i>value</i>, <b>-A </b><b></b><i>value</i></p><p>Pass the argument as an argument to the embedded server. For example, <b>--server-arg=--tmpdir=/tmp</b> or <b>--server-arg=--core</b>. Up to 64 arguments can be given.</p> 
<p>•<b>--server-file=</b><b></b><i>file_name</i>, <b>-F </b><b></b><i>file_name</i></p><p>Read arguments for the embedded server from the given file. The file should contain one argument per line.</p> 
<p>•<b>--silent</b>, <b>-s</b></p><p>Suppress all normal output.</p> 
<p>•<b>--sleep=</b><b></b><i>num</i>, <b>-T </b><b></b><i>num</i></p><p>Cause all sleep commands in the test case file to sleep <i>num</i> seconds. This option does not affect real_sleep commands.</p>
<p>An option value of 0 can be used, which effectively disables sleep commands in the test case.</p> 
<p>•<b>--socket=</b><b></b><i>path</i>, <b>-S </b><b></b><i>path</i></p><p>The socket file to use when connecting to localhost (which is the default host).</p> 
<p>•<b>--sp-protocol</b></p><p>Execute DML statements within a stored procedure. For every DML statement, <b>mariadb-test</b> creates and invokes a stored procedure that executes the statement rather than executing the statement directly.</p> 
<p>•<b>--ssl</b></p><p>Enable SSL for connection (automatically enabled with other flags). Disable with <b>--skip-ssl</b>.</p> 
<p>•<b>--ssl-ca=</b><i>name</i></p><p>CA file in PEM format (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-capath=</b><i>name</i></p><p>CA directory (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-cert=</b><i>name</i></p><p>X509 cert in PEM format (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-cipher=</b><i>name</i></p><p>SSL cipher to use (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-key=</b><i>name</i></p><p>X509 key in PEM format (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-crl=</b><i>name</i></p><p>Certificate revocation list (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-crlpath=</b><i>name</i></p><p>Certificate revocation list path (check OpenSSL docs, implies <b>--ssl</b>).</p> 
<p>•<b>--ssl-verify-server-cert</b></p><p>Verify server's &quot;Common Name&quot; in its cert against hostname used when connecting. This option is disabled by default.</p> 
<p>•<b>--suite-dir=</b><i>dir_name</i></p><p>Suite directory.</p> 
<p>•<b>--tail-lines=</b><b></b><i>nn</i></p><p>Specify how many lines of the result to include in the output if the test fails because an SQL statement fails. The default is 0, meaning no lines of result printed.</p> 
<p>•<b>--test-file=</b><b></b><i>file_name</i>, <b>-x </b><b></b><i>file_name</i></p><p>Read test input from this file. The default is to read from the standard input.</p> 
<p>•<b>--timer-file=</b><b></b><i>file_name</i>, <b>-m </b><b></b><i>file_name</i></p><p>If given, the number of microseconds spent running the test will be written to this file. This is used by <b>mariadb-test-run.pl</b> for its reporting.</p> 
<p>•<b>--tmpdir=</b><b></b><i>dir_name</i>, <b>-t </b><b></b><i>dir_name</i></p><p>The temporary directory where socket files are created.</p> 
<p>•<b>--user=</b><b></b><i>user_name</i>, <b>-u </b><b></b><i>user_name</i></p><p>The MariaDB user name to use when connecting to the server.</p> 
<p>•<b>--verbose</b>, <b>-v</b></p><p>Verbose mode. Print out more information about what the program does.</p> 
<p>•<b>--version</b>, <b>-V</b></p><p>Display version information and exit.</p> 
<p>•<b>--view-protocol</b></p><p>Every SELECT statement is wrapped inside a view.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007, 2010, Oracle and/or its affiliates, 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
