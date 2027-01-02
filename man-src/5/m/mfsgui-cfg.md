---
title: "mfsgui.cfg(5)"
name: "mfsgui-cfg"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mfsgui-cfg/"
description: "mfsgui.cfg – main configuration file for mfsgui"
---

<p>mfsgui.cfg – main configuration file for <b>mfsgui</b></p> <h2>DESCRIPTION</h2>
<p>The file <b>mfsgui.cfg</b> contains configuration of MooseFS GUI server process.</p> <h2>SYNTAX</h2>
<p>Syntax is:</p>
<dl> 
<dt><i>OPTION</i><b> = </b><i>VALUE</i></dt> 

</dl>
<p>Lines starting with <b>#</b> character are ignored as comments.</p> <h3>STARTUP OPTIONS</h3>
<p>Changes in this section require process restart.</p>
<dl> 
<dt><b>WORKING_USER</b></dt> 
<dd>user to run daemon as</dd> 
<dt><b>WORKING_GROUP</b></dt> 
<dd>group to run daemon as; optional value - if empty then default user group will be used</dd> 
<dt><b>SYSLOG_IDENT</b></dt> 
<dd>name of process to place in syslog messages; default is mfsgui</dd> 
<dt><b>LOCK_MEMORY</b></dt> 
<dd>whether to perform mlockall() to avoid swapping out mfsgui process; default is 0, i.e. no</dd> 
<dt><b>DISABLE_OOM_KILLER</b></dt> 
<dd>disable out of memory killer (Linux only, default is 1)</dd> 
<dt><b>NICE_LEVEL</b></dt> 
<dd>nice level to run daemon with; default is -19; note: process must be started as root to increase priority, if setting of priority fails, process retains the nice level it started with</dd> 
<dt><b>FILE_UMASK</b></dt> 
<dd>set default umask for group and others (user has always 0); default is 027 - block write for group and block all for others</dd> 
<dt><b>DATA_PATH</b></dt> 
<dd>where to store daemon lock file</dd>
</dl> <h3>RUNTIME OPTIONS</h3>
<p>Changes in this section require only process reload.</p>
<dl> 
<dt><b>SYSLOG_MIN_LEVEL</b></dt> 
<dd>minimum level of messages that will be reported by chunkserver; levels in order of importance: ERROR, WARNING, NOTICE, INFO, DEBUG (default is INFO)</dd> 
<dt><b>SYSLOG_ELEVATE_TO</b></dt> 
<dd>reported messages of level lower than set by this option will be elevated to this level (i.e. if <b>SYSLOG_MIN_LEVEL</b> is set to DEBUG and <b>SYSLOG_ELEVATE_TO</b> is set to NOTICE, all INFO and DEBUG messages will be sent to syslog as NOTICE ; default is NOTICE)</dd>
</dl> <h3>CONNECTION OPTIONS</h3>
<p>Changes in this section require only process reload.</p>
<dl> 
<dt><b>GUISERV_LISTEN_HOST</b></dt> 
<dd>IP address to listen on for incoming http connections (<b>*</b> means any)</dd> 
<dt><b>GUISERV_LISTEN_PORT</b></dt> 
<dd>port to listen on for incoming http connections</dd> 
<dt><b>GUISERV_TIMEOUT</b></dt> 
<dd>http connection timeout, in seconds (default is 300)</dd>
</dl> <h3>HTTP SERVER OPTIONS</h3>
<p>Changes in this section require only process reload.</p>
<dl> 
<dt><b>ROOT_DIR</b></dt> 
<dd>document root for http server</dd> 
<dt><b>REQUESTS_FILE</b></dt> 
<dd>requests configuration file, absolute path or path relative to the <b>ROOT_DIR</b>; the content of this file should NEVER be modified by the user</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsgui</b>(8)</p>
