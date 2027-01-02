---
title: "pyzord(1)"
name: "pyzord"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyzord/"
description: "pyzord – spam-catcher using a collaborative filtering network"
---

<p>pyzord – spam-catcher using a collaborative filtering network</p> <h2>SYNOPSIS</h2>
<pre><code>pyzord [options]</code></pre><h2>DESCRIPTION</h2>
<p>Listen for and process incoming Pyzor connections.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-n</b> NICE, <b>--nice</b>=<i>NICE</i></dt> 
<dd>'nice' level</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>enable debugging output</dd> 
<dt><b>--homedir</b>=<i>HOMEDIR</i></dt> 
<dd>configuration directory</dd> 
<dt><b>-a</b> LISTENADDRESS, <b>--address</b>=<i>LISTENADDRESS</i></dt> 
<dd>listen on this IP</dd> 
<dt><b>-p</b> PORT, <b>--port</b>=<i>PORT</i></dt> 
<dd>listen on this port</dd> 
<dt><b>-e</b> ENGINE, <b>--database-engine</b>=<i>ENGINE</i></dt> 
<dd>select database backend</dd> 
<dt><b>--dsn</b>=<i>DIGESTDB</i></dt> 
<dd>data source name (filename for gdbm, host,user,password,database,table for MySQL)</dd> 
<dt><b>--gevent</b>=<i>GEVENT</i></dt> 
<dd>set to true to use the gevent library</dd> 
<dt><b>--threads</b>=<i>THREADS</i></dt> 
<dd>set to true if multi-threading should be used (this may not apply to all engines)</dd> 
<dt><b>--max-threads</b>=<i>MAXTHREADS</i></dt> 
<dd>the maximum number of concurrent threads (defaults to 0 which is unlimited)</dd> 
<dt><b>--processes</b>=<i>PROCESSES</i></dt> 
<dd>set to true if multi-processing should be used (this may not apply to all engines)</dd> 
<dt><b>--max-processes</b>=<i>MAXPROCESSES</i></dt> 
<dd>the maximum number of concurrent processes (defaults to 40)</dd> 
<dt><b>--db-connections</b>=<i>DBCONNECTIONS</i></dt> 
<dd>the number of db connections that will be kept by the server. This only applies if threads are used. Defaults to 0 which means a new connection is used for every thread. (this may not apply all engines)</dd>
</dl>
<p><b>--pre-fork</b>=<i>PREFORK</i></p>
<dl> 
<dt><b>--password-file</b>=<i>PASSWDFILE</i></dt> 
<dd>name of password file</dd> 
<dt><b>--access-file</b>=<i>ACCESSFILE</i></dt> 
<dd>name of ACL file</dd> 
<dt><b>--cleanup-age</b>=<i>CLEANUPAGE</i></dt> 
<dd>time before digests expire (in seconds)</dd> 
<dt><b>--log-file</b>=<i>LOGFILE</i></dt> 
<dd>name of the log file</dd> 
<dt><b>--usage-log-file</b>=<i>USAGELOGFILE</i></dt> 
<dd>name of the usage log file</dd> 
<dt><b>--pid-file</b>=<i>PIDFILE</i></dt> 
<dd>save the pid in this file after the server is daemonized</dd> 
<dt><b>--forward-client-homedir</b>=<i>FORWARDCLIENTHOMEDIR</i></dt> 
<dd>Specify a pyzor client configuration directory to forward received digests to a remote pyzor server</dd> 
<dt><b>--detach</b>=<i>DETACH</i></dt> 
<dd>daemonizes the server and redirects any output to the specified file</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version and exit</dd>
</dl>
