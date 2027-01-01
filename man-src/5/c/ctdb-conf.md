---
title: "ctdb.conf(5)"
name: "ctdb-conf"
section: "5"
letter: "c"
url: "/docs/linux/man/5-ctdb-conf/"
description: "ctdb.conf – CTDB configuration file"
---

<p>ctdb.conf – CTDB configuration file</p> <h2>DESCRIPTION</h2>
<p>This file contains CTDB configuration options that affect the operation of CTDB daemons and command-line tools. The default location of this file is /etc/ctdb/ctdb.conf.</p>
<p>Note that this is a Samba-style configuration file, so it has a very different syntax to previous CTDB configuration files.</p>
<p>For event script options please see <b>ctdb-script.options</b>(5).</p>
<p>Configuration options are grouped into several sections below. There are only a few options in each section, allowing them to be ordered (approximately) in decreasing order of importance.</p> <h2>LOGGING CONFIGURATION</h2>
<p>Options in this section control CTDB's logging. They are valid within the <i>logging</i> section of file, indicated by [logging].</p>
<p>log level = <i>LOGLEVEL</i></p>
<p>LOGLEVEL is a string that controls the verbosity of ctdbd's logging. See the LOG LEVELS section in <b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7) for more details.</p><p>Default: NOTICE</p> <p>location = <i>STRING</i></p>
<p>STRING specifies where ctdbd will write its log.</p><p>Valid values are:</p>
<p>file:<i>FILENAME</i></p>
<p>FILENAME where ctdbd will write its log. This is usually /var/log/ctdb/log.ctdb.</p>
<p>syslog[:<i>METHOD</i>]</p>
<p>CTDB will log to syslog. By default this will use the <a href="/docs/linux/man/3-syslog/">syslog</a>(3) API.</p><p>If METHOD is specified then it specifies an extension that causes logging to be done in a non-blocking fashion. This can be useful under heavy loads that might cause the syslog daemon to dequeue messages too slowly, which would otherwise cause CTDB to block when logging. METHOD must be one of:</p>
<p>nonblocking</p>
<p>CTDB will log to syslog via /dev/log in non-blocking mode.</p>
<p>udp</p>
<p>CTDB will log to syslog via UDP to localhost:514. The syslog daemon must be configured to listen on (at least) localhost:514. Most implementations will log the messages against hostname &quot;localhost&quot; - this is a limit of the implementation for compatibility with more syslog daemon implementations.</p>
<p>udp-rfc5424</p>
<p>As with &quot;udp&quot; but messages are sent in RFC5424 format. This method will log the correct hostname but is not as widely implemented in syslog daemons.</p> <p>Default: file:/var/log/ctdb/log.ctdb</p> <h2>CLUSTER CONFIGURATION</h2>
<p>Options in this section affect the CTDB cluster setup. They are valid within the <i>cluster</i> section of file, indicated by [cluster].</p>
<p>cluster lock = <i>LOCK</i></p>
<p>LOCK specifies the cluster-wide mutex used to detect and prevent a partitioned cluster (or &quot;split brain&quot;).</p><p>For information about the cluster lock please see the CLUSTER LOCK section in <b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7).</p>
<p>Default: NONE. However, uses of a cluster lock is <i>strongly recommended</i>.</p> <p>leader capability = true|false</p>
<p>Indicates whether a node can become the leader for the cluster. If this is set to false then the node will not be able to become the leader for the cluster. This feature is primarily used for making a cluster span across a WAN link and use CTDB as a WAN-accelerator.</p><p>Please see the REMOTE CLUSTER NODES section in <b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7) for more information.</p>
<p>Default: true</p> <p>leader timeout = <i>SECONDS</i></p>
<p>Number of SECONDS without a leader broadcast before a node triggers an election.</p><p>Default: 5</p> <p>node address = <i>IPADDR</i></p>
<p>IPADDR is the private IP address that ctdbd will bind to.</p><p>This option is only required when automatic address detection can not be used. This can be the case when running multiple ctdbd daemons/nodes on the same physical host (usually for testing) or using InfiniBand for the private network. Another unlikely possibility would be running on a platform with a feature like Linux's net.ipv4.ip_nonlocal_bind=1 enabled and no usable <a href="/docs/linux/man/3-getifaddrs/">getifaddrs</a>(3) implementation (or replacement) available.</p>
<p>Default: CTDB selects the first address from the nodes list that it can bind to. See also the PRIVATE ADDRESS section in <b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7).</p> <p>nodes list = <i>SOURCE</i></p>
<p>SOURCE specifies the location containing the list of the private addresses of nodes in the cluster.</p><p>Typically, SOURCE will be a path to a file that contains the list of private addresses for the cluster. For details about the content of the file please see the PRIVATE ADDRESSES section in <b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7).</p>
<p>As an alternative to using a file one can use an arbitrary command to provide the contents of the nodes list. If an exclamation point ('!') is the first character of the SOURCE value, the remainder of the value will be executed when the private addresses are to be read. For example, a value of <b>!/usr/bin/mynodes cluster1</b> would run the given command with the specified arguments. The output generated by the command (on standard out) must be the same as what is supported by a SOURCE file. The command name must be a full path to an executable. Arguments are supported, but shell-style quoting is not, and space characters will always produce a new argument for the command. It is important to note that running this command blocks until the command has completed. The run time of this command will depend on how it is implemented and environmental factors. Be aware that if the command runs for a non-trivial amount of time it can introduce undesirable stalls into ctdbd.</p>
<p>Default: /etc/ctdb/nodes</p> <p>transport = tcp|ib</p>
<p>This option specifies which transport to use for ctdbd internode communications on the private network.</p><p>ib means InfiniBand. The InfiniBand support is not regularly tested. If it is known to be broken then it may be disabled so that a value of ib is considered invalid.</p>
<p>Default: tcp</p> <h2>DATABASE CONFIGURATION</h2>
<p>Options in this section affect the CTDB database setup. They are valid within the <i>database</i> section of file, indicated by [database].</p>
<p>volatile database directory = <i>DIRECTORY</i></p>
<p>DIRECTORY on local storage where CTDB keeps a local copy of volatile TDB databases. This directory is local for each node and should not be stored on the shared cluster filesystem.</p><p>Mounting a tmpfs (or similar memory filesystem) on this directory can provide a significant performance improvement when there is I/O contention on the local disk.</p>
<p>Default: /var/lib/ctdb/volatile</p> <p>persistent database directory=<i>DIRECTORY</i></p>
<p>DIRECTORY on local storage where CTDB keeps a local copy of persistent TDB databases. This directory is local for each node and should not be stored on the shared cluster filesystem.</p><p>Default: /var/lib/ctdb/persistent</p> <p>state database directory = <i>DIRECTORY</i></p>
<p>DIRECTORY on local storage where CTDB keeps a local copy of internal state TDB databases. This directory is local for each node and should not be stored on the shared cluster filesystem.</p><p>Default: /var/lib/ctdb/state</p> <p>tdb mutexes = true|false</p>
<p>This parameter enables TDB_MUTEX_LOCKING feature on volatile databases if the robust mutexes are supported. This optimizes the record locking using robust mutexes and is much more efficient that using posix locks.</p><p>If robust mutexes are unreliable on the platform being used then they can be disabled by setting this to false.</p> <p>lock debug script = <i>FILENAME</i></p>
<p>FILENAME is a script used by CTDB's database locking code to attempt to provide debugging information when CTDB is unable to lock an entire database or a record.</p><p>This script should be a bare filename relative to the CTDB configuration directory (/etc/ctdb/). Any directory prefix is ignored and the path is calculated relative to this directory.</p>
<p>CTDB provides a lock debugging script and installs it as /etc/ctdb/debug_locks.sh.</p>
<p>Default: NONE</p> <h2>EVENT HANDLING CONFIGURATION</h2>
<p>Options in this section affect CTDB event handling. They are valid within the <i>event</i> section of file, indicated by [event].</p>
<p>debug script = <i>FILENAME</i></p>
<p>FILENAME is a script used by CTDB's event handling code to attempt to provide debugging information when an event times out.</p><p>This script should be a bare filename relative to the CTDB configuration directory (/etc/ctdb/). Any directory prefix is ignored and the path is calculated relative to this directory.</p>
<p>CTDB provides a script for debugging timed out event scripts and installs it as /etc/ctdb/debug-hung-script.sh.</p>
<p>Default: NONE</p> <h2>FAILOVER CONFIGURATION</h2>
<p>Options in this section affect CTDB failover. They are valid within the <i>failover</i> section of file, indicated by [failover].</p>
<p>disabled = true|false</p>
<p>If set to true then public IP failover is disabled.</p><p>Default: false</p> <p>shutdown extra timeout = <i>TIMEOUT</i></p>
<p>CTDB will wait for TIMEOUT seconds after failover completes during shutdown. This can provide extra time for SMB durable handles to be reclaimed. If set to 0 then no extra timeout occurs.</p><p>This timeout only occurs if both of the following conditions are true:</p>

<p>•shutdown failover timeout (below) is not 0</p>

<p>•Failover during shutdown completes and does not time out</p>
<p>Default: 0</p> <p>shutdown failover timeout = <i>TIMEOUT</i></p>
<p>CTDB will wait for TIMEOUT seconds for failover to complete during shutdown. This allows NFS servers on other nodes to go into grace during graceful shutdown of a node. Failover during shutdown also helps with SMB durable handle reclaim.</p><p>Set this to 0 to disable explicit failover on shutdown.</p>
<p>Default: 10</p> <h2>LEGACY CONFIGURATION</h2>
<p>Options in this section affect legacy CTDB setup. They are valid within the <i>legacy</i> section of file, indicated by [legacy].</p>
<p>ctdb start as stopped = true|false</p>
<p>If set to true CTDB starts in the STOPPED state.</p><p>To allow the node to take part in the cluster it must be manually continued with the <b>ctdb continue</b> command.</p>
<p>Please see the NODE STATES section in <b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7) for more information about the STOPPED state.</p>
<p>Default: false</p> <p>start as disabled = true|false</p>
<p>If set to true CTDB starts in the DISABLED state.</p><p>To allow the node to host public IP addresses and services, it must be manually enabled using the <b>ctdb enable</b> command.</p>
<p>Please see the NODE STATES section in <b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7) for more information about the DISABLED state.</p>
<p>Default: false</p> <p>realtime scheduling = true|false</p>
<p>Usually CTDB runs with real-time priority. This helps it to perform effectively on a busy system, such as when there are thousands of Samba clients. If you are running CTDB on a platform that does not support real-time priority, you can set this to false.</p><p>Default: true</p> <p>lmaster capability = true|false</p>
<p>Indicates whether a node can become a location master for records in a database. If this is set to false then the node will not be part of the vnnmap. This feature is primarily used for making a cluster span across a WAN link and use CTDB as a WAN-accelerator.</p><p>Please see the REMOTE CLUSTER NODES section in <b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7) for more information.</p>
<p>Default: true</p> <p>script log level = <i>LOGLEVEL</i></p>
<p>This option sets the debug level of event script output to LOGLEVEL.</p><p>See the DEBUG LEVELS section in <b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7) for more information.</p>
<p>Default: ERROR</p> <h2>FILES</h2>
<p>/etc/ctdb/ctdb.conf</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ctdbd/">ctdbd</a></b>(1), <b><a href="/docs/linux/man/1-onnode/">onnode</a></b>(1), <b>ctdb.sysconfig</b>(5), <b>ctdb-script.options</b>(5), <b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7), <b><a href="/docs/linux/man/7-ctdb-tunables/">ctdb-tunables</a></b>(7), <b>http://ctdb.samba.org/</b></p> <h2>AUTHOR</h2>
<p>This documentation was written by Amitay Isaacs, Martin Schwenke</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2007 Andrew Tridgell, Ronnie Sahlberg <br/>
</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see <b>http://www.gnu.org/licenses</b>.</p>
