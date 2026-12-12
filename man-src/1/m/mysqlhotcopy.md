---

title: "mysqlhotcopy(1)"
name: "mysqlhotcopy"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mysqlhotcopy/"
description: "mysqlhotcopy – a database backup program"
---

<p> mysqlhotcopy &#8211; a database backup program </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>mysqlhotcopy </code><i>arguments</i></dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>mysqlhotcopy</code></p>
<dd>is a Perl script that was originally written and contributed by Tim Bunce. It uses FLUSH TABLES, LOCK TABLES, and cp or scp to make a database backup. It is a fast way to make a backup of the database or single tables, but it can be run only on the same machine where the database directories are located. <code>mysqlhotcopy</code> works only for backing up MyISAM and ARCHIVE tables. It runs on Unix and NetWare. </dd>
<p> To use <code>mysqlhotcopy</code>, you must have read access to the files for the tables that you are backing up, the SELECT privilege for those tables, the RELOAD privilege (to be able to execute FLUSH TABLES), and the LOCK TABLES privilege (to be able to lock the tables). </p>
<dl>
<dd>
<pre>
shell&gt; <code>mysqlhotcopy </code><i>db_name</i><code> [</code><i>/path/to/new_directory</i><code>]</code>
</pre>
</dd></dl>
<dl>
<dd>
<pre>
shell&gt; <code>mysqlhotcopy </code><i>db_name_1</i><code> ... </code><i>db_name_n</i><i>/path/to/new_directory</i>
</pre>
</dd></dl>
<p> Back up tables in the given database that match a regular expression: </p>
<dl>
<dd>
<pre>
shell&gt; <code>mysqlhotcopy </code><i>db_name</i><code>./</code><i>regex</i><code>/</code>
</pre>
</dd></dl>
<p> The regular expression for the table name can be negated by prefixing it with a tilde (&#8220;~&#8221;): </p>
<dl>
<dd>
<pre>
shell&gt; <code>mysqlhotcopy </code><i>db_name</i><code>./~</code><i>regex</i><code>/</code>
</pre>
</dd></dl>
<p> <code>mysqlhotcopy</code> supports the following options, which can be specified on the command line or in the [mysqlhotcopy] and [client] option file groups. </p>
<dl>
<dd> &bull; <code>--help</code>, <code>-?</code> </dd>
<p> Display a help message and exit.</dl>
<dl>
<dd> &bull; <code>--addtodest</code> </dd>
<p> Do not rename target directory (if it exists); merely add files to it.</dl>
<dl>
<dd> &bull; <code>--allowold</code> </dd>
<p> Do not abort if a target exists; rename it by adding an _old suffix.</dl>
<dl>
<dd> &bull; <code>--checkpoint=</code><i>db_name</i><code>.</code><i>tbl_name</i> </dd>
<p> Insert checkpoint entries into the specified database <i>db_name</i> and table <i>tbl_name</i>.</dl>
<dl>
<dd> &bull; <code>--chroot=</code><i>path</i> </dd>
<p> Base directory of the <code>chroot</code> jail in which <code>mysqld</code> operates. The <i>path</i> value should match that of the <code>--chroot</code> option given to <code>mysqld</code>.</dl>
<dl>
<dd> &bull; <code>--debug</code> </dd>
<p> Enable debug output.</dl>
<dl>
<dd> &bull; <code>--dryrun</code>, <code>-n</code> </dd>
<p> Report actions without performing them.</dl>
<dl>
<dd> &bull; <code>--flushlog</code> </dd>
<p> Flush logs after all tables are locked.</dl>
<dl>
<dd> &bull; <code>--host=</code><i>host_name</i>, <code>-h </code><i>host_name</i> </dd>
<p> The host name of the local host to use for making a TCP/IP connection to the local server. By default, the connection is made to localhost using a Unix socket file.</dl>
<dl>
<dd> &bull; <code>--keepold</code> </dd>
<p> Do not delete previous (renamed) target when done.</dl>
<dl>
<dd> &bull; <code>--method=</code><i>command</i> </dd>
<p> The method for copying files (cp or scp). The default is cp.</dl>
<dl>
<dd> &bull; <code>--noindices</code> </dd>
<p> Do not include full index files for MyISAM tables in the backup. This makes the backup smaller and faster. The indexes for reloaded tables can be reconstructed later with <code>myisamchk -rq</code>.</dl>
<dl>
<dd> &bull; <code>--old-server</code> </dd>
<p> Connect to old MySQL-server (before v5.5) which doesn&#8217;t have FLUSH TABLES WITH READ LOCK fully implemented..</dl>
<dl>
<dd> &bull; <code>--password=</code><i>password</i>, <code>-p</code><i>password</i> </dd>
<p> The password to use when connecting to the server. The password value is not optional for this option, unlike for other MariaDB programs. </p>
<p> Specifying a password on the command line should be considered insecure. You can use an option file to avoid giving the password on the command line.</dl>
<dl>
<dd> &bull; <code>--port=</code><i>port_num</i>, <code>-P </code><i>port_num</i> </dd>
<p> The TCP/IP port number to use when connecting to the local server.</dl>
<dl>
<dd> &bull; <code>--quiet</code>, <code>-q</code> </dd>
<p> Be silent except for errors.</dl>
<dl>
<dd> &bull; <code>--record_log_pos=</code><i>db_name</i><code>.</code><i>tbl_name</i> </dd>
<p> Record master and slave status in the specified database <i>db_name</i> and table <i>tbl_name</i>.</dl>
<dl>
<dd> &bull; <code>--regexp=</code><i>expr</i> </dd>
<p> Copy all databases with names that match the given regular expression.</dl>
<dl>
<dd> &bull; <code>--resetmaster</code> </dd>
<p> Reset the binary log after locking all the tables.</dl>
<dl>
<dd> &bull; <code>--resetslave</code> </dd>
<p> Reset the master.info file after locking all the tables.</dl>
<dl>
<dd> &bull; <code>--socket=</code><i>path</i>, <code>-S </code><i>path</i> </dd>
<p> The Unix socket file to use for connections to localhost.</dl>
<dl>
<dd> &bull; <code>--suffix=</code><i>str</i> </dd>
<p> The suffix to use for names of copied databases.</dl>
<dl>
<dd> &bull; <code>--tmpdir=</code><i>path</i> </dd>
<p> The temporary directory. The default is /tmp.</dl>
<dl>
<dd> &bull; <code>--user=</code><i>user_name</i>, <code>-u </code><i>user_name</i> </dd>
<p> The MariaDB user name to use when connecting to the server.</dl>
<p> Use perldoc for additional <code>mysqlhotcopy</code> documentation, including information about the structure of the tables needed for the <code>--checkpoint</code> and <code>--record_log_pos</code> options: </p>
<dl>
<dd>
<pre>
shell&gt; <code>perldoc mysqlhotcopy</code>
</pre>
</dd></dl>
<h2>COPYRIGHT</h2>
<p> Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2015 MariaDB Foundation </p>
<p> This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License. </p>
<p> This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details. </p>
<p> You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA or see <a rel="nofollow" href="http://www.gnu.org/licenses/.">http://www.gnu.org/licenses/.</a> </p>
<h2>SEE ALSO</h2>
<p> For more information, please refer to the MariaDB Knowledge Base, available online at <a rel="nofollow" href="https://mariadb.com/kb/">https://mariadb.com/kb/</a></p>
<h2>AUTHOR</h2>
<p> MariaDB Foundation (<a rel="nofollow" href="http://www.mariadb.org/">http://www.mariadb.org/</a>). </p>
