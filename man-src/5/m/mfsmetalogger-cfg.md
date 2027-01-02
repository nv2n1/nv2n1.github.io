---
title: "mfsmetalogger.cfg(5)"
name: "mfsmetalogger-cfg"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mfsmetalogger-cfg/"
description: "mfsmetalogger.cfg – configuration file for mfsmetalogger"
---

<p>mfsmetalogger.cfg – configuration file for <b>mfsmetalogger</b></p> <h2>DESCRIPTION</h2>
<p>The file <b>mfsmetalogger.cfg</b> contains configuration of MooseFS metalogger process.</p> <h2>SYNTAX</h2>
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
<dd>group to run daemon as (optional - if empty then default user group will be used)</dd> 
<dt><b>SYSLOG_IDENT</b></dt> 
<dd>name of process to place in syslog messages (default is mfsmetalogger)</dd> 
<dt><b>LOCK_MEMORY</b></dt> 
<dd>whether to perform mlockall() to avoid swapping out mfsmetalogger process (default is 0, i.e. no)</dd> 
<dt><b>LIMIT_GLIBC_MALLOC_ARENAS</b></dt> 
<dd>limit malloc arenas to given value - prevents server from using huge amount of virtual memory (Linux only, default is 4)</dd> 
<dt><b>DISABLE_OOM_KILLER</b></dt> 
<dd>disable out of memory killer (Linux only, default is 1)</dd> 
<dt><b>NICE_LEVEL</b></dt> 
<dd>nice level to run daemon with (default is -19 if possible; note: process must be started as root to increase priority)</dd> 
<dt><b>FILE_UMASK</b></dt> 
<dd>set default umask for group and others; user has always 0; default is 027 - block write for group and block all for others</dd> 
<dt><b>DATA_PATH</b></dt> 
<dd>where to store metadata files</dd>
</dl> <h3>RUNTIME OPTIONS</h3>
<p>Changes in this section require only process reload.</p>
<dl> 
<dt><b>BACK_LOGS</b></dt> 
<dd>number of metadata change log files (default is 50)</dd> 
<dt><b>BACK_META_KEEP_PREVIOUS</b></dt> 
<dd>number of previous metadata files to be kept (default is 3)</dd> 
<dt><b>META_DOWNLOAD_FREQ</b></dt> 
<dd>metadata download frequency in hours (default is 24, at most <b>BACK_LOGS</b>/2)</dd> 
<dt><b>SYSLOG_MIN_LEVEL</b></dt> 
<dd>minimum level of messages that will be reported by matalogger; levels in order of importance: ERROR, WARNING, NOTICE, INFO, DEBUG (default is INFO)</dd> 
<dt><b>SYSLOG_ELEVATE_TO</b></dt> 
<dd>reported messages of level lower than set by this option will be elevated to this level (i.e. if <b>SYSLOG_MIN_LEVEL</b> is set to DEBUG and <b>SYSLOG_ELEVATE_TO</b> is set to NOTICE, all INFO and DEBUG messages will be sent to syslog as NOTICE ; default is NOTICE)</dd>
</dl> <h3>MASTER CONNECTION OPTIONS</h3>
<p>Changes in this section require only process reload.</p>
<dl> 
<dt><b>MASTER_RECONNECTION_DELAY</b></dt> 
<dd>delay in seconds before trying to reconnect to master after disconnection (default is 5)</dd> 
<dt><b>BIND_HOST</b></dt> 
<dd>local address to use for master connections; default is *, i.e. default local address</dd> 
<dt><b>MASTER_HOST</b></dt> 
<dd>address of MooseFS master host to connect with (default is mfsmaster)</dd> 
<dt><b>MASTER_PORT</b></dt> 
<dd>number of MooseFS master port to connect with (default is 9419)</dd> 
<dt><b>MASTER_TIMEOUT</b></dt> 
<dd>timeout (in seconds) for master connections (default is 10)</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmetalogger</b>(8)</p>
