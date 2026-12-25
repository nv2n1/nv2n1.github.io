---

title: "resolve_stack_dump(1)"
name: "resolve_stack_dump"
section: "1"
letter: "r"
url: "/docs/linux/man/1-resolve_stack_dump/"
description: "resolve_stack_dump – resolve numeric stack trace dump to symbols"
---

<p>resolve_stack_dump – resolve numeric stack trace dump to symbols</p> <h2>SYNOPSIS</h2>
<pre><code>resolve_stack_dump [options]
    symbols_file
    [numeric_dump_file]</code></pre><h2>DESCRIPTION</h2>
<p><b>resolve_stack_dump</b> resolves a numeric stack dump to symbols.</p>
<p>Invoke <b>resolve_stack_dump</b> like this:</p>
 <pre>shell&gt; <b>resolve_stack_dump [</b><b></b><i>options</i><b>] </b><b></b><i>symbols_file</i><b> [</b><b></b><i>numeric_dump_file</i><b>]</b></pre> <p>The symbols file should include the output from the <b>nm --numeric-sort mariadbd</b> command. The numeric dump file should contain a numeric stack track from <b>mariadbd</b>. If no numeric dump file is named on the command line, the stack trace is read from the standard input.</p>
<p><b>resolve_stack_dump</b> supports the following options.</p>

<p>•<b>--help</b>, <b>-h</b></p><p>Display a help message and exit.</p> 
<p>•<b>--numeric-dump-file=</b><b></b><i>file_name</i>, <b>-n </b><b></b><i>file_name</i></p><p>Read the stack trace from the given file.</p> 
<p>•<b>--symbols-file=</b><b></b><i>file_name</i>, <b>-s </b><b></b><i>file_name</i></p><p>Use the given symbols file.</p> 
<p>•<b>--version</b>, <b>-V</b></p><p>Display version information and exit.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
