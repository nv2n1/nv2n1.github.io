---
title: "mariadb-install-db(1)"
name: "mariadb-install-db"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-install-db/"
description: "mariadb-install-db – initialize MariaDB data directory (mariadb-install-db is now a symlink to mariadb-install-db)"
---

<p>mariadb-install-db – initialize MariaDB data directory (mariadb-install-db is now a symlink to mariadb-install-db)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-install-db [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mariadb-install-db</b> initializes the MariaDB data directory and creates the system tables that it contains, if they do not exist.</p>
<p>To invoke <b>mariadb-install-db</b>, use the following syntax:</p>
 <pre>shell&gt; <b>mariadb-install-db [</b><b></b><i>options</i><b>]</b></pre> <p>Because the MariaDB server, <b>mariadbd</b>, needs to access the data directory when it runs later, you should either run <b>mariadb-install-db</b> from the same account that will be used for running <b>mariadbd</b> or run it as root and use the <b>--user</b> option to indicate the user name that <b>mariadbd</b> will run as. It might be necessary to specify other options such as <b>--basedir</b> or <b>--datadir</b> if <b>mariadb-install-db</b> does not use the correct locations for the installation directory or data directory. For example:</p>
 <pre>shell&gt; <b>bin/mariadb-install-db --user=mysql \</b>
         <b>--basedir=/opt/mysql/mysql \</b>
         <b>--datadir=/opt/mysql/mysql/data</b></pre> <p><b>mariadb-install-db</b> needs to invoke <b>mariadbd</b> with the <b>--bootstrap</b> and <b>--skip-grant-tables</b> options (see Section 2.3.2, “Typical configure Options”). If MariaDB was configured with the <b>--disable-grant-options</b> option, <b>--bootstrap</b> and <b>--skip-grant-tables</b> will be disabled. To handle this, set the mariadbd_BOOTSTRAP environment variable to the full path name of a server that has all options enabled. <b>mariadb-install-db</b> will use that server.</p>
<p><b>mariadb-install-db</b> supports the following options, which can be specified on the command line or in the [mariadb-install-db] and (if they are common to <b>mariadbd</b>) [mariadbd] option file groups.</p>

<p>•<b>--basedir=</b><b></b><i>path</i></p><p>The path to the MariaDB installation directory.</p> 
<p>•<b>--builddir=</b><i>path</i></p><p>If using <b>--srcdir</b> with out-of-directory builds, you will need to set this to the location of the build directory where built files reside..</p> 
<p>•<b>--cross-bootstrap</b></p><p>For internal use. Used when building the MariaDB system tables on a different host than the target..</p> 
<p>•<b>--datadir=</b><b></b><i>path</i>, <b>--ldata=</b><b></b><i>path</i></p><p>The path to the MariaDB data directory.</p> 
<p>•<b>--defaults-extra-file=</b><b></b><i>filename</i></p><p>Set <b></b><i>filename</i> as the file to read default options from after the global defaults files has been read. Must be given as first option.</p> 
<p>•<b>--defaults-file=</b><b></b><i>filename</i></p><p>Set <b></b><i>filename</i> as the file to read default options from, override global defaults files. Must be given as first option.</p> 
<p>•<b>--defaults-group-suffix=</b><b></b><i>name</i></p><p>In addition to the given groups, also read groups with this suffix.</p> 
<p>•<b>--force</b></p><p>Cause <b>mariadb-install-db</b> to run even if DNS does not work. In that case, grant table entries that normally use host names will use IP addresses.</p> 
<p>•<b>--help</b></p><p>Display a help message and exit.</p> 
<p>•<b>--no-defaults</b></p><p>Do not read default options from any option file. This must be given as the first argument.</p> 
<p>•<b>--print-defaults</b></p><p>Print the program argument list and exit. This must be given as the first argument.</p> 
<p>•<b>--rpm</b></p><p>For internal use. This option is used by RPM files during the MariaDB installation process.</p> 
<p>•<b>--skip-name-resolve</b></p><p>Use IP addresses rather than host names when creating grant table entries. This option can be useful if your DNS does not work.</p> 
<p>•<b>--srcdir=</b><b></b><i>path</i></p><p>For internal use. The directory under which <b>mariadb-install-db</b> looks for support files such as the error message file and the file for populating the help tables.4.</p> 
<p>•<b>--user=</b><b></b><i>user_name</i></p><p>The login user name to use for running <b>mariadbd</b>. Files and directories created by <b>mariadbd</b> will be owned by this user. You must be root to use this option. By default, <b>mariadbd</b> runs using your current login name and files and directories that it creates will be owned by you.</p> 
<p>•<b>--extra-file=</b><b></b><i>file_path</i></p><p>Add user defined SQL file, to be executed following regular database initialization.</p> 
<p>•<b>--verbose</b></p><p>Verbose mode. Print more information about what the program does.</p> 
<p>•<b>--windows</b></p><p>For internal use. This option is used for creating Windows distributions.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
