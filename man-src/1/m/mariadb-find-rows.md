---
title: "mariadb-find-rows(1)"
name: "mariadb-find-rows"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-find-rows/"
description: "mariadb-find-rows – extract SQL statements from files (mariadb-find-rows is now a symlink to mariadb-find-rows)"
---

<p>mariadb-find-rows – extract SQL statements from files (mariadb-find-rows is now a symlink to mariadb-find-rows)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-find-rows [options]
    [file_name ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mariadb-find-rows</b> reads files containing SQL statements and extracts statements that match a given regular expression or that contain USE <i>db_name</i> or SET statements. The utility was written for use with update log files (as used prior to MySQL 5.0) and as such expects statements to be terminated with semicolon (;) characters. It may be useful with other files that contain SQL statements as long as statements are terminated with semicolons.</p>
<p>Invoke <b>mariadb-find-rows</b> like this:</p>
 <pre>shell&gt; <b>mariadb-find-rows [</b><b></b><i>options</i><b>] [</b><b></b><i>file_name</i><b> ...]</b></pre> <p>Each <i>file_name</i> argument should be the name of file containing SQL statements. If no file names are given, <b>mariadb-find-rows</b> reads the standard input.</p>
<p>Examples:</p>
 <pre>mariadb-find-rows --regexp=problem_table --rows=20 &lt; update.log
mariadb-find-rows --regexp=problem_table  update-log.1 update-log.2</pre> <p><b>mariadb-find-rows</b> supports the following options:</p>

<p>•<b>--help</b>, <b>--Information</b></p><p>Display a help message and exit.</p> 
<p>•<b>--regexp=</b><b></b><i>pattern</i></p><p>Display queries that match the pattern.</p> 
<p>•<b>--rows=</b><b></b><i>N</i></p><p>Quit after displaying <i>N</i> queries.</p> 
<p>•<b>--skip-use-db</b></p><p>Do not include USE <i>db_name</i> statements in the output.</p> 
<p>•<b>--start_row=</b><b></b><i>N</i></p><p>Start output from this row.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
