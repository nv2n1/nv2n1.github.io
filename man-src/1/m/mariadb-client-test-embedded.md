---
title: "mariadb-client-test-embedded(1)"
name: "mariadb-client-test-embedded"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-client-test-embedded/"
description: "mariadb-client-test – test client API (mariadb-client-test is now a symlink to mariadb-client-test) mariadb-client-test-embedded – test client API for embedded server (mariadb-client-test-embedded is now a symlink to..."
---

<p>mariadb-client-test – test client API (mariadb-client-test is now a symlink to mariadb-client-test) <br/> mariadb-client-test-embedded - test client API for embedded server (mariadb-client-test-embedded is now a symlink to mariadb-client-test-embedded)</p> <h2>SYNOPSIS</h2>
<p>mariadb-client-test [options] [test_name] ...</p><p>mariadb-client-test-embedded [options] [test_name] ...</p><h2>DESCRIPTION</h2>
<p>The <b>mariadb-client-test</b> program is used for testing aspects of the MariaDB client API that cannot be tested using <b>mariadb-test</b> and its test language. <b>mariadb-client-test-embedded</b> is similar but used for testing the embedded server. Both programs are run as part of the test suite.</p>
<p>The source code for the programs can be found in in tests/mariadb-client-test.c in a source distribution. The program serves as a good source of examples illustrating how to use various features of the client API.</p>
<p><b>mariadb-client-test</b> is used in a test by the same name in the main tests suite of <b>mariadb-test-run.pl</b> but may also be run directly. Unlike the other programs listed here, it does not read an external description of what tests to run. Instead, all tests are coded into the program, which is written to cover all aspects of the C language API.</p>
<p><b>mariadb-client-test</b> supports the following options:</p>

<p>•<b>--help</b>, <b>-?</b></p><p>Display a help message and exit.</p> 
<p>•<b>--basedir=</b><b></b><i>dir_name</i>, <b>-b </b><b></b><i>dir_name</i></p><p>The base directory for the tests.</p> 
<p>•<b>--count=</b><b></b><i>count</i>, <b>-t </b><b></b><i>count</i></p><p>The number of times to execute the tests.</p> 
<p>•<b>--database=</b><b></b><i>db_name</i>, <b>-D </b><b></b><i>db_name</i></p><p>The database to use.</p> 
<p>•<b>--debug[=</b><b></b><i>debug_options</i><b>]</b>, <b>-#[</b><b></b><i>debug_options</i><b>]</b></p><p>Write a debugging log if MariaDB is built with debugging support. The default <i>debug_options</i> value is 'd:t:o,/tmp/mariadb-client-test.trace'.</p> 
<p>•<b>--getopt-ll-test=</b><b></b><i>option</i>, <b>-g </b><b></b><i>option</i></p><p>Option to use for testing bugs in the getopt library.</p> 
<p>•<b>--host=</b><b></b><i>host_name</i>, <b>-h </b><b></b><i>host_name</i></p><p>Connect to the MariaDB server on the given host.</p> 
<p>•<b>--password[=</b><b></b><i>password</i><b>]</b>, <b>-p[</b><b></b><i>password</i><b>]</b></p><p>The password to use when connecting to the server. If you use the short option form (<b>-p</b>), you <i>cannot</i> have a space between the option and the password. If you omit the <i>password</i> value following the <b>--password</b> or <b>-p</b> option on the command line, you are prompted for one.</p> 
<p>•<b>--port=</b><b></b><i>port_num</i>, <b>-P </b><b></b><i>port_num</i></p><p>The TCP/IP port number to use for the connection.</p> 
<p>•<b>--server-arg=</b><b></b><i>arg</i>, <b>-A </b><b></b><i>arg</i></p><p>Argument to send to the embedded server.</p> 
<p>•<b>--show-tests</b>, <b>-T</b></p><p>Show all test names.</p> 
<p>•<b>--silent</b>, <b>-s</b></p><p>Be more silent.</p> 
<p>•<b>--socket=</b><b></b><i>path</i>, <b>-S </b><b></b><i>path</i></p><p>The socket file to use when connecting to localhost (which is the default host).</p> 
<p>•<b>--testcase</b>, <b>-c</b></p><p>The option is used when called from <b>mariadb-test-run.pl</b>, so that <b>mariadb-client-test</b> may optionally behave in a different way than if called manually, for example by skipping some tests. Currently, there is no difference in behavior but the option is included in order to make this possible.</p> 
<p>•<b>--user=</b><b></b><i>user_name</i>, <b>-u </b><b></b><i>user_name</i></p><p>The MariaDB user name to use when connecting to the server.</p> 
<p>•<b>-v </b><b></b><i>dir_name</i>, <b>--vardir=</b><b></b><i>dir_name</i></p><p>The data directory for tests. The default is mariadb-test/var.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007, 2010, Oracle and/or its affiliates, 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
