---
title: "mariadb-access(1)"
name: "mariadb-access"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-access/"
description: "mariadb-access – client for checking access privileges (mariadb-access is now a symlink to mariadb-access)"
---

<p>mariadb-access – client for checking access privileges (mariadb-access is now a symlink to mariadb-access)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-access [host_name
    [user_name [db_name]]]
    [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mariadb-access</b> is a diagnostic tool written by Yves Carlier. It checks the access privileges for a host name, user name, and database combination. Note that <b>mariadb-access</b> checks access using only the user, db, and host tables. It does not check table, column, or routine privileges specified in the tables_priv, columns_priv, or procs_priv tables.</p>
<p>Invoke <b>mariadb-access</b> like this:</p>
 <pre>shell&gt; <b>mariadb-access [</b><b></b><i>host_name</i><b> [</b><b></b><i>user_name</i><b> [</b><b></b><i>db_name</i><b>]]] [</b><b></b><i>options</i><b>]</b></pre> <p><b>mariadb-access</b> supports the following options.</p>

<p>•<b>--help</b>, <b>-?</b></p><p>Display a help message and exit.</p> 
<p>•<b>--brief</b>, <b>-b</b></p><p>Generate reports in single-line tabular format.</p> 
<p>•<b>--commit</b></p><p>Copy the new access privileges from the temporary tables to the original grant tables. The grant tables must be flushed for the new privileges to take effect. (For example, execute a <b>mariadb-admin reload</b> command.)</p> 
<p>•<b>--copy</b></p><p>Reload the temporary grant tables from original ones.</p> 
<p>•<b>--db=</b><b></b><i>db_name</i>, <b>-d </b><b></b><i>db_name</i></p><p>Specify the database name.</p> 
<p>•<b>--debug=</b><b></b><i>N</i></p><p>Specify the debug level. <i>N</i> can be an integer from 0 to 3.</p> 
<p>•<b>--host=</b><b></b><i>host_name</i>, <b>-h </b><b></b><i>host_name</i></p><p>The host name to use in the access privileges.</p> 
<p>•<b>--howto</b></p><p>Display some examples that show how to use <b>mariadb-access</b>.</p> 
<p>•<b>--old_server</b></p><p>Connect to a very old MySQL server (before MySQL 3.21) that does not know how to handle full WHERE clauses.</p> 
<p>•<b>--password[=</b><b></b><i>password</i><b>]</b>, <b>-p[</b><b></b><i>password</i><b>]</b></p><p>The password to use when connecting to the server. If you omit the <i>password</i> value following the <b>--password</b> or <b>-p</b> option on the command line, <b>mariadb-access</b> prompts for one.</p>
<p>Specifying a password on the command line should be considered insecure. See Section 5.3.2.2, “End-User Guidelines for Password Security”.</p> 
<p>•<b>--plan</b></p><p>Display suggestions and ideas for future releases.</p> 
<p>•<b>--preview</b></p><p>Show the privilege differences after making changes to the temporary grant tables.</p> 
<p>•<b>--relnotes</b></p><p>Display the release notes.</p> 
<p>•<b>--rhost=</b><b></b><i>host_name</i>, <b>-H </b><b></b><i>host_name</i></p><p>Connect to the MariaDB server on the given host.</p> 
<p>•<b>--rollback</b></p><p>Undo the most recent changes to the temporary grant tables.</p> 
<p>•<b>--spassword[=</b><b></b><i>password</i><b>]</b>, <b>-P[</b><b></b><i>password</i><b>]</b></p><p>The password to use when connecting to the server as the superuser. If you omit the <i>password</i> value following the <b>--spassword</b> or <b>-p</b> option on the command line, <b>mariadb-access</b> prompts for one.</p>
<p>Specifying a password on the command line should be considered insecure. See Section 5.3.2.2, “End-User Guidelines for Password Security”.</p> 
<p>•<b>--superuser=</b><b></b><i>user_name</i>, <b>-U </b><b></b><i>user_name</i></p><p>Specify the user name for connecting as the superuser.</p> 
<p>•<b>--table</b>, <b>-t</b></p><p>Generate reports in table format.</p> 
<p>•<b>--user=</b><b></b><i>user_name</i>, <b>-u </b><b></b><i>user_name</i></p><p>The user name to use in the access privileges.</p> 
<p>•<b>--version</b>, <b>-v</b></p><p>Display version information and exit.</p> <p>If your MariaDB distribution is installed in some non-standard location, you must change the location where <b>mariadb-access</b> expects to find the <b>mariadb</b> client. Edit the mariadb-access script at approximately line 18. Search for a line that looks like this:</p>
 <pre>$MYSQL     = '/usr/local/bin/mariadb';    # path to mariadb executable</pre> <p>Change the path to reflect the location where <b>mariadb</b> actually is stored on your system. If you do not do this, a Broken pipe error will occur when you run <b>mariadb-access</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
