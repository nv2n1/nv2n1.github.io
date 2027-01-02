---
title: "config-gfarm(8)"
name: "config-gfarm"
section: "8"
letter: "c"
url: "/docs/linux/man/8-config-gfarm/"
description: "config-gfarm – set up a metadata server of Gfarm"
---

<p>config-gfarm – set up a metadata server of Gfarm</p> <h2>SYNOPSIS</h2>
<pre><code>config-gfarm [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>config-gfarm</b> is a utility to set up a metadata server of Gfarm file system. The server program for a metadata server is named <b>gfmd</b>. <b>config-gfarm</b> is required to be run with the root privilege, unless you use the file system for private purpose such as development, evaluation or test of Gfarm.</p>
<p><b>config-gfarm</b> performs the following processes, in that order:</p>

<p>1.Set up the backend database.</p>

<p>2.Generate Gfarm configuration files %%SYSCONFDIR%%/gfarm2.conf and %%SYSCONFDIR%%/gfmd.conf.</p>

<p>3.Create scripts (or configuration files) to start/stop the backend database and <b>gfmd</b>.</p><p>On most systems, <b>config-gfarm</b> puts start/stop scripts <b>gfmd</b> and <b>gfarm-pgsql</b> onto either /etc/init.d or /etc/rc.d/init.d, according to the operating system.</p>
<p>On Linux with systemd such as Red Hat Enterprise Linux 7 or later, <b>config-gfarm</b> puts the unit configuration files gfmd.service and gfarm-pgsql.service onto /etc/systemd/system, and then executes <b>systemctl enable gfmd.service</b> and <b>systemctl enable gfarm-pgsql.service</b> respectively.</p> 
<p>4.Start the backend database and <b>gfmd</b>.</p>

<p>5. Put the script <b>unconfig-gfarm.sh</b> on %%SYSCONFDIR%%. The script does unconfiguration of the metadata server. It stops <b>gfmd</b> and the backend database, and removes all files created by <b>config-gfarm</b> including <b>unconfig-gfarm.sh</b> itself.</p>
<p>Before set up a metadata server using <b>config-gfarm</b>, it is recommended to execute <b>config-gfarm -t</b>. With <b>-t</b> option, the sets up is not performed. Instead, it shows values of all configurable parameters:</p>
 <pre>$ config-gfarm -t
prefix                 [--prefix]:
metadata backend             [-b]: postgresql
(available backend: postgresql )
metadata     directory       [-l]: /var/gfarm-pgsql
metadata log directory       [-L]: /var/gfarm-pgsql/pg_xlog
postgresql admin user        [-U]: miles
postgresql admin password    [-W]: (auto generated)
postgresql user              [-u]: gfarm
postgresql password          [-w]: (auto generated)
postgresql prefix            [-P]: /usr
postgresql version           [-V]: 9.2
postgresql XML supported     [-X]: no
metadata replication         [-r]: no
metaserver hostname          [-h]: host1.example.org
matadata admin user          [-A]: miles
matadata admin dn            [-D]:
portmaster port              [-p]: 10602
gfmd port                    [-m]: 601
auth type                    [-a]: sharedsecret
rc script for gfmd               : /etc/init.d/gfmd
rc script for backend            : /etc/init.d/gfarm-pgsql
gfmd conf file                   : /etc/gfmd.conf
gfarm client conf file           : /etc/gfarm2.conf
gfmd pid file                    : /var/run/gfmd.pid
backend pid file                 : /var/run/postmaster.pid</pre> <p>The option name surrounded by [ ] means that you can specify a value with that option.</p> <h2>OPTIONS</h2>
<p><b>--prefix</b> <i>path</i></p>
<p>Configure some paths related to <b>gfmd</b> and the backend database. Specifically, the followings are affected.</p>
<p>•The directory to put metadata of Gfarm. That is PREFIX/var/gfarm-pgsql if the backend database is PostgreSQL. The path can also be changed by <b>-l</b> option. When both options are specified, <b>-l</b> option has preference.</p>

<p>•The directory to put log files about metadata. That is PREFIX/var/gfarm-pgsql/pg_xlog if the backend database is PostgreSQL. The path can also be changed by <b>-L</b> option. When both options are specified, <b>-L</b> option has preference.</p>

<p>•The directory to put journal files of <b>gfmd</b>. That is PREFIX/var/gfarm-metadata/journal. The path can also be changed by <b>-j</b> option. When both options are specified, <b>-j</b> option has preference.</p>

<p>•The directory to put PID files of <b>gfmd</b> and the backend database. That is PREFIX/var/run.</p>

<p>•The directory to put configuration files. That is PREFIX/etc.</p>

<p>•The directory of start/stop scripts for <b>gfmd</b> and its backend database. That is PREFIX/etc/init.d or PREFIX/rc.d/init.d/etc which is depending on operating systems.</p>

<p>•If systemd is running on the host, there is a special exception. When an empty prefix is given by <b>--prefix</b> option on such host, <b>config-gfarm</b> doesn't put unit configuration files for systemd. Instead, it puts traditional start/stop scripts at PREFIX/etc/init.d.</p>

<p>•The unconfiguration script <b>unconfig-gfarm.sh</b>. That is <b>PREFIX/etc/unconfig-gfarm.sh</b>.</p>
<p>The default is &quot;&quot; (empty).</p> <p><b>-b</b> <i>backend</i></p>
<p>Specify backend database. It currently supports &quot;postgresql&quot; (for PostgreSQL) only. &quot;ldap&quot; (for LDAP) was supported in the past, but not maintained any longer. <b>config-gfarm -t</b> lists which backend databases are available.</p><p>PostgreSQL is chosen by default if &quot;postgresql&quot; is in the list. If the available backend is &quot;ldap&quot; only, it is still chosen by default. Note that you need to recompile Gfarm if you'd like to make Gfarm on your system support a backend database not in the list.</p> <p><b>-d</b> <i>digest_type</i></p>
<p>Enable checksum calculation and specify the digest type of the checksum. The <i>digest_type</i> argument is a lower-case name which is supported by the OpenSSL library on the host, such as &quot;md5&quot;.</p>
<p><b>-U</b> <i>username</i></p>
<p>Specify administrator's username of the Gfarm file system. Since the default value differs depending on operating systems, execute <b>config-gfarm -t</b> to confirm the username.</p>
<p><b>-u</b> <i>username</i></p>
<p>The configured <b>gfmd</b> will connect to the backend database as the specified username. The default is &quot;gfarm&quot;.</p>
<p><b>-P</b> <i>prefix</i></p>
<p>Specify an installation prefix of the backend database (e.g. /usr/local). When <b>config-gfarm</b> executes an administration command of the backend database, it assumes the command is installed under the given prefix. An example of those commands is <b>initdb</b> of PostgreSQL. If this option is omitted, <b>config-gfarm</b> searches directories listed in the environment variable <b>PATH</b> for the commands.</p>
<p><b>-V</b> <i>version</i></p>
<p>Tell version of the backend database to <b>config-gfarm</b>. In most cases, <b>config-gfarm</b> can detect a correct version number by itself. This option should be used only when <b>config-gfarm</b> fails to get the correct version number.</p>
<p><b>-l</b> <i>directory</i></p>
<p>Specify a path to the directory where the backend database puts files to store metadata of Gfarm.</p><p>If the backend database is PostgreSQL, the directory is commonly called PGDATA directory. The default is PREFIX/var/gfarm-pgsql where PREFIX is a prefix given by <b>--prefix</b> option.</p> <p><b>-L</b> <i>directory</i></p>
<p>Specify a path to the directory where the backend database puts log files. If the backend database is PostgreSQL, the default is PREFIX/var/gfarm-pgsql/pg_xlog where PREFIX is a prefix given by <b>--prefix</b> option.</p>
<p><b>-h</b> <i>hostname</i></p>
<p>Specify a hostname which is used to identify the metadata server. The default is the fully qualified domainname of the host.</p>
<p><b>-j</b> <i>directory</i></p>
<p>Specify a path to the directory where <b>gfmd</b> puts journal files. This option takes an effect only when metadata replication is enabled by <b>-r</b> option. The default value is PREFIX/var/gfarm-metadata/journal where PREFIX is a prefix given by <b>--prefix</b> option.</p>
<p><b>-A</b> <i>username</i></p>
<p>Specify administrator of the Gfarm file system. If this option is omitted, <b>config-gfarm</b> gets a username by executing <b>who am i</b> command.</p>
<p><b>-D</b> <i>subject-dn</i></p>
<p>Specify a subject DN of global administrator. This option is mandatory, in case that the authentication method is GSI,</p>
<p><b>-p</b> <i>port</i></p>
<p>Specify a TCP port number the configured backend database listens on. The default is 10602.</p>
<p><b>-m</b> <i>port</i></p>
<p>Specify a TCP port number the configured <b>gfmd</b> listens on. The default value is 10601 in case of the private mode, 601 otherwise.</p>
<p><b>-a</b> <i>method</i></p>
<p>Specify an authentication method. It currently recognizes &quot;sharedsecret&quot; or &quot;gsi&quot;. The default is &quot;sharedsecret&quot;.</p>
<p><b>--help</b></p>
<p>Show usage, then exit.</p>
<p><b>-S</b></p>
<p>Enable the private mode. <b>config-gfarm</b> sets up the Gfarm file system which can be run without root privilege. Specifically, <b>config-gfarm</b> changes the configuration procedures as follows:</p>
<p>•The default listen port of <b>gfmd</b> (corresponding with <b>-m</b> option) is changed from 601 to 10601.</p>

<p>•The user map file %%SYSCONFDIR%%/usermap is also created. The metadata server reads this file when it starts. In the non-private mode, it is required to create the user accounts for _gfarmmd and _gfarmfs on the operating system. With the user map file, the creation of the user accounts is not needed. The file defines mappings of Gfarm system users to actual user accounts.</p>

<p>•The configuration file for gfsd, %%SYSCONFDIR%%/gfsd.conf is also created. In the non-private mode, gfsd reads the configuration file %%SYSCONFDIR%%/gfarm2.conf instead, which is read by all Gfarm programs connecting with a metadata server. %%SYSCONFDIR%%/gfsd.conf is a configuration file cutomized for gfsd running under the private mode.</p>
<p><b>-S</b> option never changes locations of start/stop scripts and configuration files. Since the default locations of those files are usually writable only for privilege users, <b>config-gfarm</b> fails to create them. To avoid this problem, also specify <b>--prefix</b> option.</p> <p><b>-N</b></p>
<p>Do not start <b>gfmd</b> or the backend database.</p>
<p><b>-f</b></p>
<p>Force overwriting an existing set up.</p>
<p><b>-t</b></p>
<p>Show values of all configurable parameters in human readable format, then exit immediately.</p>
<p><b>-T</b></p>
<p>Like <b>-t</b> option, but it shows values in KEY=VALUE format.</p>
<p><b>-r</b></p>
<p>Enable metadata replication among metadata servers.</p>
<p><b>-W</b> <i>password</i></p>
<p>Specify administrator's password of backend database. This option corresponds with <b>-U</b> option which specifies the username. By default, the password is generated automatically.</p>
<p><b>-w</b> <i>password</i></p>
<p>The configured <b>gfmd</b> will connect the backend database with the specified password. This option corresponds with <b>-u</b> option which specifies the username. By default, the password is generated automatically.</p>
<p><b>-X</b></p>
<p>Enable XML Path Language (XPath) support for querying XML extended attributes.</p>
<p><b>-E</b></p>
<p>Set up PostgreSQL with the data checksums option. <b>config-gfarm</b> gives <b>--data-checksums</b> option to <b>initdb</b> command of PostgreSQL. Note that PostgreSQL 9.3 or later is required to use this feature. This option takes an effect only when the backend database is PostgreSQL.</p> <h2>FILES</h2>
<p>%%SYSCONFDIR%%/gfarm2.conf</p>
<p>configuration file for Gfarm clients</p>
<p>%%SYSCONFDIR%%/gfmd.conf</p>
<p>configuration file for <b>gfmd</b></p>
<p>%%SYSCONFDIR%%/gfsd.conf</p>
<p>configuration file for gfsd (used only in the private mode)</p>
<p>%%SYSCONFDIR%%/usermap</p>
<p>user mapping definition file (used only in the private mode)</p>
<p>/etc/init.d/gfarm-pgsql</p>
<p>start/stop script for PostgreSQL running as backend database of Gfarm</p>
<p>/etc/init.d/gfmd</p>
<p>start/stop script for <b>gfmd</b></p>
<p>/etc/systemd/system/gfarm-pgsql.service</p>
<p>unit configuration file for PostgreSQL running as backend database of Gfarm, read by systemd</p>
<p>/etc/systemd/system/gfmd.service</p>
<p>unit configuration file for <b>gfmd</b>, read by systemd</p> <h2>SEE ALSO</h2>
<p><b>gfarm2.conf</b>(5), <b>config-gfsd</b>(8)</p>
