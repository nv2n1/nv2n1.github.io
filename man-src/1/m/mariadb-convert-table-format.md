---
title: "mariadb-convert-table-format(1)"
name: "mariadb-convert-table-format"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-convert-table-format/"
description: "mariadb-convert-table-format – convert tables to use a given storage engine (mariadb-convert-table-format is now a symlink to mariadb-convert-table-format)"
---

<p>mariadb-convert-table-format – convert tables to use a given storage engine (mariadb-convert-table-format is now a symlink to mariadb-convert-table-format)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-convert-table-format [options]
    db_name</code></pre><h2>DESCRIPTION</h2>
<p><b>mariadb_convert_table_format</b> converts the tables in a database to use a particular storage engine (MyISAM by default). <b>mariadb-convert-table-format</b> is written in Perl and requires that the DBI and DBD::MariaDB Perl modules be installed (see Section 2.15, “Perl Installation Notes”).</p>
<p>Invoke <b>mariadb-convert-table-format</b> like this:</p>
 <pre>shell&gt; <b>mariadb-convert-table-format [</b><b></b><i>options</i><b>]</b><b></b><i>db_name</i></pre> <p>The <i>db_name</i> argument indicates the database containing the tables to be converted.</p>
<p><b>mariadb-convert-table-format</b> supports the options described in the following list.</p>

<p>•<b>--help</b></p><p>Display a help message and exit.</p> 
<p>•<b>--force</b></p><p>Continue even if errors occur.</p> 
<p>•<b>--host=</b><b></b><i>host_name</i></p><p>Connect to the MariaDB server on the given host.</p> 
<p>•<b>--password=</b><b></b><i>password</i></p><p>The password to use when connecting to the server. Note that the password value is not optional for this option, unlike for other MariaDB programs.</p>
<p>Specifying a password on the command line should be considered insecure. You can use an option file to avoid giving the password on the command line.</p> 
<p>•<b>--port=</b><b></b><i>port_num</i></p><p>The TCP/IP port number to use for the connection.</p> 
<p>•<b>--socket=</b><b></b><i>path</i></p><p>For connections to localhost, the Unix socket file to use.</p> 
<p>•<b>--type=</b><b></b><i>engine_name</i></p><p>Specify the storage engine that the tables should be converted to use. The default is MyISAM if this option is not given.</p> 
<p>•<b>--user=</b><b></b><i>user_name</i></p><p>The MariaDB user name to use when connecting to the server.</p> 
<p>•<b>--verbose</b></p><p>Verbose mode. Print more information about what the program does.</p> 
<p>•<b>--version</b></p><p>Display version information and exit.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
