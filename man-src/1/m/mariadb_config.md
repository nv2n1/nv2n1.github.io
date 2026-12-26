---
title: "mariadb_config(1)"
name: "mariadb_config"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadb_config/"
description: "mariadb-dump – get compile options for compiling clients"
---

<p>mariadb-dump – get compile options for compiling clients</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-dump options</code></pre><h2>DESCRIPTION</h2>
<p><b>mariadb-dump</b> provides you with useful information for compiling your MariaDB client and connecting it to MariaDB.</p>
<p><b>mariadb-dump</b> supports the following options.</p>

<p>•<b>--cflags</b></p><p>Compiler flags to find include files and critical compiler flags and defines used when compiling the libmysqlclient library. The options returned are tied to the specific compiler that was used when the library was created and might clash with the settings for your own compiler. Use <b>--include</b> for more portable options that contain only include paths.</p> 
<p>•<b>--include</b></p><p>Compiler options to find MariaDB include files.</p> 
<p>•<b>--libmysqld-libs</b>, <b>--embedded</b></p><p>Libraries and options required to link with the MariaDB embedded server.</p> 
<p>•<b>--libs</b></p><p>Libraries and options required to link with the MariaDB client library.</p> 
<p>•<b>--libs_r</b></p><p>Libraries and options required to link with the thread-safe MariaDB client library.</p> 
<p>•<b>--plugindir</b></p><p>The default plugin directory path name, defined when configuring MariaDB.</p> 
<p>•<b>--port</b></p><p>The default TCP/IP port number, defined when configuring MariaDB.</p> 
<p>•<b>--socket</b></p><p>The default Unix socket file, defined when configuring MariaDB.</p> 
<p>•<b>--variable=VAR</b></p><p>Path to MariaDB include, library and plugin directories. <b>VAR</b> is one of `pkgincludedir`, `pkglibdir` and `plugindir`, respectively.</p> 
<p>•<b>--version</b></p><p>Version number for the MariaDB distribution.</p> <p>If you invoke <b>mariadb-dump</b> with no options, it displays a list of all options that it supports, and their values:</p>
 <pre>shell&gt; <b>mariadb-dump</b>
Usage: /usr/local/mysql/bin/mariadb-dump [options]
Options:
  --cflags         [-I/usr/local/mysql/include/mysql -mcpu=pentiumpro]
  --include        [-I/usr/local/mysql/include/mysql]
  --libs           [-L/usr/local/mysql/lib/mysql -lmysqlclient -lz
                    -lcrypt -lnsl -lm -L/usr/lib -lssl -lcrypto]
  --libs_r         [-L/usr/local/mysql/lib/mysql -lmysqlclient_r
                    -lpthread -lz -lcrypt -lnsl -lm -lpthread]
  --socket         [/tmp/mysql.sock]
  --port           [3306]
  --version        [4.0.16]
  --libmysqld-libs [-L/usr/local/mysql/lib/mysql -lmysqld -lpthread -lz
                    -lcrypt -lnsl -lm -lpthread -lrt]</pre> <p>You can use <b>mariadb-dump</b> within a command line to include the value that it displays for a particular option. For example, to compile a MariaDB client program, use <b>mariadb-dump</b> as follows:</p>
 <pre>shell&gt; <b>CFG=/usr/local/mysql/bin/mariadb-dump</b>
shell&gt; <b>sh -c &quot;gcc -o progname `$CFG --include` progname.c `$CFG --libs`&quot;</b></pre> <p>When you use <b>mariadb-dump</b> this way, be sure to invoke it within backtick (“`”) characters. That tells the shell to execute it and substitute its output into the surrounding command.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
