---

title: "mysqld_multi(1)"
name: "mysqld_multi"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mysqld_multi/"
description: "mariadbd-multi – manage multiple MariaDB servers (mariadbd-multi is now a symlink to mariadbd-multi)"
---

<p>mariadbd-multi – manage multiple MariaDB servers (mariadbd-multi is now a symlink to mariadbd-multi)</p> <h2>SYNOPSIS</h2>
<pre><code>mariadbd-multi [options] {start|stop|report} [GNR[,GNR] ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mariadbd-multi</b> is designed to manage several <b>mariadbd</b> processes that listen for connections on different Unix socket files and TCP/IP ports. It can start or stop servers, or report their current status.</p>
<p><b>mariadbd-multi</b> searches for groups named [mariadbd<i>N</i>] in my.cnf (or in the file named by the <b>--config-file</b> option). <i>N</i> can be any positive integer. This number is referred to in the following discussion as the option group number, or <i>GNR</i>. Group numbers distinguish option groups from one another and are used as arguments to <b>mariadbd-multi</b> to specify which servers you want to start, stop, or obtain a status report for. Options listed in these groups are the same that you would use in the [mariadbd] group used for starting <b>mariadbd</b>. However, when using multiple servers, it is necessary that each one use its own value for options such as the Unix socket file and TCP/IP port number.</p>
<p>To invoke <b>mariadbd-multi</b>, use the following syntax:</p>
 <pre>shell&gt; <b>mariadbd-multi [</b><b></b><i>options</i><b>] {start|stop|report} [</b><b></b><i>GNR</i><b>[,</b><b></b><i>GNR</i><b>] ...]</b></pre> <p>start, stop, and report indicate which operation to perform. You can perform the designated operation for a single server or multiple servers, depending on the <i>GNR</i> list that follows the option name. If there is no list, <b>mariadbd-multi</b> performs the operation for all servers in the option file.</p>
<p>Each <i>GNR</i> value represents an option group number or range of group numbers. The value should be the number at the end of the group name in the option file. For example, the <i>GNR</i> for a group named [mariadbd17] is 17. To specify a range of numbers, separate the first and last numbers by a dash. The <i>GNR</i> value 10-13 represents groups [mariadbd10] through [mariadbd13]. Multiple groups or group ranges can be specified on the command line, separated by commas. There must be no whitespace characters (spaces or tabs) in the <i>GNR</i> list; anything after a whitespace character is ignored.</p>
<p>This command starts a single server using option group [mariadbd17]:</p>
 <pre>shell&gt; <b>mariadbd-multi start 17</b></pre> <p>This command stops several servers, using option groups [mariadbd8] and [mariadbd10] through [mariadbd13]:</p>
 <pre>shell&gt; <b>mariadbd-multi stop 8,10-13</b></pre> <p>For an example of how you might set up an option file, use this command:</p>
 <pre>shell&gt; <b>mariadbd-multi --example</b></pre> <p><b>mariadbd-multi</b> searches for option files as follows:</p>

<p>•With <b>--no-defaults</b>, no option files are read.</p>

<p>•With <b>--defaults-file=</b><b></b><i>file_name</i>, only the named file is read.</p>

<p>•Otherwise, option files in the standard list of locations are read, including any file named by the <b>--defaults-extra-file=</b><b></b><i>file_name</i> option, if one is given. (If the option is given multiple times, the last value is used.)</p>
<p>Option files read are searched for [mariadbd-multi] and [mariadbd<i>N</i>] option groups. The [mariadbd-multi] group can be used for options to <b>mariadbd-multi</b> itself. [mariadbd<i>N</i>] groups can be used for options passed to specific <b>mariadbd</b> instances.</p>
<p>The [mariadbd] or [mariadbd_safe] groups can be used for common options read by all instances of <b>mariadbd</b> or <b>mariadbd_safe</b>. You can specify a <b>--defaults-file=</b><b></b><i>file_name</i> option to use a different configuration file for that instance, in which case the [mariadbd] or [mariadbd_safe] groups from that file will be used for that instance.</p>
<p><b>mariadbd-multi</b> supports the following options.</p>

<p>•<b>--help</b></p><p>Display a help message and exit.</p> 
<p>•<b>--example</b></p><p>Display a sample option file.</p> 
<p>•<b>--log=</b><b></b><i>file_name</i></p><p>Specify the name of the log file. If the file exists, log output is appended to it.</p> 
<p>•<b>--mariadb-admin=</b><b></b><i>prog_name</i></p><p>The <b>mariadb-admin</b> binary to be used to stop servers.</p> 
<p>•<b>--mariadbd=</b><b></b><i>prog_name</i></p><p>The <b>mariadbd</b> binary to be used. Note that you can specify <b>mariadbd_safe</b> as the value for this option also. If you use <b>mariadbd_safe</b> to start the server, you can include the mariadbd or ledir options in the corresponding [mariadbd<i>N</i>] option group. These options indicate the name of the server that <b>mariadbd_safe</b> should start and the path name of the directory where the server is located. (See the descriptions for these options in <b>mariadbd_safe</b>(1).) Example:</p>
 <pre>[mariadbd38]
mariadbd = mariadbd-debug
ledir  = /opt/local/mysql/libexec</pre> 
<p>•<b>--no-log</b></p><p>Print log information to stdout rather than to the log file. By default, output goes to the log file.</p> 
<p>•<b>--password=</b><b></b><i>password</i></p><p>The password of the MariaDB account to use when invoking <b>mariadb-admin</b>. Note that the password value is not optional for this option, unlike for other MariaDB programs.</p> 
<p>•<b>--silent</b></p><p>Silent mode; disable warnings.</p> 
<p>•<b>--tcp-ip</b></p><p>Connect to the MariaDB server(s) via the TCP/IP port instead of the UNIX socket. This affects stopping and reporting. If a socket file is missing, the server may still be running, but can be accessed only via the TCP/IP port. By default connecting is done via the UNIX socket. This option affects stop and report operations.</p> 
<p>•<b>--user=</b><b></b><i>user_name</i></p><p>The user name of the MariaDB account to use when invoking <b>mariadb-admin</b>.</p> 
<p>•<b>--verbose</b></p><p>Be more verbose.</p> 
<p>•<b>--version</b></p><p>Display version information and exit.</p> 
<p>•<b>--wsrep-new-cluster</b></p><p>Bootstrap a cluster.</p> <p>Some notes about <b>mariadbd-multi</b>:</p>

<p>•<b>Most important</b>: Before using <b>mariadbd-multi</b> be sure that you understand the meanings of the options that are passed to the <b>mariadbd</b> servers and <i>why</i> you would want to have separate <b>mariadbd</b> processes. Beware of the dangers of using multiple <b>mariadbd</b> servers with the same data directory. Use separate data directories, unless you <i>know</i> what you are doing. Starting multiple servers with the same data directory does <i>not</i> give you extra performance in a threaded system.</p> 
<p>•<b>Important</b>: Make sure that the data directory for each server is fully accessible to the Unix account that the specific <b>mariadbd</b> process is started as. <i>Do not</i> use the Unix <i>root</i> account for this, unless you <i>know</i> what you are doing.</p> 
<p>•Make sure that the MariaDB account used for stopping the <b>mariadbd</b> servers (with the <b>mariadbadmin</b> program) has the same user name and password for each server. Also, make sure that the account has the SHUTDOWN privilege. If the servers that you want to manage have different user names or passwords for the administrative accounts, you might want to create an account on each server that has the same user name and password. For example, you might set up a common multi_admin account by executing the following commands for each server:</p> <pre>shell&gt; <b>mariadb -u root -S /tmp/mariadb.sock -p</b>
Enter password:
mariadb&gt; <b>GRANT SHUTDOWN ON *.*</b>
    -&gt; <b>TO 'multi_admin'@'localhost' IDENTIFIED BY 'multipass';</b></pre> <p>Change the connection parameters appropriately when connecting to each one. Note that the host name part of the account name must allow you to connect as multi_admin from the host where you want to run <b>mariadbd-multi</b>.</p> 
<p>•The Unix socket file and the TCP/IP port number must be different for every <b>mariadbd</b>. (Alternatively, if the host has multiple network addresses, you can use <b>--bind-address</b> to cause different servers to listen to different interfaces.)</p>

<p>•The <b>--pid-file</b> option is very important if you are using <b>mariadbd-safe</b> to start <b>mariadbd</b> (for example, <b>--mariadbd=mariadbd-safe</b>) Every <b>mariadbd</b> should have its own process ID file. The advantage of using <b>mariadbd-safe</b> instead of <b>mariadbd</b> is that <b>mariadbd-safe</b> monitors its <b>mariadbd</b> process and restarts it if the process terminates due to a signal sent using kill -9 or for other reasons, such as a segmentation fault. Please note that the <b>mariadbd-safe</b> script might require that you start it from a certain place. This means that you might have to change location to a certain directory before running <b>mariadbd-multi</b>. If you have problems starting, please see the <b>mariadbd-safe</b> script. Check especially the lines:</p> <pre>----------------------------------------------------------------
MY_PWD=`pwd`
# Check if we are starting this relative (for the binary release)
if test -d $MY_PWD/data/mariadb -a \
   -f ./share/mariadb/english/errmsg.sys -a \
   -x ./bin/mariadbd
----------------------------------------------------------------</pre> <p>The test performed by these lines should be successful, or you might encounter problems. See <b><a href="/docs/linux/man/1-mariadbd-safe/">mariadbd-safe</a></b>(1).</p> 
<p>•You might want to use the <b>--user</b> option for <b>mariadbd</b>, but to do this you need to run the <b>mariadbd-multi</b> script as the Unix root user. Having the option in the option file doesn't matter; you just get a warning if you are not the superuser and the <b>mariadbd</b> processes are started under your own Unix account.</p>
<p>The following example shows how you might set up an option file for use with <b>mariadbd-multi</b>. The order in which the <b>mariadbd</b> programs are started or stopped depends on the order in which they appear in the option file. Group numbers need not form an unbroken sequence. The first and fifth [mariadbd<i>N</i>] groups were intentionally omitted from the example to illustrate that you can have “gaps” in the option file. This gives you more flexibility.</p>
 <pre># This file should probably be in your home dir (~/.my.cnf)
# or /etc/my.cnf
# Version 2.1 by Jani Tolonen
[mariadbd-multi]
mariadbd     = /usr/local/bin/mariadbd-safe
mariadb-admin = /usr/local/bin/mariadb-admin
user       = multi_admin
password   = multipass
[mariadbd2]
socket     = /tmp/mariadb.sock2
port       = 3307
pid-file   = /usr/local/mysql/var2/hostname.pid2
datadir    = /usr/local/mysql/var2
language   = /usr/local/share/mariadb/english
user       = john
[mariadbd3]
socket     = /tmp/mysql.sock3
port       = 3308
pid-file   = /usr/local/mysql/var3/hostname.pid3
datadir    = /usr/local/mysql/var3
language   = /usr/local/share/mariadb/swedish
user       = monty
[mariadbd4]
socket     = /tmp/mysql.sock4
port       = 3309
pid-file   = /usr/local/mysql/var4/hostname.pid4
datadir    = /usr/local/mysql/var4
language   = /usr/local/share/mariadb/estonia
user       = tonu
[mariadbd6]
socket     = /tmp/mysql.sock6
port       = 3311
pid-file   = /usr/local/mysql/var6/hostname.pid6
datadir    = /usr/local/mysql/var6
language   = /usr/local/share/mariadb/japanese
user       = jani</pre> <h2>COPYRIGHT</h2>
<p>Copyright 2007-2008 MySQL AB, 2008-2010 Sun Microsystems, Inc., 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
