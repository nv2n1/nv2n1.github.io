---
title: "mariadb-hotcopy(1)"
name: "mariadb-hotcopy"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-hotcopy/"
description: "mariadb-hotcopy – a database backup program (mariadb-hotcopy is now a symlink to mariadb-hotcopy)"
---

<p>mariadb-hotcopy – a database backup program (mariadb-hotcopy is now a symlink to mariadb-hotcopy)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-hotcopy arguments</code></pre><h2>DESCRIPTION</h2>
<p><b>mariadb-hotcopy</b> is a Perl script that was originally written and contributed by Tim Bunce. It uses FLUSH TABLES, LOCK TABLES, and cp or scp to make a database backup. It is a fast way to make a backup of the database or single tables, but it can be run only on the same machine where the database directories are located. <b>mariadb-hotcopy</b> works only for backing up MyISAM and ARCHIVE tables. It runs on Unix and NetWare.</p>
<p>To use <b>mariadb-hotcopy</b>, you must have read access to the files for the tables that you are backing up, the SELECT privilege for those tables, the RELOAD privilege (to be able to execute FLUSH TABLES), and the LOCK TABLES privilege (to be able to lock the tables).</p>
 <pre>shell&gt; <b>mariadb-hotcopy </b><b></b><i>db_name</i><b> [</b><b></b><i>/path/to/new_directory</i><b>]</b></pre>  <pre>shell&gt; <b>mariadb-hotcopy </b><b></b><i>db_name_1</i><b> ... </b><b></b><i>db_name_n</i><b> </b><b></b><i>/path/to/new_directory</i></pre> <p>Back up tables in the given database that match a regular expression:</p>
 <pre>shell&gt; <b>mariadb-hotcopy </b><b></b><i>db_name</i><b>./</b><b></b><i>regex</i><b>/</b></pre> <p>The regular expression for the table name can be negated by prefixing it with a tilde (“~”):</p>
 <pre>shell&gt; <b>mariadb-hotcopy </b><b></b><i>db_name</i><b>./~</b><b></b><i>regex</i><b>/</b></pre> <p><b>mariadb-hotcopy</b> supports the following options, which can be specified on the command line or in the [mariadb-hotcopy] and [client] option file groups.</p>

<p>•<b>--help</b>, <b>-?</b></p><p>Display a help message and exit.</p> 
<p>•<b>--addtodest</b></p><p>Do not rename target directory (if it exists); merely add files to it.</p> 
<p>•<b>--allowold</b></p><p>Do not abort if a target exists; rename it by adding an _old suffix.</p> 
<p>•<b>--checkpoint=</b><b></b><i>db_name</i><b>.</b><b></b><i>tbl_name</i></p><p>Insert checkpoint entries into the specified database <i>db_name</i> and table <i>tbl_name</i>.</p> 
<p>•<b>--chroot=</b><b></b><i>path</i></p><p>Base directory of the <b>chroot</b> jail in which <b>mariadbd</b> operates. The <i>path</i> value should match that of the <b>--chroot</b> option given to <b>mariadbd</b>.</p> 
<p>•<b>--debug</b></p><p>Enable debug output.</p> 
<p>•<b>--dryrun</b>, <b>-n</b></p><p>Report actions without performing them.</p> 
<p>•<b>--flushlog</b></p><p>Flush logs after all tables are locked.</p> 
<p>•<b>--host=</b><b></b><i>host_name</i>, <b>-h </b><b></b><i>host_name</i></p><p>The host name of the local host to use for making a TCP/IP connection to the local server. By default, the connection is made to localhost using a Unix socket file.</p> 
<p>•<b>--keepold</b></p><p>Do not delete previous (renamed) target when done.</p> 
<p>•<b>--method=</b><b></b><i>command</i></p><p>The method for copying files (cp or scp). The default is cp.</p> 
<p>•<b>--noindices</b></p><p>Do not include full index files for MyISAM tables in the backup. This makes the backup smaller and faster. The indexes for reloaded tables can be reconstructed later with <b>myisamchk -rq</b>.</p> 
<p>•<b>--old-server</b></p><p>Connect to old MySQL-server (before v5.5) which doesn't have FLUSH TABLES WITH READ LOCK fully implemented..</p> 
<p>•<b>--password=</b><b></b><i>password</i>, <b>-p</b><b></b><i>password</i></p><p>The password to use when connecting to the server. The password value is not optional for this option, unlike for other MariaDB programs.</p>
<p>Specifying a password on the command line should be considered insecure. You can use an option file to avoid giving the password on the command line.</p> 
<p>•<b>--port=</b><b></b><i>port_num</i>, <b>-P </b><b></b><i>port_num</i></p><p>The TCP/IP port number to use when connecting to the local server.</p> 
<p>•<b>--quiet</b>, <b>-q</b></p><p>Be silent except for errors.</p> 
<p>•<b>--record_log_pos=</b><b></b><i>db_name</i><b>.</b><b></b><i>tbl_name</i></p><p>Record master and slave status in the specified database <i>db_name</i> and table <i>tbl_name</i>.</p> 
<p>•<b>--regexp=</b><b></b><i>expr</i></p><p>Copy all databases with names that match the given regular expression.</p> 
<p>•<b>--resetmaster</b></p><p>Reset the binary log after locking all the tables.</p> 
<p>•<b>--resetslave</b></p><p>Reset the master.info file after locking all the tables.</p> 
<p>•<b>--socket=</b><b></b><i>path</i>, <b>-S </b><b></b><i>path</i></p><p>The Unix socket file to use for connections to localhost.</p> 
<p>•<b>--suffix=</b><b></b><i>str</i></p><p>The suffix to use for names of copied databases.</p> 
<p>•<b>--tmpdir=</b><b></b><i>path</i></p><p>The temporary directory. The default is /tmp.</p> 
<p>•<b>--user=</b><b></b><i>user_name</i>, <b>-u </b><b></b><i>user_name</i></p><p>The MariaDB user name to use when connecting to the server.</p> <p>Use perldoc for additional <b>mariadb-hotcopy</b> documentation, including information about the structure of the tables needed for the <b>--checkpoint</b> and <b>--record_log_pos</b> options:</p>
 <pre>shell&gt; <b>perldoc mariadb-hotcopy</b></pre> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
