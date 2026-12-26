---
title: "mariadb-setpermission(1)"
name: "mariadb-setpermission"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-setpermission/"
description: "mariadb-setpermission – interactively set permissions in grant tables (mariadb-setpermission is now a symlink to mariadb-setpermission)"
---

<p>mariadb-setpermission – interactively set permissions in grant tables (mariadb-setpermission is now a symlink to mariadb-setpermission)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-setpermission [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mariadb-setpermission</b> is a Perl script that was originally written and contributed by Luuk de Boer. It interactively sets permissions in the MariaDB grant tables. <b>mariadb-setpermission</b> is written in Perl and requires that the DBI and DBD::MariaDB Perl modules be installed.</p>
<p>Invoke <b>mariadb-setpermission</b> like this:</p>
 <pre>shell&gt; <b>mariadb-setpermission [</b><b></b><i>options</i><b>]</b></pre> <p><i>options</i> should be either <b>--help</b> to display the help message, or options that indicate how to connect to the MariaDB server. The account used when you connect determines which permissions you have when attempting to modify existing permissions in the grant tables.</p>
<p><b>mariadb-setpermission</b> also reads options from the [client] and [perl] groups in the .my.cnf file in your home directory, if the file exists.</p>
<p><b>mariadb-setpermission</b> supports the following options:</p>

<p>•<b>--help</b></p><p>Display a help message and exit.</p> 
<p>•<b>--host=</b><b></b><i>host_name</i></p><p>Connect to the MariaDB server on the given host.</p> 
<p>•<b>--password=</b><b></b><i>password</i></p><p>The password to use when connecting to the server. Note that the password value is not optional for this option, unlike for other MariaDB programs.</p>
<p>Specifying a password on the command line should be considered insecure. You can use an option file to avoid giving the password on the command line.</p> 
<p>•<b>--port=</b><b></b><i>port_num</i></p><p>The TCP/IP port number to use for the connection.</p> 
<p>•<b>--socket=</b><b></b><i>path</i></p><p>For connections to localhost, the Unix socket file to use.</p> 
<p>•<b>--user=</b><b></b><i>user_name</i></p><p>The MariaDB user name to use when connecting to the server.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
