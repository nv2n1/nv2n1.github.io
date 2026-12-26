---
title: "mariadb-tzinfo-to-sql(1)"
name: "mariadb-tzinfo-to-sql"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-tzinfo-to-sql/"
description: "mariadb-tzinfo-to-sql – load the time zone tables (mariadb-tzinfo-to-sql is now a symlink to mariadb-tzinfo-to-sql)"
---

<p>mariadb-tzinfo-to-sql – load the time zone tables (mariadb-tzinfo-to-sql is now a symlink to mariadb-tzinfo-to-sql)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-tzinfo-to-sql arguments</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mariadb-tzinfo-to-sql</b> program loads the time zone tables in the mysql database. It is used on systems that have a zoneinfo database (the set of files describing time zones). Examples of such systems are Linux, FreeBSD, Solaris, and Mac OS X. One likely location for these files is the /usr/share/zoneinfo directory (/usr/share/lib/zoneinfo on Solaris).</p>
<p><b>mariadb-tzinfo-to-sql</b> can be invoked several ways:</p>
 <pre>shell&gt; <b>mariadb-tzinfo-to-sql </b><b></b><i>tz_dir</i>
shell&gt; <b>mariadb-tzinfo-to-sql </b><b></b><i>tz_file tz_name</i>
shell&gt; <b>mariadb-tzinfo-to-sql --leap </b><b></b><i>tz_file</i>
shell&gt; <b>mariadb-tzinfo-to-sql --skip-write-binlog </b><b></b><i>tz_dir</i></pre> <p>For the first invocation syntax, pass the zoneinfo directory path name to <b>mariadb-tzinfo-to-sql</b> and send the output into the <b>mariadb</b> program. For example:</p>
 <pre>shell&gt; <b>mariadb-tzinfo-to-sql /usr/share/zoneinfo | mariadb -u root mysql</b></pre> <p><b>mariadb-tzinfo-to-sql</b> reads your system's time zone files and generates SQL statements from them. <b>mariadb</b> processes those statements to load the time zone tables.</p>
<p>The second syntax causes <b>mariadb-tzinfo-to-sql</b> to load a single time zone file <i>tz_file</i> that corresponds to a time zone name <i>tz_name</i>:</p>
 <pre>shell&gt; <b>mariadb-tzinfo-to-sql </b><b></b><i>tz_file</i><b> </b><b></b><i>tz_name</i><b> | mariadb -u root mysql</b></pre> <p>If your time zone needs to account for leap seconds, invoke <b>mariadb-tzinfo-to-sql</b> using the third syntax, which initializes the leap second information. <i>tz_file</i> is the name of your time zone file:</p>
 <pre>shell&gt; <b>mariadb-tzinfo-to-sql --leap </b><b></b><i>tz_file</i><b> | mariadb -u root mysql</b></pre> <p>Using the --skip-write-binlog option prevents writing of changes to the binary log or to other Galera cluster members. This can be used with any form of running <b>mariadb-tzinfo-to-sql</b>.</p>
<p>After running <b>mariadb-tzinfo-to-sql</b>, it is best to restart the server so that it does not continue to use any previously cached time zone data.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
