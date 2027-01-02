---
title: "mfscsstatsdump(8)"
name: "mfscsstatsdump"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mfscsstatsdump/"
description: "mfscsstatsdump – dump usage data from chunkserver stats file in csv or png format"
---

<p>mfscsstatsdump – dump usage data from chunkserver stats file in csv or png format</p> <h2>SYNOPSIS</h2>
<pre><code>mfscsstatsdump -f fields [-i stats_file] [-r range][-s separator] [-p png_filename [-x chart_width] [-y chart_height]] [-hHd]</code></pre><h2>DESCRIPTION</h2>
<p><b>mfscsstatsdump</b> dumps usage data from chunkserver stats file. These are the same data sets that are used to make GUI charts. Output can be either in text format (csv) or in graphical format (png). That means <b>-p</b>, <b>-x</b> and <b>-y</b> options are mutually exclusive with <b>-h</b>, <b>-H</b> and <b>-d</b> options.</p>
<p>MooseFS chunkserver saves the stats file in the <b>DATA_PATH</b> directory - see <b>mfschunkserver.cfg</b>(5)</p> <h3>OUTPUT</h3>
<p>Text output - text (csv) file where first column is a timestamp (or date if <b>-d</b> option was specified), the following column are what was specified with the <b>-f</b> options, formatted according to used options (none, <b>-s</b> and <b>-h</b> or <b>-H</b>)</p>
<p>Graphical output - one png file with a chart is created for every field specified with the <b>-f</b> option, according to the naming scheme declared with the <b>-p</b> option. Size may be adjusted with <b>-x</b> and <b>-y</b> options.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>field names separated by ',' (see FIELDS section); at least one field is mandatory; if an asterisk (*) is used, all fields are dumped</dd> 
<dt><b>-i</b></dt> 
<dd>name of mfs binary stats file (default: <i>default_data_path</i>/csstats.mfs)</dd> 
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
<dt>bwin</dt> 
<dd>Data bandwidth in (in csv sum of csrepin and csservin, in png shows both in different colors)</dd> 
<dt>bwout</dt> 
<dd>Data bandwidth out (in csv sum of csrepout and csservout, in png shows both in different colors)</dd> 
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
<dt>hddread</dt> 
<dd>HDD read (in csv sum of hdrbytesr and databytesr, in png shows both in different colors)</dd> 
<dt>hddwrite</dt> 
<dd>HDD write (in csv sum of hdrbytesw and databytesw, in png shows both in different colors)</dd> 
<dt>hddopsr</dt> 
<dd>HDD low level read (in csv sum of hdrllopr and datallopr, in png shows both in different colors)</dd> 
<dt>hddopsw</dt> 
<dd>HDD low level write (in csv sum of hdrllopw and datallopw, in png shows both in different colors)</dd> 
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
<dt>memoryrss</dt> 
<dd>Resident memory usage</dd> 
<dt>memoryvirt</dt> 
<dd>Virtual memory usage</dd> 
<dt>mem</dt> 
<dd>Total memory usage (in csv is the same as memoryvirt, in png shows both memoryrss and memoryvirt using two colors)</dd> 
<dt>movels</dt> 
<dd>Low speed move ops</dd> 
<dt>movehs</dt> 
<dd>High speed move ops</dd> 
<dt>move</dt> 
<dd>Low speed + high speed move ops (in png shows movels and movehas using two colors)</dd> 
<dt>change</dt> 
<dd>Chunk changes in metadata (sum of version + duplicate + truncate + duptrunc + split)</dd> 
<dt>split</dt> 
<dd>Split ops</dd> 
<dt>usedspace</dt> 
<dd>Used HDD space in bytes (mark for removal excluded)</dd> 
<dt>totalspace</dt> 
<dd>Total HDD space in bytes (mark for removal excluded)</dd> 
<dt>space</dt> 
<dd>Total HDD space (in csv same as totalspace, in png shows both usedspace and totalspace using two colors)</dd> 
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
<dt>chunks</dt> 
<dd>Sum of copychunks + ec4chunks + ec8chunks (in png shows all three in different colors)</dd> 
<dt>hddok</dt> 
<dd>Number of valid folders (hard drives)</dd> 
<dt>hddmfr</dt> 
<dd>Number of folders (hard drives) that are marked for removal</dd> 
<dt>hdddmg</dt> 
<dd>Number of folders (hard drives) that are marked as damaged</dd> 
<dt>hddcnt</dt> 
<dd>Number of folders (hard drives) regardless of status, aka sum of hddok + hddmfr + hdddmg (in png shows all three in different colors)</dd> 
<dt>udiff</dt> 
<dd>Difference in usage percent between the most and least used disk</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfschunkserver</b>(8), <b>mfsstatsdump</b>(8)</p>
