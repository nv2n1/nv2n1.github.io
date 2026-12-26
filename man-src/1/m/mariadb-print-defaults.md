---
title: "mariadb-print-defaults(1)"
name: "mariadb-print-defaults"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-print-defaults/"
description: "my_print_defaults – display options from option files"
---

<p>my_print_defaults – display options from option files</p> <h2>SYNOPSIS</h2>
<pre><code>my_print_defaults [options]
    option_group ...</code></pre><h2>DESCRIPTION</h2>
<p><b>my_print_defaults</b> displays the options that are present in option groups of option files. The output indicates what options will be used by programs that read the specified option groups. For example, the <b>mariadb-check</b> program reads the [mariadb-check] and [client] option groups. To see what options are present in those groups in the standard option files, invoke <b>my_print_defaults</b> like this:</p>
 <pre>shell&gt; <b>my_print_defaults mariadb-check client</b>
--user=myusername
--password=secret
--host=localhost</pre> <p>The output consists of options, one per line, in the form that they would be specified on the command line.</p>
<p><b>my_print_defaults</b> supports the following options.</p>

<p>•<b>--help</b>, <b>-?</b></p><p>Display a help message and exit.</p> 
<p>•<b></b> <b></b><b>--defaults-file=</b><b></b><i>file_name</i>, <b>-c </b><b></b><i>file_name</i></p><p>Read only the given option file. If no extension is given, default extension(.ini or .cnf) will be used. If <b>--defaults-file</b> is the first option, then read this file only, do not read global or per-user config files; should be the first option.</p> 
<p>•<b>--debug=</b><b></b><i>debug_options</i>, <b>-# </b><b></b><i>debug_options</i></p><p>Write a debugging log. A typical <i>debug_options</i> string is 'd:t:o,<i>file_name</i>'. The default is 'd:t:o,/tmp/my_print_defaults.trace'.</p> 
<p>•<b>--defaults-extra-file=</b><b></b><i>file_name</i>, <b>-e </b><b></b><i>file_name</i></p><p>Read this option file after the global option file but (on Unix) before the user option file. Should be the first option.</p> 
<p>•<b>--defaults-group-suffix=</b><b></b><i>suffix</i>, <b>-g </b><b></b><i>suffix</i></p><p>In addition to the groups named on the command line, read groups that have the given suffix.</p> 
<p>•<b>--mariadbd</b></p><p>Read the same set of groups that the mariadbd binary does.</p> 
<p>• <b>--mariadbd</b></p><p>Read the same set of groups that the mariadbd binary does.</p> 
<p>•<b>--no-defaults</b>, <b>-n</b></p><p>Return an empty string (useful for scripts).</p> 
<p>•<b>--verbose</b>, <b>-v</b></p><p>Verbose mode. Print more information about what the program does.</p> 
<p>•<b>--version</b>, <b>-V</b></p><p>Display version information and exit.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
