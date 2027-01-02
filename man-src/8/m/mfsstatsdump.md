---
title: "mfsstatsdump(8)"
name: "mfsstatsdump"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mfsstatsdump/"
description: "mfsstatsdump – dump usage data from master stats file in csv or png format"
---

<p>mfsstatsdump – dump usage data from master stats file in csv or png format</p> <h2>SYNOPSIS</h2>
<pre><code>mfsstatsdump -f fields [-i stats_file] [-r range] [-s separator] [-p png_filename [-x chart_width] [-y chart_height]] [-hHd]</code></pre><h2>DESCRIPTION</h2>
<p><b>mfsstatsdump</b> dumps usage data from master stats file. These are the same data sets that are used to make GUI charts. Output can be either in text format (csv) or in graphical format (png). That means <b>-p</b>, <b>-x</b> and <b>-y</b> options are mutually exclusive with <b>-h</b>, <b>-H</b> and <b>-d</b> options.</p>
<p>MooseFS master server saves the stats file in the <b>DATA_PATH</b> directory - see <b>mfsmaster.cfg</b>(5)</p> <h3>OUTPUT</h3>
<p>Text output - text (csv) file where first column is a timestamp (or date if <b>-d</b> option was specified), the following column are what was specified with the <b>-f</b> options, formatted according to used options (none, <b>-s</b> and <b>-h</b> or <b>-H</b>)</p>
<p>Graphical output - one png file with a chart is created for every field specified with the <b>-f</b> option, according to the naming scheme declared with the <b>-p</b> option. Size may be adjusted with <b>-x</b> and <b>-y</b> options.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>field names separated by ',' (see FIELDS section); at least one field is mandatory; if an asterisk (*) is used, all fields are dumped</dd> 
<dt><b>-i</b></dt> 
<dd>name of mfs binary stats file (default: <i>default_data_path</i>/stats.mfs)</dd> 
<dt><b>-r</b></dt> 
<dd>range type: 0 - short range (minute) 1 - medium range (6 minutes) 2 - long range (30 minutes) 3 - very long range (day)</dd> 
<dt><b>-s</b></dt> 
<dd>specify column separator (default: tabulator)</dd> 
<dt><b>-p</b></dt> 
<dd>optional PNG filename (field name will be added before .png; YYYY -&gt; YYYY_FIELD.png, YYYY.png -&gt; YYYY_FIELD.png)</dd> 
<dt><b>-x</b></dt> 
<dd>PNG chart width (default: 1600)</dd> 
<dt><b>-y</b></dt> 
<dd>PNG chart height (should be divisible by 20 - if not then it will be adjusted; default:320)</dd> 
<dt><b>-h</b></dt> 
<dd>&quot;human-readable&quot; numbers using base 2 prefixes (IEC 60027)</dd> 
<dt><b>-H</b></dt> 
<dd>&quot;human-readable&quot; numbers using base 10 prefixes (SI)</dd> 
<dt><b>-d</b></dt> 
<dd>show timestamps in YYYY-MM-DD HH:MM format</dd>
</dl> <h3>FIELDS</h3>
<dl> 
<dt>ucpu</dt> 
<dd>User cpu usage</dd> 
<dt>scpu</dt> 
<dd>System cpu usage</dd> 
<dt>cpu</dt> 
<dd>Total cpu usage (in csv sum of scpu and ucpu, in png shows both in different colors)</dd> 
<dt>delete</dt> 
<dd>Number of chunk deletions</dd> 
<dt>replicate</dt> 
<dd>Number of chunk replications</dd> 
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
<dt>read</dt> 
<dd>Number of read operations</dd> 
<dt>write</dt> 
<dd>Number of write operations</dd> 
<dt>prcvd</dt> 
<dd>Received packets</dd> 
<dt>psent</dt> 
<dd>Sent packets</dd> 
<dt>brcvd</dt> 
<dd>Received bytes</dd> 
<dt>bsent</dt> 
<dd>Sent bytes</dd> 
<dt>memoryrss</dt> 
<dd>Resident memory usage</dd> 
<dt>memoryvirt</dt> 
<dd>Virtual memory usage</dd> 
<dt>mem</dt> 
<dd>Total memory usage (in csv is the same as memoryvirt, in png shows both memoryrss and memoryvirt using two colors)</dd> 
<dt>usedspace</dt> 
<dd>Used raw disk space</dd> 
<dt>totalspace</dt> 
<dd>Total raw disk space</dd> 
<dt>space</dt> 
<dd>Total raw disk space (in csv the same as totalspace, in png shows both usedspace and totalspace using two colors)</dd> 
<dt>readchunk</dt> 
<dd>Number of chunk_read operations</dd> 
<dt>writechunk</dt> 
<dd>Number of chunk_write operations</dd> 
<dt>create</dt> 
<dd>Number of chunk creation attempts</dd> 
<dt>change</dt> 
<dd>Number of chunk internal operation attempts</dd> 
<dt>delete_ok</dt> 
<dd>Number of successful chunk deletions</dd> 
<dt>delete_err</dt> 
<dd>Number of unsuccessful chunk deletions</dd> 
<dt>delete_stat</dt> 
<dd>Sum of successful and unsuccessful chunk deletions (in png shows both delete_ok and delete_err using two colors)</dd> 
<dt>replicate_ok</dt> 
<dd>Number of successful chunk replications</dd> 
<dt>replicate_err</dt> 
<dd>Number of unsuccessful chunk replications</dd> 
<dt>replicate_stat</dt> 
<dd>Sum of successful and unsuccessful chunk replications (in png shows both replicate_ok and replicate_err using two colors)</dd> 
<dt>create_ok</dt> 
<dd>Number of successful chunk creations</dd> 
<dt>create_err</dt> 
<dd>Number of unsuccessful chunk creations</dd> 
<dt>create_stat</dt> 
<dd>Sum of successful and unsuccessful chunk creations (in png shows both create_ok and create_err using two colors)</dd> 
<dt>change_ok</dt> 
<dd>Number of successful chunk internal operations</dd> 
<dt>change_err</dt> 
<dd>Number of unsuccessful chunk internal operations</dd> 
<dt>change_stat</dt> 
<dd>Sum of successful and unsuccessfulchunk internal operations (in png shows both change_ok and change_err using two colors)</dd> 
<dt>split_ok</dt> 
<dd>Number of successful chunk split operations</dd> 
<dt>split_err</dt> 
<dd>Number of unsuccessful chunk split operations</dd> 
<dt>split_stat</dt> 
<dd>Sum of successful and unsuccessful chunk split operations (in png shows both split_ok and split_err using two colors)</dd> 
<dt>fileobjects</dt> 
<dd>Number of file objects</dd> 
<dt>metaobjects</dt> 
<dd>Number of non-file objects (directories,symlinks,etc.)</dd> 
<dt>objects</dt> 
<dd>Number of all objects (in png shows both fileobjects and metaobjects using two colors)</dd> 
<dt>chunksec8</dt> 
<dd>Total number of chunks stored in EC8 format</dd> 
<dt>chunksec4</dt> 
<dd>Total number of chunks stored in EC4 format</dd> 
<dt>chunkscopy</dt> 
<dd>Total number of chunks stored in COPY format</dd> 
<dt>chunks</dt> 
<dd>Total number of chunks stored in any format (in png shows chunksec8, chunksec4 and chunkscopy using three colors)</dd> 
<dt>chregdanger</dt> 
<dd>Number of endangered chunks (mark for removal excluded)</dd> 
<dt>chregunder</dt> 
<dd>Number of undergoal chunks (mark for removal excluded)</dd> 
<dt>regunder</dt> 
<dd>Number of endangered and undergoal chunks (mark for removal excluded, in png shows chregdanger and chregunder using two colors)</dd> 
<dt>challdanger</dt> 
<dd>Number of endangered chunks (mark for removal included)</dd> 
<dt>challunder</dt> 
<dd>Number of undergoal chunks (mark for removal included)</dd> 
<dt>allunder</dt> 
<dd>Number of endangered and undergoal chunks (mark for removal included, in png shows challdanger and challunder using two colors)</dd> 
<dt>bytesread</dt> 
<dd>Average number of bytes read per second by all clients</dd> 
<dt>byteswrite</dt> 
<dd>Average number of bytes written per second by all clients</dd> 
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
<dt>dservers</dt> 
<dd>Number of all disconnected chunk servers</dd> 
<dt>mdservers</dt> 
<dd>Number of disconnected chunk servers that are in maintenance mode</dd> 
<dt>cservers</dt> 
<dd>Number of all registered chunk servers (in csv equals to servers, in png shows servers, dservers and mdservers using three different colors)</dd> 
<dt>udiff</dt> 
<dd>Difference in space usage percent between the most and least used chunk server</dd>
</dl> <h2>NOTES</h2>
<p>Data sets <b>delete</b> and <b>delete_stat</b> in a properly working system should be roughly the same, but not always identical (in their CSV form), this stems from the fact that the <b>delete</b> set is calculated using the number of requests sent by the master, and the <b>delete_stat</b> set is calculated using the number of replies received from chunk servers, so local fluctuations may be observed (i.e. one minute has more sent requests - higher value in the <b>delete</b> set and the next minute has more answers - higher value in <b>delete_stat</b> set). But if one were to calculate the sum of differences between the two sets over time, this sum should never grow over a certain number.</p>
<p>However, if there is some kind of problem (with network communication and/or chunk server process(es)) and some chunk delete requests are stalled/go missing, then <b>delete</b> values may be constantly higher than the <b>delete_stat</b> values and the sum of differences between the two sets will be steadily growing over time.</p>
<p>Same goes for <b>replicate</b>(_stat), <b>create</b>(_stat), <b>change</b>(_stat) and <b>split</b>(_stat) data sets.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmount</b>(8), <b>moosefs</b>(7)</p>
