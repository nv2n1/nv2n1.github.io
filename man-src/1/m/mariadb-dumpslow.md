---
title: "mariadb-dumpslow(1)"
name: "mariadb-dumpslow"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-dumpslow/"
description: "mariadb-dumpslow – Summarize slow query log files (mariadb-dumpslow is now a symlink to mariadb-dumpslow)"
---

<p>mariadb-dumpslow – Summarize slow query log files (mariadb-dumpslow is now a symlink to mariadb-dumpslow)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-dumpslow [options]
    [log_file ...]</code></pre><h2>DESCRIPTION</h2>
<p>The MariaDB slow query log contains information about queries that take a long time to execute. <b>mariadb-dumpslow</b> parses MariaDB slow query log files and prints a summary of their contents.</p>
<p>Normally, <b>mariadb-dumpslow</b> groups queries that are similar except for the particular values of number and string data values. It “abstracts” these values to N and 'S' when displaying summary output. The <b>-a</b> and <b>-n</b> options can be used to modify value abstracting behavior.</p>
<p>Invoke <b>mariadb-dumpslow</b> like this:</p>
 <pre>shell&gt; <b>mariadb-dumpslow [</b><b></b><i>options</i><b>] [</b><b></b><i>log_file</i><b> ...]</b></pre> <p><b>mariadb-dumpslow</b> supports the following options.</p>

<p>•<b>--help</b></p><p>Display a help message and exit.</p> 
<p>•<b>-a</b></p><p>Do not abstract all numbers to N and strings to 'S'.</p> 
<p>•<b>--debug</b>, <b>-d</b></p><p>Run in debug mode.</p> 
<p>•<b>-g </b><b></b><i>pattern</i></p><p>Consider only queries that match the (<b>grep</b>-style) pattern.</p> 
<p>•<b>-h </b><b></b><i>host_name</i></p><p>Host name of MariaDB server for *-slow.log file name. The value can contain a wildcard. The default is * (match all).</p> 
<p>•<b>-i </b><b></b><i>name</i></p><p>Name of server instance (if using <b>mariadb.server</b> startup script).</p> 
<p>•<b>-l</b></p><p>Do not subtract lock time from total time.</p> 
<p>•<b>-n </b><b></b><i>N</i></p><p>Abstract numbers with at least <i>N</i> digits within names.</p> 
<p>•<b>-r</b></p><p>Reverse the sort order.</p> 
<p>•<b>-s </b><b></b><i>sort_type</i></p><p>How to sort the output. The value of <i>sort_type</i> should be chosen from the following list:</p>

<p>•t, aa: Sort by rows affected or average rows affected</p>

<p>•l, ae: Sort by rows examined or aggregate rows examined</p>

<p>•l, at: Sort by query time or average query time</p>

<p>•l, al: Sort by lock time or average lock time</p>

<p>•s, as: Sort by rows sent or average rows sent</p>

<p>•c: Sort by count</p> 
<p>•<b>-t </b><b></b><i>N</i></p><p>Display only the first <i>N</i> queries in the output.</p> 
<p>•<b>--verbose</b>, <b>-v</b></p><p>Verbose mode. Print more information about what the program does.</p> <p>Example of usage:</p>
 <pre>shell&gt; <b>mariadb-dumpslow</b>
Reading mariadb slow query log from /usr/local/mysql/data/mysqld51-apple-slow.log
Count: 1  Time=4.32s (4s)  Lock=0.00s (0s)  Rows=0.0 (0), root[root]@localhost
 insert into t2 select * from t1
Count: 3  Time=2.53s (7s)  Lock=0.00s (0s)  Rows=0.0 (0), root[root]@localhost
 insert into t2 select * from t1 limit N
Count: 3  Time=2.13s (6s)  Lock=0.00s (0s)  Rows=0.0 (0), root[root]@localhost
 insert into t1 select * from t1</pre> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
