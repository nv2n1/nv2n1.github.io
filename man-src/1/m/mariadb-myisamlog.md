---
title: "mariadb-myisamlog(1)"
name: "mariadb-myisamlog"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-myisamlog/"
description: "myisamlog – display MyISAM log file contents"
---

<p>myisamlog – display MyISAM log file contents</p> <h2>SYNOPSIS</h2>
<pre><code>myisamlog [options] [log_file [tbl_name] ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>myisamlog</b> processes the contents of a MyISAM log file.</p>
<p>Invoke <b>myisamlog</b> like this:</p>
 <pre>shell&gt; <b>myisamlog [</b><b></b><i>options</i><b>] [</b><b></b><i>log_file</i><b> [</b><b></b><i>tbl_name</i><b>] ...]</b>
shell&gt; <b>isamlog [</b><b></b><i>options</i><b>] [</b><b></b><i>log_file</i><b> [</b><b></b><i>tbl_name</i><b>] ...]</b></pre> <p>The default operation is update (<b>-u</b>). If a recovery is done (<b>-r</b>), all writes and possibly updates and deletes are done and errors are only counted. The default log file name is myisam.log for <b>myisamlog</b> and isam.log for <b>isamlog</b> if no <i>log_file</i> argument is given. If tables are named on the command line, only those tables are updated.</p>
<p><b>myisamlog</b> supports the following options:</p>

<p>•<b>-?</b>, <b>-I</b></p><p>Display a help message and exit.</p> 
<p>•<b>-c </b><b></b><i>N</i></p><p>Execute only <i>N</i> commands.</p> 
<p>•<b>-f </b><b></b><i>N</i></p><p>Specify the maximum number of open files.</p> 
<p>•<b>-i</b></p><p>Display extra information before exiting.</p> 
<p>•<b>-o </b><b></b><i>offset</i></p><p>Specify the starting offset.</p> 
<p>•<b>-p </b><b></b><i>N</i></p><p>Remove <i>N</i> components from path.</p> 
<p>•<b>-r</b></p><p>Perform a recovery operation.</p> 
<p>•<b>-R </b><b></b><i>record_pos_file record_pos</i></p><p>Specify record position file and record position.</p> 
<p>•<b>-u</b></p><p>Perform an update operation.</p> 
<p>•<b>-v</b></p><p>Verbose mode. Print more output about what the program does. This option can be given multiple times to produce more and more output.</p> 
<p>•<b>-w </b><b></b><i>write_file</i></p><p>Specify the write file.</p> 
<p>•<b>-V</b></p><p>Display version information.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
