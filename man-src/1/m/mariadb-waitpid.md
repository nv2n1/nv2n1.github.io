---
title: "mariadb-waitpid(1)"
name: "mariadb-waitpid"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-waitpid/"
description: "mariadb-waitpid – kill process and wait for its termination (mariadb-waitpid is now a symlink to mariadb-waitpid)"
---

<p>mariadb-waitpid – kill process and wait for its termination (mariadb-waitpid is now a symlink to mariadb-waitpid)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-waitpid [options]
    pid wait_time</code></pre><h2>DESCRIPTION</h2>
<p><b>mariadb-waitpid</b> signals a process to terminate and waits for the process to exit. It uses the kill() system call and Unix signals, so it runs on Unix and Unix-like systems.</p>
<p>Invoke <b>mariadb-waitpid</b> like this:</p>
 <pre>shell&gt; <b>mariadb-waitpid [</b><b></b><i>options</i><b>] </b><b></b><i>pid</i><b> </b><b></b><i>wait_time</i></pre> <p><b>mariadb-waitpid</b> sends signal 0 to the process identified by <i>pid</i> and waits up to <i>wait_time</i> seconds for the process to terminate. <i>pid</i> and <i>wait_time</i> must be positive integers.</p>
<p>If process termination occurs within the wait time or the process does not exist, <b>mariadb-waitpid</b> returns 0. Otherwise, it returns 1.</p>
<p>If the kill() system call cannot handle signal 0, <b>mariadb-waitpid()</b> uses signal 1 instead.</p>
<p><b>mariadb-waitpid</b> supports the following options:</p>

<p>•<b>--help</b>, <b>-?</b>, <b>-I</b></p><p>Display a help message and exit.</p> 
<p>•<b>--verbose</b>, <b>-v</b></p><p>Verbose mode. Display a warning if signal 0 could not be used and signal 1 is used instead.</p> 
<p>•<b>--version</b>, <b>-V</b></p><p>Display version information and exit.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
