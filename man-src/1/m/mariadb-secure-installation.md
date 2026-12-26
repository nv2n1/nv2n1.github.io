---
title: "mariadb-secure-installation(1)"
name: "mariadb-secure-installation"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-secure-installation/"
description: "mariadb-secure-installation – improve MariaDB installation security (mariadb-secure-installation is now a symlink to mariadb-secure-installation)"
---

<p>mariadb-secure-installation – improve MariaDB installation security (mariadb-secure-installation is now a symlink to mariadb-secure-installation)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-secure-installation</code></pre><h2>DESCRIPTION</h2>
<p>This program enables you to improve the security of your MariaDB installation in the following ways:</p>

<p>•You can set a password for root accounts.</p>

<p>•You can remove root accounts that are accessible from outside the local host.</p>

<p>•You can remove anonymous-user accounts.</p>

<p>•You can remove the test database, which by default can be accessed by anonymous users.</p>
<p><b>mariadb-secure-installation</b> can be invoked without arguments:</p>
 <pre>shell&gt; <b>mariadb-secure-installation</b></pre> <p>The script will prompt you to determine which actions to perform.</p>
<p><b>mariadb-secure-installation</b> accepts some options:</p>

<p>•<b>--basedir=</b><b></b><i>dir_name</i></p><p>Base directory.</p> 
<p>•<b>--defaults-extra-file=</b><b></b><i>file_name</i></p><p>Additional option file.</p> 
<p>•<b>--defaults-file=</b><b></b><i>file_name</i></p><p>Option file.</p> 
<p>•<b>--no-defaults</b></p><p>Don't read any defaults file.</p> <p>Other unrecognized options will be passed on to the server.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
