---
title: "mfscli(1)"
name: "mfscli"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mfscli/"
description: "mfscli – GUI's counterpart in TXT mode"
---

<p>mfscli – GUI's counterpart in TXT mode</p> <h2>SYNOPSIS</h2>
<p>mfscli [-jpn28] [-H master_host] [-P master_port] [-f 0..3] -S(IN|IG|IM|LI|IC|IL|MF|MU|CS|MB|HD|EX|MD|MS|MO|OF|AL|RP|SC|PA|QU|MC|CC) [-s separator] [-o order_id [-r]] [-m mode_id] [-i id] [-a master_data_count] [-b master_data_desc] [-c chunkserver_data_count] [-d chunkserver_data_desc]</p><pre><code>mfscli [-pn28] [-H master_host] [-P master_port] [-f 0..3] -C(RC/ip/port|BW/ip/port|M[01]/ip/port|RS/sessionid|TR/ip/port)</code></pre><p>mfscli -h</p><h2>DESCRIPTION</h2>
<p><b>mfscli</b> is a commandline counterpart to MooseFS's GUI interface. All the information available in GUI (except for Charts and Status panes) can be obtained via CLI using different &quot;monitoring options&quot;, chart data can be obtained as text.</p> <h2>OPTIONS</h2> <h3>GENERAL OPTIONS</h3>
<dl> 
<dt><b>-h</b></dt> 
<dd>print help message and exit</dd> 
<dt><b>-j</b></dt> 
<dd>print result in JSON format</dd> 
<dt><b>-p</b></dt> 
<dd>force plain text format on tty devices</dd> 
<dt><b>-n</b></dt> 
<dd>do not resolve ip addresses (default when output device is not tty)</dd> 
<dt><b>-s</b> <i>separator</i></dt> 
<dd>field separator to use in plain text format on tty devices (forces <b>-p</b>)</dd> 
<dt><b>-2</b></dt> 
<dd>force 256-color terminal color codes</dd> 
<dt><b>-8</b></dt> 
<dd>force 8-color terminal color codes</dd> 
<dt><b>-H</b> <i>master_host</i></dt> 
<dd>master address (default: mfsmaster)</dd> 
<dt><b>-P</b> <i>master_port</i></dt> 
<dd>master client port (default: 9421)</dd> 
<dt><b>-f</b> <b>0</b>..<b>3</b></dt> 
<dd>set frame charset to be displayed as table frames in ttymode;</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>simple ascii frames '+','-','|' (default)</dd> 
<dt>1</dt> 
<dd>thick unicode frames</dd> 
<dt>2</dt> 
<dd>thin unicode frames</dd> 
<dt>3</dt> 
<dd>double unicode frames (dos style)</dd>
</dl> <dl> 
<dt><b>-o</b> <i>order_id</i></dt> 
<dd>sort data by column specified by 'order id' (depends on data set)</dd> 
<dt><b>-r</b></dt> 
<dd>reverse sort order</dd> 
<dt><b>-m</b> <i>mode_id</i></dt> 
<dd>show data specified by 'mode id' (depends on data set)</dd> 
<dt><b>-i</b> <i>id</i></dt> 
<dd>sessionid for <b>-SOF</b> or inode for <b>-SAL</b></dd> 
<dt><b>-a</b> <i>master_data_count</i></dt> 
<dd>how many master data charts entries (-SMC) should be shown</dd> 
<dt><b>-b</b> <i>master_data_desc</i></dt> 
<dd>define master data charts (-SMC) columns; prefix with '+' for raw data, (pro only) prefix with 'ip:[port:]' for server choice (by default leader master will be used); use 'all' as a chart name for all available charts</dd> 
<dt><b>-c</b> <i>chunkserver_data_count</i></dt> 
<dd>how many chunkserver data charts (-SCC) entries should be shown</dd> 
<dt><b>-d</b> <i>chunkserver_data_desc</i></dt> 
<dd>define chunkserver data charts (-SCC) columns; prefix with '+' for raw data, prefix with 'ip:[port:]' for server choice (by default all servers will be used); use 'all' as a chart name for all available charts</dd>
</dl> <h3>MONITORING OPTIONS</h3>
<dl> 
<dt><b>-SIN</b></dt> 
<dd>show full master info (includes: SIG, SIM, SLI, SIC, SIL, SMF, SMU)</dd> 
<dt><b>-SIG</b></dt> 
<dd>show only general cluster summary</dd> 
<dt><b>-SIM</b></dt> 
<dd>show only masters states</dd> 
<dt><b>-SLI</b></dt> 
<dd>(pro only) show only licence info</dd> 
<dt><b>-SIC</b></dt> 
<dd>show only chunks info (target/current redundancy level matrices)</dd> 
<dt><b>-SIL</b></dt> 
<dd>show only self-check loops info (with messages)</dd> 
<dt><b>-SMF</b></dt> 
<dd>show only missing chunks/files</dd> 
<dt><b>-SMU</b></dt> 
<dd>show only master memory usage</dd> 
<dt><b>-SCS</b></dt> 
<dd>show connected chunk servers</dd> 
<dt><b>-SMB</b></dt> 
<dd>show connected metadata backup servers</dd> 
<dt><b>-SHD</b></dt> 
<dd>show hdd data</dd> 
<dt><b>-SEX</b></dt> 
<dd>show exports</dd> 
<dt><b>-SMD</b></dt> 
<dd>show mounts details (includes: SMS, SMO, SOF, SAL)</dd> 
<dt><b>-SMS</b></dt> 
<dd>show only active mounts</dd> 
<dt><b>-SMO</b></dt> 
<dd>show only operation counters</dd> 
<dt><b>-SOF</b></dt> 
<dd>show only open files</dd> 
<dt><b>-SAL</b></dt> 
<dd>show only acquired locks</dd> 
<dt><b>-SRP</b></dt> 
<dd>show redundancy policy (includes: SSC, SPA)</dd> 
<dt><b>-SSC</b></dt> 
<dd>show storage classes</dd> 
<dt><b>-SPA</b></dt> 
<dd>show patterns overrides</dd> 
<dt><b>-SQU</b></dt> 
<dd>show quota info</dd> 
<dt><b>-SMC</b></dt> 
<dd>show master charts data (use with -a and -b)</dd> 
<dt><b>-SCC</b></dt> 
<dd>show chunkserver charts data (use with -c and -d)</dd>
</dl> <h3>AVAILABLE MASTER CHART DATA COLUMNS (-SMC)</h3>
<dl> 
<dt>ucpu</dt> 
<dd>User cpu usage</dd> 
<dt>scpu</dt> 
<dd>System cpu usage</dd> 
<dt>delete,del</dt> 
<dd>Number of chunk deletion attempts</dd> 
<dt>replicate,rep,repl</dt> 
<dd>Number of chunk replication attempts</dd> 
<dt>statfs</dt> 
<dd>Number of statfs operations</dd> 
<dt>getattr</dt> 
<dd>Number of getattr operations</dd> 
<dt>setattr</dt> 
<dd>Number of setattr operations</dd> 
<dt>lookup</dt> 
<dd>Number of lookup operations</dd> 
<dt>mkdir</dt> 
<dd>Number of mkdir operations</dd> 
<dt>rmdir</dt> 
<dd>Number of rmdir operations</dd> 
<dt>symlink</dt> 
<dd>Number of symlink operations</dd> 
<dt>readlink</dt> 
<dd>Number of readlink operations</dd> 
<dt>mknod</dt> 
<dd>Number of mknod operations</dd> 
<dt>unlink</dt> 
<dd>Number of unlink operations</dd> 
<dt>rename</dt> 
<dd>Number of rename operations</dd> 
<dt>link</dt> 
<dd>Number of link operations</dd> 
<dt>readdir</dt> 
<dd>Number of readdir operations</dd> 
<dt>open</dt> 
<dd>Number of open operations</dd> 
<dt>readchunk</dt> 
<dd>Number of chunk_read operations</dd> 
<dt>writechunk</dt> 
<dd>Number of chunk_write operations</dd> 
<dt>memoryrss,memrss,rmem,mem</dt> 
<dd>Resident memory usage</dd> 
<dt>prcvd</dt> 
<dd>Received packets</dd> 
<dt>psent</dt> 
<dd>Sent packets</dd> 
<dt>brcvd</dt> 
<dd>Received bytes</dd> 
<dt>bsent</dt> 
<dd>Sent bytes</dd> 
<dt>memoryvirt,memvirt,vmem</dt> 
<dd>Virtual memory usage</dd> 
<dt>usedspace</dt> 
<dd>RAW disk space usage</dd> 
<dt>totalspace</dt> 
<dd>RAW disk space connected</dd> 
<dt>create</dt> 
<dd>Number of chunk creation attempts</dd> 
<dt>change</dt> 
<dd>Number of chunk internal operation attempts</dd> 
<dt>delete_ok</dt> 
<dd>Number of successful chunk deletions</dd> 
<dt>delete_err</dt> 
<dd>Number of unsuccessful chunk deletions</dd> 
<dt>replicate_ok</dt> 
<dd>Number of successful chunk replications</dd> 
<dt>replicate_err</dt> 
<dd>Number of unsuccessful chunk replications</dd> 
<dt>create_ok</dt> 
<dd>Number of successful chunk creations</dd> 
<dt>create_err</dt> 
<dd>Number of unsuccessful chunk creations</dd> 
<dt>change_ok</dt> 
<dd>Number of successful chunk internal operations</dd> 
<dt>change_err</dt> 
<dd>Number of unsuccessful chunk internal operations</dd> 
<dt>split_ok</dt> 
<dd>Number of successful chunk split operations</dd> 
<dt>split_err</dt> 
<dd>Number of unsuccessful chunk split operations</dd> 
<dt>fileobjects</dt> 
<dd>Number of file objects</dd> 
<dt>metaobjects</dt> 
<dd>Number of non-file objects (directories,symlinks,etc.)</dd> 
<dt>chunksec8</dt> 
<dd>Total number of chunks stored in EC8 format</dd> 
<dt>chunksec4</dt> 
<dd>Total number of chunks stored in EC4 format</dd> 
<dt>chunkscopy</dt> 
<dd>Total number of chunks stored in COPY format</dd> 
<dt>chregdanger</dt> 
<dd>Number of endangered chunks (mark for removal excluded)</dd> 
<dt>chregunder</dt> 
<dd>Number of undergoal chunks (mark for removal excluded)</dd> 
<dt>challdanger</dt> 
<dd>Number of endangered chunks (mark for removal included)</dd> 
<dt>challunder</dt> 
<dd>Number of undergoal chunks (mark for removal included)</dd> 
<dt>bytesread</dt> 
<dd>Average number of bytes read per second by all clients</dd> 
<dt>byteswrite</dt> 
<dd>Average number of bytes written per second by all clients</dd> 
<dt>read</dt> 
<dd>Number of read operations</dd> 
<dt>write</dt> 
<dd>Number of write operations</dd> 
<dt>fsync</dt> 
<dd>Number of fsync operations</dd> 
<dt>lock</dt> 
<dd>Number of lock operations</dd> 
<dt>snapshot</dt> 
<dd>Number of snapshot operations</dd> 
<dt>truncate</dt> 
<dd>Number of truncate operations</dd> 
<dt>getxattr</dt> 
<dd>Number of getxattr operations</dd> 
<dt>setxattr</dt> 
<dd>Number of setxattr operations</dd> 
<dt>getfacl</dt> 
<dd>Number of getfacl operations</dd> 
<dt>setfacl</dt> 
<dd>Number of setfacl operations</dd> 
<dt>fcreate</dt> 
<dd>Number of file create operations</dd> 
<dt>meta</dt> 
<dd>Number of extra metadata operations (sclass,trashretention,eattr etc.)</dd> 
<dt>delay</dt> 
<dd>(pro only) Master max delay in seconds</dd> 
<dt>servers</dt> 
<dd>Number of all registered chunk servers (both connected and disconnected)</dd> 
<dt>mdservers</dt> 
<dd>Number of disconnected chunk servers that are in maintenance mode</dd> 
<dt>dservers</dt> 
<dd>Number of disconnected chunk servers that are not in maintenance mode</dd> 
<dt>udiff</dt> 
<dd>Difference in space usage percent between the most and least used chunk server</dd> 
<dt>cpu</dt> 
<dd>Total cpu usage (scpu + ucpu)</dd>
</dl> <h3>AVAILABLE CHUNKSERVER CHART DATA COLUMNS (-SCC)</h3>
<dl> 
<dt>ucpu</dt> 
<dd>User cpu usage</dd> 
<dt>scpu</dt> 
<dd>System cpu usage</dd> 
<dt>masterin</dt> 
<dd>Data received from master</dd> 
<dt>masterout</dt> 
<dd>Data sent to master</dd> 
<dt>csrepin</dt> 
<dd>Data received by replicator</dd> 
<dt>csrepout</dt> 
<dd>Data sent by replicator</dd> 
<dt>csservin</dt> 
<dd>Data received by csserv</dd> 
<dt>csservout</dt> 
<dd>Data sent by csserv</dd> 
<dt>hdrbytesr</dt> 
<dd>Bytes read (headers)</dd> 
<dt>hdrbytesw</dt> 
<dd>Bytes written (headers)</dd> 
<dt>hdrllopr</dt> 
<dd>Low level reads (headers)</dd> 
<dt>hdrllopw</dt> 
<dd>Low level writes (headers)</dd> 
<dt>databytesr</dt> 
<dd>Bytes read (data)</dd> 
<dt>databytesw</dt> 
<dd>Bytes written (data)</dd> 
<dt>datallopr</dt> 
<dd>Low level reads (data)</dd> 
<dt>datallopw</dt> 
<dd>Low level writes (data)</dd> 
<dt>hlopr</dt> 
<dd>High level reads</dd> 
<dt>hlopw</dt> 
<dd>High level writes</dd> 
<dt>rtime</dt> 
<dd>Read time</dd> 
<dt>wtime</dt> 
<dd>Write time</dd> 
<dt>repl</dt> 
<dd>Replicate chunk ops</dd> 
<dt>create</dt> 
<dd>Create chunk ops</dd> 
<dt>delete</dt> 
<dd>Delete chunk ops</dd> 
<dt>version</dt> 
<dd>Set version ops</dd> 
<dt>duplicate</dt> 
<dd>Duplicate ops</dd> 
<dt>truncate</dt> 
<dd>Truncate ops</dd> 
<dt>duptrunc</dt> 
<dd>Duptrunc (duplicate+truncate) ops</dd> 
<dt>test</dt> 
<dd>Test chunk ops</dd> 
<dt>load</dt> 
<dd>Server load</dd> 
<dt>memoryrss,memrss,rmem,mem</dt> 
<dd>Resident memory usage</dd> 
<dt>memoryvirt,memvirt,vmem</dt> 
<dd>Virtual memory usage</dd> 
<dt>movels</dt> 
<dd>Low speed move ops</dd> 
<dt>movehs</dt> 
<dd>High speed move ops</dd> 
<dt>split</dt> 
<dd>Split ops</dd> 
<dt>usedspace</dt> 
<dd>Used HDD space in bytes (mark for removal excluded)</dd> 
<dt>totalspace</dt> 
<dd>Total HDD space in bytes (mark for removal excluded)</dd> 
<dt>chunkcount</dt> 
<dd>Number of stored chunks (mark for removal excluded)</dd> 
<dt>tdusedspace</dt> 
<dd>Used HDD space in bytes on disks marked for removal</dd> 
<dt>tdtotalspace</dt> 
<dd>Total HDD space in bytes on disks marked for removal</dd> 
<dt>tdchunkcount</dt> 
<dd>Number of chunks stored on disks marked for removal</dd> 
<dt>copychunks</dt> 
<dd>Number of chunks stored in copy format (all disks)</dd> 
<dt>ec4chunks</dt> 
<dd>Number of chunk parts stored in EC4 format (all disks)</dd> 
<dt>ec8chunks</dt> 
<dd>Number of chunk parts stored in EC8 format (all disks)</dd> 
<dt>hddok</dt> 
<dd>Number of valid folders (hard drives)</dd> 
<dt>hddmfr</dt> 
<dd>Number of folders (hard drives) that are marked for removal</dd> 
<dt>hdddmg</dt> 
<dd>Number of folders (hard drives) that are marked as damaged</dd> 
<dt>udiff</dt> 
<dd>Difference in usage percent between the most and least used disk</dd> 
<dt>cpu</dt> 
<dd>Total cpu usage (scpu + ucpu)</dd>
</dl> <h3>COMMANDS</h3>
<dl> 
<dt><b>-CRC/</b><i>ip</i><b>/</b><i>port</i></dt> 
<dd>remove selected chunkserver from list of active chunkservers</dd> 
<dt><b>-CTR/</b><i>ip</i><b>/</b><i>port</i></dt> 
<dd>temporarily remove selected chunkserver from list of active chunkservers (master elect only)</dd> 
<dt><b>-CBW/</b><i>ip</i><b>/</b><i>port</i></dt> 
<dd>send selected chunkserver back to work state (from grace state)</dd> 
<dt><b>-CM1/</b><i>ip</i><b>/</b><i>port</i></dt> 
<dd>switch selected chunkserver to maintenance mode</dd> 
<dt><b>-CM0/</b><i>ip</i><b>/</b><i>port</i></dt> 
<dd>switch selected chunkserver to standard mode (from maintenance mode)</dd> 
<dt><b>-CRS/</b><i>sessionid</i></dt> 
<dd>remove selected session</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>mfscli -SIC -2</b></dt> 
<dd>shows table with chunk state matrix (number of chunks for each combination of valid copies and goal set by user) using extended terminal colors (256-colors)</dd> 
<dt><b>mfscli -SCS -f 1</b></dt> 
<dd>shows table with all chunkservers using unicode thick frames</dd> 
<dt><b>mfscli -SMS -p -s ','</b></dt> 
<dd>shows current sessions (mounts) using plain text format and coma as a separator</dd> 
<dt><b>mfscli -SOF -i 123</b></dt> 
<dd>shows files open by processes using session (mount) with id 123</dd> 
<dt><b>mfscli -SMC -a 10 -b cpu,memoryrss,delete,replicate</b></dt> 
<dd>shows master cpu usage, amount of resident memory used by master, number of chunk deletions and number of chunk replications during last ten minutes</dd> 
<dt><b>mfscli -SCC -c 15 -d 192.168.1.10:9422:cpu,192.168.1.11:9422:cpu</b></dt> 
<dd>shows cpu usage of chunkservers located on machines with IP 192.168.1.10 and 192.168.1.11 during last fifteen minutes</dd> 
<dt><b>mfscli -SCC -d $(mfscli -SCS -p -s ',' | grep '^chunk' | awk -F ',' 'BEGIN {s=&quot;&quot;} {printf &quot;%s%s:%s:mem&quot;,s,$2,$3 ; s=&quot;,&quot;}')</b></dt> 
<dd>shows resident memory usage of all connected chunkservers (old mfscli - before version 4.32.2)</dd> 
<dt><b>mfscli -SCC -d mem</b></dt> 
<dd>shows resident memory usage of all connected chunkservers (current mfscli)</dd> 
<dt><b>mfscli -SIN -j</b></dt> 
<dd>prints basic infos in JSON format</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmaster</b>(8)</p>
