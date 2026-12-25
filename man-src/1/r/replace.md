---

title: "replace(1)"
name: "replace"
section: "1"
letter: "r"
url: "/docs/linux/man/1-replace/"
description: "replace – a string-replacement utility"
---

<p>replace – a string-replacement utility</p> <h2>SYNOPSIS</h2>
<pre><code>replace arguments</code></pre><h2>DESCRIPTION</h2>
<p>The <b>replace</b> utility program changes strings in place in files or on the standard input.</p>
<p>Invoke <b>replace</b> in one of the following ways:</p>
 <pre>shell&gt; <b>replace </b><b></b><i>from</i><b> </b><b></b><i>to</i><b> [</b><b></b><i>from</i><b> </b><b></b><i>to</i><b>] ... -- </b><b></b><i>file_name</i><b> [</b><b></b><i>file_name</i><b>] ...</b>
shell&gt; <b>replace </b><b></b><i>from</i><b> </b><b></b><i>to</i><b> [</b><b></b><i>from</i><b> </b><b></b><i>to</i><b>] ... &lt; </b><b></b><i>file_name</i></pre> <p><i>from</i> represents a string to look for and <i>to</i> represents its replacement. There can be one or more pairs of strings.</p>
<p>Use the <b>--</b> option to indicate where the string-replacement list ends and the file names begin. In this case, any file named on the command line is modified in place, so you may want to make a copy of the original before converting it. <i>replace</i> prints a message indicating which of the input files it actually modifies.</p>
<p>If the <b>--</b> option is not given, <b>replace</b> reads the standard input and writes to the standard output.</p>
<p><b>replace</b> uses a finite state machine to match longer strings first. It can be used to swap strings. For example, the following command swaps a and b in the given files, file1 and file2:</p>
 <pre>shell&gt; <b>replace a b b a -- file1 file2 ...</b></pre> <p>The <b>replace</b> program is used by <b>msql2mysql</b>. See <b><a href="/docs/linux/man/1-msql2mysql/">msql2mysql</a></b>(1).</p>
<p><b>replace</b> supports the following options.</p>

<p>•<b>-?</b>, <b>-I</b></p><p>Display a help message and exit.</p> 
<p>•<b>-#</b><b></b><i>debug_options</i></p><p>Enable debugging.</p> 
<p>•<b>-s</b></p><p>Silent mode. Print less information what the program does.</p> 
<p>•<b>-v</b></p><p>Verbose mode. Print more information about what the program does.</p> 
<p>•<b>-V</b></p><p>Display version information and exit.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
