---
title: "mariadbd-safe(1)"
name: "mariadbd-safe"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mariadbd-safe/"
description: "mariadbd-safe – MariaDB server startup script (mariadbd-safe is now a symlink to mariadbd-safe)"
---

<p>mariadbd-safe – MariaDB server startup script (mariadbd-safe is now a symlink to mariadbd-safe)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadbd-safe options</code></pre><h2>DESCRIPTION</h2>
<p><b>mariadbd-safe</b> is the recommended way to start a <b>mariadbd</b> server on Unix. <b>mariadbd-safe</b> adds some safety features such as restarting the server when an error occurs and logging runtime information to an error log file. Descriptions of error logging is given later in this section.</p>
<p><b>mariadbd-safe</b> tries to start an executable named <b>mariadbd</b>. To override the default behavior and specify explicitly the name of the server you want to run, specify a <b>--mariadbd</b> or <b>--mariadbd-version</b> option to <b>mariadbd-safe</b>. You can also use <b>--ledir</b> to indicate the directory where <b>mariadbd-safe</b> should look for the server.</p>
<p>Many of the options to <b>mariadbd-safe</b> are the same as the options to <b>mariadbd</b>.</p>
<p>Options unknown to <b>mariadbd-safe</b> are passed to <b>mariadbd</b> if they are specified on the command line, but ignored if they are specified in the [mariadbd-safe] or [mariadbd_safe] groups of an option file.</p>
<p><b>mariadbd-safe</b> reads all options from the [mariadbd], [server], [mariadbd-safe] and [mariadbd_safe] sections in option files. For example, if you specify a [mariadbd] section like this, <b>mariadbd-safe</b> will find and use the <b>--log-error</b> option:</p>
 <pre>[mariadbd]
log-error=error.log</pre> <p>For backward compatibility, <b>mariadbd-safe</b> also reads [safe_mariadbd] sections, although you should rename such sections to [mariadbd-safe] in current installations.</p>
<p><b>mariadbd-safe</b> supports the options in the following list. It also reads option files and supports the options for processing them.</p>

<p>•<b>--help</b></p><p>Display a help message and exit.</p> 
<p>•<b>--basedir=</b><b></b><i>path</i></p><p>The path to the MariaDB installation directory.</p> 
<p>•<b>--core-file-size=</b><b></b><i>size</i></p><p>The size of the core file that <b>mariadbd</b> should be able to create. The option value is passed to <b>ulimit -c</b>.</p> 
<p>•<b>--crash-script=</b><b></b><i>file</i></p><p>Script to call in the event of mariadbd crashing.</p> 
<p>•<b>--datadir=</b><b></b><i>path</i></p><p>The path to the data directory.</p> 
<p>•<b>--defaults-extra-file=</b><b></b><i>path</i></p><p>The name of an option file to be read in addition to the usual option files. This must be the first option on the command line if it is used. If the file does not exist or is otherwise inaccessible, the server will exit with an error.</p> 
<p>•<b>--defaults-file=</b><b></b><i>file_name</i></p><p>The name of an option file to be read instead of the usual option files. This must be the first option on the command line if it is used.</p> 
<p>•<b>--flush-caches</b></p><p>Flush and purge buffers/caches before starting the server.</p> 
<p>•<b>--ledir=</b><b></b><i>path</i></p><p>If <b>mariadbd-safe</b> cannot find the server, use this option to indicate the path name to the directory where the server is located.</p> 
<p>•<b>--log-error=</b><b></b><i>file_name</i></p><p>Write the error log to the given file.</p> 
<p>•<b>--malloc-lib=</b><b></b><i>lib</i></p><p>Preload shared library lib if available.</p> 
<p>•<b>--mariadbd=</b><b></b><i>prog_name</i></p><p>The name of the server program (in the ledir directory) that you want to start. This option is needed if you use the MariaDB binary distribution but have the data directory outside of the binary distribution. If <b>mariadbd-safe</b> cannot find the server, use the <b>--ledir</b> option to indicate the path name to the directory where the server is located.</p> 
<p>•<b>--mariadbd-version=</b><b></b><i>suffix</i></p><p>This option is similar to the <b>--mariadbd</b> option, but you specify only the suffix for the server program name. The basename is assumed to be <b>mariadbd</b>. For example, if you use <b>--mariadbd-version=debug</b>, <b>mariadbd-safe</b> starts the <b>mariadbd-debug</b> program in the ledir directory. If the argument to <b>--mariadbd-version</b> is empty, <b>mariadbd-safe</b> uses <b>mariadbd</b> in the ledir directory.</p> 
<p>•<b>--nice=</b><b></b><i>priority</i></p><p>Use the nice program to set the server's scheduling priority to the given value.</p> 
<p>•<b>--no-auto-restart</b>, <b>--nowatch</b>, <b>--no-watch</b></p><p>Exit after starting mariadbd.</p> 
<p>•<b>--no-defaults</b></p><p>Do not read any option files. This must be the first option on the command line if it is used.</p> 
<p>•<b>--numa-interleave</b></p><p>Run mariadbd with its memory interleaved on all NUMA nodes.</p> 
<p>•<b>--open-files-limit=</b><b></b><i>count</i></p><p>The number of files that <b>mariadbd</b> should be able to open. The option value is passed to <b>ulimit -n</b>. Note that you need to start <b>mariadbd-safe</b> as root for this to work properly!</p> 
<p>•<b>--pid-file=</b><b></b><i>file_name</i></p><p>The path name of the process ID file.</p> 
<p>•<b>--plugin-dir=</b><i>dir_name</i></p><p>Directory for client-side plugins.</p> 
<p>•<b>--port=</b><b></b><i>port_num</i></p><p>The port number that the server should use when listening for TCP/IP connections. The port number must be 1024 or higher unless the server is started by the root system user.</p> 
<p>•<b>--skip-kill-mariadbd</b></p><p>Do not try to kill stray <b>mariadbd</b> processes at startup. This option works only on Linux.</p> 
<p>•<b>--socket=</b><b></b><i>path</i></p><p>The Unix socket file that the server should use when listening for local connections.</p> 
<p>•<b>--syslog</b>, <b>--skip-syslog</b></p><p><b>--syslog</b> causes error messages to be sent to syslog on systems that support the <b>logger</b> program. --skip-syslog suppresses the use of syslog; messages are written to an error log file.</p> 
<p>•<b>--syslog-tag=</b><b></b><i>tag</i></p><p>For logging to syslog, messages from <b>mariadbd-safe</b> and <b>mariadbd</b> are written with a tag of mariadbd-safe and mariadbd, respectively. To specify a suffix for the tag, use <b>--syslog-tag=</b><b></b><i>tag</i>, which modifies the tags to be mariadbd-safe-<i>tag</i> and mariadbd-<i>tag</i>.</p> 
<p>•<b>--timezone=</b><b></b><i>timezone</i></p><p>Set the TZ time zone environment variable to the given option value. Consult your operating system documentation for legal time zone specification formats.</p> 
<p>•<b>--user={</b><b></b><i>user_name</i><b>|</b><b></b><i>user_id</i><b>}</b></p><p>Run the <b>mariadbd</b> server as the user having the name <i>user_name</i> or the numeric user ID <i>user_id</i>. (“User” in this context refers to a system login account, not a MariaDB user listed in the grant tables.)</p> <p>If you execute <b>mariadbd-safe</b> with the <b>--defaults-file</b> or <b>--defaults-extra-file</b> option to name an option file, the option must be the first one given on the command line or the option file will not be used. For example, this command will not use the named option file:</p>
 <pre>mariadb&gt; <b>mariadbd-safe --port=</b><b></b><i>port_num</i><b> --defaults-file=</b><b></b><i>file_name</i></pre> <p>Instead, use the following command:</p>
 <pre>mariadb&gt; <b>mariadbd-safe --defaults-file=</b><b></b><i>file_name</i><b> --port=</b><b></b><i>port_num</i></pre> <p>The <b>mariadbd-safe</b> script is written so that it normally can start a server that was installed from either a source or a binary distribution of MariaDB, even though these types of distributions typically install the server in slightly different locations. <b>mariadbd-safe</b> expects one of the following conditions to be true:</p>

<p>•The server and databases can be found relative to the working directory (the directory from which <b>mariadbd-safe</b> is invoked). For binary distributions, <b>mariadbd-safe</b> looks under its working directory for bin and data directories. For source distributions, it looks for libexec and var directories. This condition should be met if you execute <b>mariadbd-safe</b> from your MariaDB installation directory (for example, /usr/local/mysql for a binary distribution).</p>

<p>•If the server and databases cannot be found relative to the working directory, <b>mariadbd-safe</b> attempts to locate them by absolute path names. Typical locations are /usr/local/libexec and /usr/local/var. The actual locations are determined from the values configured into the distribution at the time it was built. They should be correct if MariaDB is installed in the location specified at configuration time.</p>
<p>Because <b>mariadbd-safe</b> tries to find the server and databases relative to its own working directory, you can install a binary distribution of MariaDB anywhere, as long as you run <b>mariadbd-safe</b> from the MariaDB installation directory:</p>
 <pre>shell&gt; <b>cd </b><b></b><i>mysql_installation_directory</i>
shell&gt; <b>bin/mariadbd-safe &amp;</b></pre> <p>If <b>mariadbd-safe</b> fails, even when invoked from the MariaDB installation directory, you can specify the <b>--ledir</b> and <b>--datadir</b> options to indicate the directories in which the server and databases are located on your system.</p>
<p>When you use <b>mariadbd-safe</b> to start <b>mariadbd</b>, <b>mariadbd-safe</b> arranges for error (and notice) messages from itself and from <b>mariadbd</b> to go to the same destination.</p>
<p>There are several <b>mariadbd-safe</b> options for controlling the destination of these messages:</p>

<p>•<b>--syslog</b>: Write error messages to syslog on systems that support the <b>logger</b> program.</p>

<p>•<b>--skip-syslog</b>: Do not write error messages to syslog. Messages are written to the default error log file (<i>host_name</i>.err in the data directory), or to a named file if the <b>--log-error</b> option is given.</p>

<p>•<b>--log-error=</b><b></b><i>file_name</i>: Write error messages to the named error file.</p>
<p>If none of these options is given, the default is <b>--skip-syslog</b>.</p>

<p><br/>
<b>Note</b>
</p>
<p>If <b>--syslog</b> and <b>--log-error</b> are both given, a warning is issued and <b>--log-error</b> takes precedence.</p>
<p>When <b>mariadbd-safe</b> writes a message, notices go to the logging destination (syslog or the error log file) and stdout. Errors go to the logging destination and stderr.</p>
<p>Normally, you should not edit the <b>mariadbd-safe</b> script. Instead, configure <b>mariadbd-safe</b> by using command-line options or options in the [mariadbd-safe] section of a my.cnf option file. In rare cases, it might be necessary to edit <b>mariadbd-safe</b> to get it to start the server properly. However, if you do this, your modified version of <b>mariadbd-safe</b> might be overwritten if you upgrade MariaDB in the future, so you should make a copy of your edited version that you can reinstall.</p>
<p>On NetWare, <b>mariadbd-safe</b> is a NetWare Loadable Module (NLM) that is ported from the original Unix shell script. It starts the server as follows:</p>

<p>1.Runs a number of system and option checks.</p>

<p>2.Runs a check on MyISAM tables.</p>

<p>3.Provides a screen presence for the MariaDB server.</p>

<p>4.Starts <b>mariadbd</b>, monitors it, and restarts it if it terminates in error.</p>

<p>5.Sends error messages from <b>mariadbd</b> to the <i>host_name</i>.err file in the data directory.</p>

<p>6.Sends <b>mariadbd-safe</b> screen output to the <i>host_name</i>.safe file in the data directory.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
