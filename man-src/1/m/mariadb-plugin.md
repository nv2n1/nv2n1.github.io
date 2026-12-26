---
title: "mariadb-plugin(1)"
name: "mariadb-plugin"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb-plugin/"
description: "mariadb-plugin – configure MariaDB server plugins (mariadb-plugin is now a symlink to mariadb-plugin)"
---

<p>mariadb-plugin – configure MariaDB server plugins (mariadb-plugin is now a symlink to mariadb-plugin)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-plugin [options]
    plugin {ENABLE|DISABLE}</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mariadb-plugin</b> utility enables MariaDB administrators to manage which plugins a MariaDB server loads. It provides an alternative to manually specifying the <b>--plugin-load</b> option at server startup or using the INSTALL PLUGIN and UNINSTALL PLUGIN statements at runtime.</p>
<p>Depending on whether <b>mariadb-plugin</b> is invoked to enable or disable plugins, it inserts or deletes rows in the mysql.plugin table that serves as a plugin registry. (To perform this operation, <b>mariadb-plugin</b> invokes the MariaDB server in bootstrap mode. This means that the server must not already be running.) For normal server startups, the server loads and enables plugins listed in mysql.plugin automatically. For additional control over plugin activation, use <b>--</b><b></b><i>plugin_name</i> options named for specific plugins.</p>
<p>Each invocation of <b>mariadb-plugin</b> reads a configuration file to determine how to configure the plugins contained in a single plugin library object file. To invoke <b>mariadb-plugin</b>, use this syntax:</p>
 <pre>mariadb-plugin [<i>options</i>] <i>plugin</i> {ENABLE|DISABLE}</pre> <p><i>plugin</i> is the name of the plugin to configure. ENABLE or DISABLE (not case sensitive) specify whether to enable or disable components of the plugin library named in the configuration file. The order of the <i>plugin</i> and ENABLE or DISABLE arguments does not matter.</p>
<p>For example, to configure components of a plugin library file named myplugins.so on Linux or myplugins.dll on Windows, specify a <i>plugin</i> value of myplugins. Suppose that this plugin library contains three plugins, plugin1, plugin2, and plugin3, all of which should be configured under <b>mariadb-plugin</b> control. By convention, configuration files have a suffix of .ini and the same basename as the plugin library, so the default configuration file name for this plugin library is myplugins.ini. The configuration file contents look like this:</p>
 <pre>myplugins
plugin1
plugin2
plugin3</pre> <p>The first line in the myplugins.ini file is the name of the library object file, without any extension such as .so or .dll. The remaining lines are the names of the components to be enabled or disabled. Each value in the file should be on a separate line. Lines on which the first character is '#' are taken as comments and ignored.</p>
<p>To enable the plugins listed in the configuration file, invoke <b>mariadb-plugin</b> this way:</p>
 <pre>shell&gt; <b>mariadb-plugin myplugins ENABLE</b></pre> <p>To disable the plugins, use DISABLE rather than ENABLE.</p>
<p>An error occurs if <b>mariadb-plugin</b> cannot find the configuration file or plugin library file, or if <b>mariadb-plugin</b> cannot start the MariaDB server.</p>
<p><b>mariadb-plugin</b> supports the following options, which can be specified on the command line or in the [mariadbd] group of any option file. For options specified in a [mariadbd] group, <b>mariadb-plugin</b> recognizes the <b>--basedir</b>, <b>--datadir</b>, and <b>--plugin-dir</b> options and ignores others.</p>
<p>mariadb-plugin Options</p>

<p>•<b>--help</b>, <b>-?</b></p><p>Display a help message and exit.</p> 
<p>•<b>--basedir=</b><b></b><i>path</i>, <b>-b </b><b></b><i>path</i></p><p>The server base directory.</p> 
<p>•<b>--datadir=</b><b></b><i>path</i>, <b>-d </b><b></b><i>path</i></p><p>The server data directory.</p> 
<p>•<b>--my-print-defaults=</b><b></b><i>path</i>, <b>-b </b><b></b><i>path</i></p><p>The path to the <b>my_print_defaults</b> program.</p> 
<p>•<b>--mariadbd=</b><b></b><i>path</i>, <b>-b </b><b></b><i>path</i></p><p>The path to the <b>mariadbd</b> server.</p> 
<p>•<b>--no-defaults</b>, <b>-p</b></p><p>Do not read values from the configuration file. This option enables an administrator to skip reading defaults from the configuration file.</p>
<p>With <b>mariadb-plugin</b>, this option need not be given first on the command line, unlike most other MariaDB programs that support <b>--no-defaults</b>.</p> 
<p>•<b>--plugin-dir=</b><b></b><i>path</i>, <b>-p </b><b></b><i>path</i></p><p>The server plugin directory.</p> 
<p>•<b>--plugin-ini=</b><b></b><i>file_name</i>, <b>-i </b><b></b><i>file_name</i></p><p>The <b>mariadb-plugin</b> configuration file. Relative path names are interpreted relative to the current directory. If this option is not given, the default is <i>plugin</i>.ini in the plugin directory, where <i>plugin</i> is the <i>plugin</i> argument on the command line.</p> 
<p>•<b>--print-defaults</b>, <b>-P</b></p><p>Display the default values from the configuration file. This option causes <b>mariadb-plugin</b> to print the defaults for <b>--basedir</b>, <b>--datadir</b>, and <b>--plugin-dir</b> if they are found in the configuration file. If no value for a variable is found, nothing is shown.</p>
<p>With <b>mariadb-plugin</b>, this option need not be given first on the command line, unlike most other MariaDB programs that support <b>--print-defaults</b>.</p> 
<p>•<b>--verbose</b>, <b>-v</b></p><p>Verbose mode. Print more information about what the program does. This option can be used multiple times to increase the amount of information.</p> 
<p>•<b>--version</b>, <b>-V</b></p><p>Display version information and exit.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1997, 2013, Oracle and/or its affiliates. All rights reserved., 2013-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
