---
title: "mfschunkserver.cfg(5)"
name: "mfschunkserver-cfg"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mfschunkserver-cfg/"
description: "mfschunkserver.cfg – main configuration file for mfschunkserver"
---

<p>mfschunkserver.cfg – main configuration file for <b>mfschunkserver</b></p> <h2>DESCRIPTION</h2>
<p>The file <b>mfschunkserver.cfg</b> contains configuration of MooseFS chunkserver process.</p> <h2>SYNTAX</h2>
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
<dd>name of process to place in syslog messages; default is mfschunkserver</dd> 
<dt><b>LOCK_MEMORY</b></dt> 
<dd>whether to perform mlockall() to avoid swapping out mfschunkserver process; default is 0, i.e. no</dd> 
<dt><b>LIMIT_GLIBC_MALLOC_ARENAS</b></dt> 
<dd>limit malloc arenas to given value - prevents server from using huge amount of virtual memory (Linux only, default is 4)</dd> 
<dt><b>DISABLE_OOM_KILLER</b></dt> 
<dd>disable out of memory killer (Linux only, default is 1)</dd> 
<dt><b>NICE_LEVEL</b></dt> 
<dd>nice level to run daemon with; default is -19; note: process must be started as root to increase priority, if setting of priority fails, process retains the nice level it started with</dd> 
<dt><b>FILE_UMASK</b></dt> 
<dd>set default umask for group and others (user has always 0); default is 027 - block write for group and block all for others</dd> 
<dt><b>DATA_PATH</b></dt> 
<dd>where to store daemon lock file</dd> 
<dt><b>ALLOW_STARTING_WITH_INVALID_DISKS</b></dt> 
<dd>when set to one chunkserver will not abort start even when incorrect entries are found in 'mfshdd.cfg' file; default is 0 (do not start with invalid entries)</dd> 
<dt><b>CAN_USE_MMAP</b></dt> 
<dd>using mmap for allocation can slightly reduce ram usage and give a silight performance boost, but on certain architectures/kernels can lead to problems - especially on architectures with more than one physical CPU; default is 0</dd>
</dl> <h3>RUNTIME OPTIONS</h3>
<p>Changes in this section require only process reload.</p>
<dl> 
<dt><b>HDD_CONF_FILENAME</b></dt> 
<dd>alternate location/name of <b>mfshdd.cfg</b> file</dd> 
<dt><b>HDD_TEST_SPEED</b></dt> 
<dd>Speed of background chunk tests in MB/s per disk (formally entry defined in <b>mfshdd.cfg</b>). Value can be given as a decimal number; default is 1.0</dd> 
<dt><b>HDD_MIN_TEST_INTERVAL</b></dt> 
<dd>prevents from testing chunk integrity when last I/O (including test) was performed less than HDD_MIN_TEST_INTERVAL ago; default is 1 day; for value formatting see TIME</dd> 
<dt><b>HDD_FADVISE_MIN_TIME</b></dt> 
<dd>If possible use posix_fadvise(POSIX_DONTNEED) after each chunk test (but only if last I/O operation was performed more than HDD_FADVISE_MIN_TIME ago). Using zero will always perform posix_fadvise (flush cache) and using negative value will never flush cache after tests. This setting is valid only for systems that support posix_fadivise; default is 1 day; for value formatting see TIME</dd> 
<dt><b>HDD_LEAVE_SPACE_DEFAULT</b></dt> 
<dd>how much space should be left unused on each hard drive; number format: [0-9]*([.][0-9]*)?([kMGTPE]|[KMGTPE]i)?B? ; default is 256MiB; examples: 0.5GB, .5G, 2.56GiB, 1256M etc.</dd> 
<dt><b>HDD_REBALANCE_UTILIZATION</b></dt> 
<dd>percent of total work time the chunkserver is allowed to spend on hdd space rebalancing; default is 20</dd> 
<dt><b>HDD_HIGH_SPEED_REBALANCE_LIMIT</b></dt> 
<dd>maximum simultaneous writes per disk in high speed disk rebalance (0 means use standard rebalance; default is 0)</dd> 
<dt><b>HDD_ERROR_TOLERANCE_COUNT</b>, <b>HDD_ERROR_TOLERANCE_PERIOD</b></dt> 
<dd>how many i/o errors (COUNT) to tolerate in given amount of seconds (PERIOD) on a single hard drive; if the number of errors exceeds this setting, the offending hard drive will be marked as damaged; defaults are 2 and 600</dd> 
<dt><b>HDD_FSYNC_BEFORE_CLOSE</b></dt> 
<dd>enables/disables fsync before chunk closing; default is 0 (off)</dd> 
<dt><b>HDD_SPARSIFY_ON_WRITE</b></dt> 
<dd>enables/disables sparsification (skip leading and trailing zeroz) during writing new block; default is 1 (on)</dd> 
<dt><b>HDD_RR_CHUNK_COUNT</b></dt> 
<dd>how many chunks should be created in one directory before moving to the next one; higher values are better with most OSes caching algorithms, low values lead to more even chunk distribution; default is 10000 which works best in most cases</dd> 
<dt><b>HDD_KEEP_DUPLICATES_HOURS</b></dt> 
<dd>how many hours duplicate chunks should be kept before deleting (default is one week); changing this value and reloading will reset the counter; for value formatting see TIME</dd> 
<dt><b>WORKERS_MAX</b>, <b>WORKERS_MAX_IDLE</b></dt> 
<dd>maximum number of active workers and maximum number of idle workers; defaults are 250 and 40</dd> 
<dt><b>SYSLOG_MIN_LEVEL</b></dt> 
<dd>minimum level of messages that will be reported by chunkserver; levels in order of importance: ERROR, WARNING, NOTICE, INFO, DEBUG (default is INFO)</dd> 
<dt><b>SYSLOG_ELEVATE_TO</b></dt> 
<dd>reported messages of level lower than set by this option will be elevated to this level (i.e. if <b>SYSLOG_MIN_LEVEL</b> is set to DEBUG and <b>SYSLOG_ELEVATE_TO</b> is set to NOTICE, all INFO and DEBUG messages will be sent to syslog as NOTICE ; default is NOTICE)</dd>
</dl> <h3>MASTER CONNECTION OPTIONS</h3>
<p>Changes in this section require only process reload.</p>
<dl> 
<dt><b>LABELS</b></dt> 
<dd>labels string defined as a set of letters (case insensitive) separated by coma or semicolon; default is empty - no labels</dd> 
<dt><b>BIND_HOST</b></dt> 
<dd>local address to use for master connections; default is *, i.e. default local address</dd> 
<dt><b>MASTER_HOST</b></dt> 
<dd>MooseFS master host, IP is allowed only in single-master installations; default is mfsmaster</dd> 
<dt><b>MASTER_PORT</b></dt> 
<dd>MooseFS master command port; default is 9420</dd> 
<dt><b>MASTER_CONTROL_PORT</b></dt> 
<dd>(pro only) MooseFS master control port; default is 9419</dd> 
<dt><b>MASTER_TIMEOUT</b></dt> 
<dd>timeout in seconds for master connections (if not 0); If this value is zero then chunkserver sets it initially to 10 and asks master for this value. default is 0 (ask master).</dd> 
<dt><b>MASTER_RECONNECTION_DELAY</b></dt> 
<dd>delay in seconds before trying to reconnect to master after disconnection (default is 5)</dd> 
<dt><b>AUTH_CODE</b></dt> 
<dd>authentication string (used only when master requires authorization)</dd> 
<dt><b>CHUNKS_PER_REGISTER_PACKET</b></dt> 
<dd>maximum number of chunks system will try to put in a single register message (default is 1000, limits 100-10000)</dd>
</dl> <h3>CLIENTS CONNECTION OPTIONS</h3>
<p>Changes in this section require only process reload.</p>
<dl> 
<dt><b>CSSERV_LISTEN_HOST</b></dt> 
<dd>IP address to listen on for client (mount) connections (<b>*</b> means any)</dd> 
<dt><b>CSSERV_LISTEN_PORT</b></dt> 
<dd>port to listen on for client (mount) connections (default is 9422)</dd>
</dl> <h2>NOTES</h2> <h3>TIME</h3>
<p>For config variables that define time without requiring a single, specific unit, time can be defined as a number of seconds (integer) or a time period in one of two possible formats:</p>
<p>first format: #.#T where T is one of: s-seconds, m-minutes, h-hours, d-days or w-weeks; fractions of seconds will be rounded to full seconds</p>
<p>second format: #w#d#h#m#s, any number of definitions can be omitted, but the remaining definitions must be in order (so #d#m is still a valid definition, but #m#d is not); ranges: s,m: 0 to 59, h: 0 to 23, d: 0 t o 6, w is unlimited and the first definition is also always unlimited (i.e. for #d#h#m d will be unlimited)</p>
<p>Notice! For variable <b>HDD_KEEP_DUPLICATES_HOURS</b> only h,d and w time units are accepted and a value without a time unit is treated as hours; fractions are rounded to full hours.</p>
<p>Examples:</p>
<p>1.5h is the same as 1h30m, is the same as 90m, is the same as 5400s, is the same as 5400</p>
<p>2.5d is the same as 2d12h, is the same as 60h; 1d36h is not a valid time period (h is not the first definition, so it is bound by range 0 to 23)</p>
<p>1.03m is the same as 62s (61.8 seconds will be rounded up to 62)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfschunkserver</b>(8), <b>mfshdd.cfg</b>(5)</p>
