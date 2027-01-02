---
title: "supfilesrv(8)"
name: "supfilesrv"
section: "8"
letter: "s"
url: "/docs/linux/man/8-supfilesrv/"
description: "supfilesrv, supscan – sup server processes"
---

<p>supfilesrv, supscan – sup server processes</p> <h2>SYNOPSIS</h2>
<pre><code>supfilesrv [ -4 ] [ -6 ] [ -d ] [ -l ] [ -q ] [ -N ] [ -P ] [ -C MaxChildren ]
supscan [ -v ] [ -s ] [ collection ] [ basedir ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Supfilesrv</i> is the server processes used to interact with <i>sup</i> client processes via the IP/TCP network protocol. This server normally is expected to be running on server machines at all times. Each machine with files of interest to users on other machines is expected to be a file server and should run <i>supfilesrv.</i></p>
<p>A file server machine will service requests for both &quot;private&quot; and &quot;system&quot; file collections. No special action is necessary to support private collections, as the client user is expected to supply all necessary information. For system collections, if the base directory is not the default (see FILES below), an entry must be put into the directory list file; this entry is a single text line containing the name of the collection, one or more spaces, and the name of the base directory for that collection.</p>
<p>Each collection should have an entry in the host list file; this entry is a single text line containing the name of the collection, one or more spaces, and the name of the host machine acting as file server for that collection.</p>
<p>Details of setting up a file collection for the file server are described in the manual entry for <i>sup(1).</i></p>
<p><i>Supfilesrv</i> generally runs as a network server process that listens for connections, and for each connection (double-)forks a process to handle the interaction with the client. However, with the -d flag, no forking will take place: the server will listen for a network connection, handle it, and exit. This is useful for debugging the servers in &quot;live&quot; mode rather than as daemons.</p>
<p>For debugging purposes, the -P &quot;debugging ports&quot; flag can be used. It will cause the selection of an alternate, non-privileged set of TCP ports instead of the usual ports, which are reserved for the active server processes. The -N &quot;network debugging&quot; flag can be used to produce voluminous messages describing the network communication progress and status. The more -N switches that you use the more output you get. Use 3 (separated by spaces: -N -N -N) to get a complete record of all network messages. Log messages are printed by <i>syslog</i> on <i>daemon.log .</i> To suppress log messages, the -q &quot;quiet&quot; flag can be used.</p>
<p><i>supfilesrv</i> uses libwrap style access control (the /etc/hosts.allow and /etc/hosts.deny files) with service name &quot;supfilesrv&quot;. The -l &quot;log&quot; flag turn on loggin of accepted connections (denied connections are always logged).</p>
<p>Normally the <i>supfilesrv</i> will only respond to 3 requests simultaneously, forking a child process for each client. If it gets additional requests it will respond with the error FSSETUPBUSY. The -C MaxChildren switch can be used to increase (or decrease) this number.</p>
<p><i>supfilesrv</i> listens to IPv4 listening socket by default. With the -6 flag, it will listen to IPv6 listening socket. For dual stack support you will want to run two instances of <i>supfilesrv.</i></p>
 <h2>SUPSCAN</h2>
<p>It is possible to pre-compile a list of the files in a collection to make <i>supfilesrv</i> service that collection much faster. This can be done by running <i>supscan</i> on the desired collection on the repository machine. This produces a list of all the files in the collection at the time of the <i>supscan;</i> subsequent upgrades will be based on this list of files rather than actually scanning the disk at the time of the upgrade. Of course, the upgrade will consequently bring the client machine up to the status of the repository machine as of the time of the <i>supscan</i> rather than as of the time of the upgrade; hence, if <i>supscan</i> is used, it should be run periodically on the collection. This facility is useful for extremely large file collections that are upgraded many times per day, such as the CMU UNIX system software. The &quot;verbose&quot; flag <i>-v</i> will cause <i>supscan</i> to produce output messages as it scans the files in the collection. The &quot;system&quot; flag <i>-s</i> will cause <i>supscan</i> to scan all system collections residing on the current host. The <i>basedir</i> parameter must be specified if the collection is a private collection whose base directory is not the default.</p> <h2>FILES</h2>
<dl> 
<dt>/usr</dt> 
<dd>default base directory for a collection</dd> 
<dt>/etc/supfiles/coll.dir</dt> 
<dd>base directory list for system collections</dd> 
<dt>/etc/supfiles/coll.host</dt> 
<dd>host name list for system collections</dd> 
<dt>&lt;base-directory&gt;/sup/&lt;collection&gt;/*</dt> 
<dd>files used by file server (see <i>sup(1))</i></dd> 
<dt>&lt;base-directory&gt;/sup/&lt;collection&gt;/list</dt> 
<dd>list file used by <i>supscan</i> to create file list</dd> 
<dt>&lt;base-directory&gt;/sup/&lt;collection&gt;/scan</dt> 
<dd>file list created by <i>supscan</i> from list file</dd>
</dl> <h2>SEE ALSO</h2>
<p>sup(1) <a href="/docs/linux/man/5-hosts_access/">hosts_access</a>(5) <a href="/docs/linux/man/5-hosts_options/">hosts_options</a>(5) <br/> <i>The SUP Software Upgrade Protocol,</i> S. A. Shafer, CMU Computer Science Dept., 1985.</p> <h2>DIAGNOSTICS</h2>
<p>The file server places log messages on the standard and diagnostic output files. The process name and process id number generally accompany each message for diagnostic purposes.</p> <h2>HISTORY</h2>
<dl> 
<dt>31-July-92 Mary Thompson (mrt) at Carnegie Mellon University</dt> 
<dd>Removed references to supnameserver which has not existed for a long time. Update a few file names. Added -C switch.</dd> 
<dt>21-May-87 Glenn Marcy (gm0w) at Carnegie-Mellon University</dt> 
<dd>Updated documentation for 4.3; changed /usr/cmu to /usr/cs.</dd> 
<dt>15-Jan-86 Glenn Marcy (gm0w) at Carnegie-Mellon University</dt> 
<dd>Updated documentation; -s switch to supscan.</dd> 
<dt>23-May-85 Steven Shafer (sas) at Carnegie-Mellon University</dt> 
<dd>Supscan created and documented; also -N flag.</dd> 
<dt>04-Apr-85 Steven Shafer (sas) at Carnegie-Mellon University</dt> 
<dd>Created.</dd>
</dl>
