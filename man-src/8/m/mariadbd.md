---
title: "mariadbd(8)"
name: "mariadbd"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mariadbd/"
description: "mariadbd – the MariaDB server (mariadbd is now a symlink to mariadbd)"
---

<p>mariadbd – the MariaDB server (mariadbd is now a symlink to mariadbd)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadbd [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mariadbd</b>, also known as MariaDB Server, is the main program that does most of the work in a MariaDB installation. MariaDB Server manages access to the MariaDB data directory that contains databases and tables. The data directory is also the default location for other information such as log files and status files.</p>
<p>When MariaDB server starts, it listens for network connections from client programs and manages access to databases on behalf of those clients.</p>
<p>The <b>mariadbd</b> program has many options that can be specified at startup. For a complete list of options, run this command:</p>
 <pre>shell&gt; <b>mariadbd --verbose --help</b></pre> <p>MariaDB Server also has a set of system variables that affect its operation as it runs. System variables can be set at server startup, and many of them can be changed at runtime to effect dynamic server reconfiguration. MariaDB Server also has a set of status variables that provide information about its operation. You can monitor these status variables to access runtime performance characteristics.</p>
<p>For a full description of MariaDB Server command options, system variables, and status variables, see the MariaDB Documentation.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
