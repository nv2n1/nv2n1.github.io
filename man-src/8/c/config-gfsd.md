---
title: "config-gfsd(8)"
name: "config-gfsd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-config-gfsd/"
description: "config-gfsd – set up a file spool node of Gfarm"
---

<p>config-gfsd – set up a file spool node of Gfarm</p> <h2>SYNOPSIS</h2>
<pre><code>config-gfsd [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>config-gfsd</b> is a utility to set up a file sppol node of Gfarm file system. The server program for a file spool node is named <b>gfsd</b>. <b>config-gfsd</b> is required to be run with the root privilege, unless you use the file system for private purpose such as development, evaluation or test of Gfarm.</p>
<p><b>config-gfsd</b> assumes that the configuration file %%SYSCONFDIR%%/gfarm2.conf (or %%SYSCONFDIR%%/gfsd.conf in case of the private-mode) exists on the host. Please copy the file from the metadata server, if missing.</p>
<p>It performs the following processes, in that order:</p>

<p>1.Crerate a spool directory.</p>

<p>2.Update the Gfarm configuration file %%SYSCONFDIR%%/gfarm2.conf or %%SYSCONFDIR%%/gfsd.conf.</p>

<p>3.Create a script (or a configuration file) to start/stop <b>gfsd</b>.</p><p>On most systems, <b>config-gfsd</b> puts a start/stop script <b>gfsd</b> (or <b>gfsd-ADDRESS</b> in case of the private mode) onto either /etc/init.d or /etc/rc.d/init.d, according to the operating system.</p>
<p>On Linux with systemd such as Red Hat Enterprise Linux 7 or later, <b>config-gfsd</b> puts the unit configuration file gfsd.service (or gfsd-ADDRESS.service in case of the private mode) onto /etc/systemd/system, and then executes <b>systemctl enable gfsd.service</b> (or <b>systemctl enable gfsd-ADDRESS.service</b> respectively).</p> 
<p>4.In case of the private mode, <b>config-gfsd</b> registers the host as a file spool node to the metadata server, by executing <b>gfhost -c</b> command. In the non-private mode, it shows how to register the host as a file spool node to the metadata server, like this:</p> <pre>Please ask admin_user to register your host by the following command:
/usr/bin/gfhost -c -a x86_64-centos7.0-linux -p 600 -n 2 ext540</pre>  
<p>5.In case of the private mode, <b>config-gfsd</b> starts <b>gfsd</b>. In the non-private mode, it shows how to start <b>gfsd</b>, like as follows:</p> <pre>After that, start gfsd by the following command as a root:
systemctl start gfsd.service</pre>  
<p>6. Puts the script <b>unconfig-gfsd.sh</b> on %%SYSCONFDIR%%. The script does unconfiguration of <b>gfsd</b>. It stops <b>gfsd</b> and removes all files created by <b>config-gfsd</b> including <b>unconfig-gfsd.sh</b> itself.</p>
<p>Before set up a file spool node using <b>config-gfsd</b>, it is recommended to execute <b>config-gfsd -t</b>. With <b>-t</b> option, the sets up is not performed. Instead, it shows values of all configurable parameters:</p>
 <pre>$ config-gfsd -t
prefix                 [--prefix]:
hostname                     [-h]: host1.example.org
listen address               [-l]: (all local IP addresses)
architecture                 [-a]: x86_64-centos6.5-linux
port                         [-p]: 600
ncpu                         [-n]: 8
spool directory                  : /var/gfarm-spool
rc script                        : /etc/init.d/gfsd
gfarm client conf file           : /etc/gfarm2.conf
gfsd pid file                    : /var/run/gfsd.pid</pre> <p>The option name surrounded by [ ] means that you can specify a value with that option.</p> <h2>OPTIONS</h2>
<p><b>--prefix</b> <i>path</i></p>
<p>Configure some paths related to <b>gfsd</b>. Specifically, the followings are affected.</p>
<p>•The spool directory of <b>gfsd</b>. That is PREFIX/var/gfarm-spool.</p>

<p>•The directory to put a PID file of <b>gfsd</b>. That is PREFIX/var/run.</p>

<p>•The directory of configuration files. That is PREFIX/etc.</p>

<p>•The directory of start/stop script for <b>gfsd</b>. That is PREFIX/etc/init.d or PREFIX/rc.d/init.d/etc which is depending on operating systems.</p>

<p>•If systemd is running on the host, there is a special exception. When an empty prefix is given by <b>--prefix</b> option on such host, <b>config-gfsd</b> doesn't put a unit configuration file for systemd. Instead, it puts traditional start/stop script at PREFIX/etc/init.d.</p>

<p>•The unconfiguration script <b>unconfig-gfsd.sh</b>. That is <b>PREFIX/etc/unconfig-gfsd.sh</b>.</p>
<p>The default is &quot;&quot; (empty).</p> <p><b>-a</b> <i>architecture</i></p>
<p>Specify architecture of the host. <b>config-gfsd</b> gives this value to <b>gfhost -c</b> as an argument of <b>-a</b> option. <b>config-gfsd</b> guesses the architecture, and use it by default.</p>
<p><b>-p</b> <i>port</i></p>
<p>Specify a TCP port number the configured <b>gfsd</b> listens on. The default is 10600 if the private mode, 600 otherwise.</p>
<p><b>-h</b> <i>hostname</i></p>
<p>Specify a hostname of the host. <b>config-gfsd</b> gives this value to <b>gfhost -c</b> as an non-option argument. The default is the fully qualified domainname of the host on DNS.</p>
<p><b>-l</b> <i>address</i></p>
<p>Specify a listen address of <b>gfsd</b>. By default, it listens on all local IP addresses. If this option is specified, also the following changes occur:</p>
<p>•The name of start/stop script is changed from gfsd to gfsd-ADDRESS, when <b>config-gfsd</b> creates the script.</p>

<p>•The name of unit configuration file for systemd is changed from gfsd.service to gfsd-ADDRESS.service, when <b>config-gfsd</b> creates the file.</p>

<p>•The spool directory is changed from PREFIX/var/gfarm-spool to PREFIX/var/gfarm-spool-ADDRESS, where PREFIX is a prefix given by <b>--prefix</b> option.</p> <p><b>-n</b> <i>ncpu</i></p>
<p>Specify the number of CPUs of the host. <b>config-gfsd</b> gives this value to <b>gfhost -c</b> as an argument of <b>-n</b> option. <b>config-gfsd</b> guesses the number of CPUs, and use it by default.</p>
<p><b>--help</b></p>
<p>Show usage, then exit.</p>
<p><b>-S</b></p>
<p>Enable the private mode. <b>config-gfsd</b> sets up the Gfarm file system which can be run without root privilege. Specifically, <b>config-gfsd</b> changes the configuration procedures as follows:</p>
<p>•The default listen port of <b>gfsd</b> (corresponding with <b>-p</b> option) is changed from 600 to 10600.</p>

<p>•It updates the configuration file %%SYSCONFDIR%%/gfsd.conf, instead of %%SYSCONFDIR%%/gfarm2.conf.</p>

<p>•It registers the file spool node by executing <b>gfhost -c</b>.</p>

<p>•It starts <b>gfsd</b>, unless <b>-N</b> option is given.</p>
<p><b>-S</b> option never changes locations of a start/stop script and a configuration file. Since the default locations of those files are usually writable only for privilege users, <b>config-gfsd</b> fails to create them. To avoid this problem, also specify <b>--prefix</b> option.</p> <p><b>-N</b></p>
<p>Do not start <b>gfsd</b>.</p>
<p><b>-f</b></p>
<p>Force overwriting an existing set up.</p>
<p><b>-t</b></p>
<p>Show values of all configurable parameters in human readable format, then exit immediately.</p>
<p><b>-T</b></p>
<p>Like '-t', but it shows values in KEY=VALUE format.</p> <h2>FILES</h2>
<p>%%SYSCONFDIR%%/gfarm2.conf</p>
<p>configuration file for Gfarm clients</p>
<p>%%SYSCONFDIR%%/gfsd.conf</p>
<p>configuration file for <b>gfsd</b> (used only in the private mode)</p>
<p>/etc/init.d/gfsd</p>
<p>start/stop script for <b>gfsd</b></p>
<p>/etc/systemd/system/gfsd.service</p>
<p>unit configuration file for <b>gfsd</b>, read by systemd</p> <h2>SEE ALSO</h2>
<p><b>gfarm2.conf</b>(5), <b>config-gfarm</b>(8), <b>gfsd</b>(8)</p>
