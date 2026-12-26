---
title: "mariadb-perror(1)"
name: "mariadb-perror"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-perror/"
description: "perror – explain error codes"
---

<p>perror – explain error codes</p> <h2>SYNOPSIS</h2>
<pre><code>perror [options]
    errorcode ...</code></pre><h2>DESCRIPTION</h2>
<p>For most system errors, MariaDB displays, in addition to an internal text message, the system error code in one of the following styles:</p>
 <pre>message ... (errno: #)
message ... (Errcode: #)</pre> <p>You can find out what the error code means by examining the documentation for your system or by using the <b>perror</b> utility.</p>
<p><b>perror</b> prints a description for a system error code or for a storage engine (table handler) error code.</p>
<p>Invoke <b>perror</b> like this:</p>
 <pre>shell&gt; <b>perror [</b><b></b><i>options</i><b>] </b><b></b><i>errorcode</i><b> ...</b></pre> <p>Example:</p>
 <pre>shell&gt; <b>perror 13 64</b>
OS error code  13:  Permission denied
OS error code  64:  Machine is not on the network</pre> <p>Note that the meaning of system error messages may be dependent on your operating system. A given error code may mean different things on different operating systems.</p>
<p><b>perror</b> supports the following options.</p>

<p>•<b>--help</b>, <b>--info</b>, <b>-I</b>, <b>-?</b></p><p>Display a help message and exit.</p> 
<p>•<b>--silent</b>, <b>-s</b></p><p>Silent mode. Print only the error message.</p> 
<p>•<b>--verbose</b>, <b>-v</b></p><p>Verbose mode. Print error code and message. This is the default behavior.</p> 
<p>•<b>--version</b>, <b>-V</b></p><p>Display version information and exit.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
