---
title: "mfsfilerepair(1)"
name: "mfsfilerepair"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mfsfilerepair/"
description: "mfsdiagtools – MooseFS diagnostic tools"
---

<p>mfsdiagtools – <b>MooseFS</b> diagnostic tools</p> <h2>SYNOPSIS</h2>
<p>mfscheckfile [-?] [-n|-h|-H|-k|-m|-g] FILE...</p><p>mfsfileinfo [-?] [-n|-h|-H|-k|-m|-g] [-q|-c|-s] [-p] [-w] FILE...</p><p>mfsfilerepair [-?] [-n|-h|-H|-k|-m|-g] [-d] FILE...</p><p>mfsdirinfo [-?] [-n|-h|-H|-k|-m|-g] [-i|-d|-f|-c|-l|-s|-r] [-p] OBJECT...</p><p>mfsfilepaths [-?] OBJECT|INODE...</p><h2>DESCRIPTION</h2>
<p><b>mfscheckfile</b> checks and prints number of chunks and number of chunk copies belonging to specified file(s). It can be used on any file, included deleted (<i>trash</i>).</p>
<p><b>mfsfileinfo</b> prints location (<i>chunkserver</i> host and port) of each chunk copy belonging to specified file(s). It can be used on any file, including deleted (<i>trash</i>). Option <b>-q</b> turns on quick mode (only number of EC parts or valid copies). Option <b>-c</b> turns on receiving chunk checksums from chunkservers, and finally <b>-s</b> turns on calculating file signature (from received checksums). Option <b>-p</b> displays path to chunk file on chunkserver for each chunk. Option <b>-w</b> displays only &quot;wrong&quot; (invalid, missing, wrong version) chunks.</p>
<p><b>mfsfilerepair</b> deals with broken files (those which cause I/O errors on read operations) to make them partially readable. In case of chunk version mismatch, it sets chunk version known to <b>mfsmaster</b> to highest one found on chunkservers. In case there is no available copy of a chunk (all copies are invalid or missing), the chunk is marked as &quot;read-as-zeros&quot; (read operation will return zeros, write operation will fail). When/if a chunkserver with the missing chunk connects, the file will be fully available again. If option <b>-d</b> is used then the missing/invalid chunk is permanently zeroed. Note: it is advisable to make a copy (not a snapshot) of any file repaired with this tool, especially if there is a possibility that chunkservers with more existing chunks will be connected to the system in the future (for example after an outage). This it to prevent mismatched content of chunks with the same version in a file.</p>
<p><b>mfsdirinfo</b> is extended, MooseFS-specific equivalent of <b>du -s</b> command. It prints a summary for each specified object (single file or directory tree). If you only want to see one parameter, then add one of show options (see <b>SHOW OPTIONS</b>). By default it returns data from internal master counters (very fast, but not precise). All repeated nodes (hard links) and chunks (snapshots) are counted multiple times. To count stats more precisely you can use <b>-p</b> switch which turns on slow, recursive procedure. In this mode nodes and chunks are counted only once and the system uses current number of chunk copies instead of goal/labels. System administrators might consider using <b>mfsmetadirinfo</b> (see <b>mfsmetadirinfo</b>(8)).</p>
<p><b>mfsfilepaths</b> tool can be used to find all occurrences (hard links) of given file in filesystem. It can also be used to find a file with given inode number. In case of searching for inode number, the tool has to be run in mfs mounted directory.</p> <h2>OPTIONS</h2> <h3>GENERAL OPTIONS</h3>
<p>Most <b>MooseFS</b> tools use <b>-n</b>, <b>-h</b>, <b>-H</b>, <b>-k</b>, <b>-m</b> and <b>-g</b> options to select format of printed numbers. <b>-n</b> causes to print exact numbers, <b>-h</b> uses binary prefixes (Ki, Mi, Gi as 2^10, 2^20 etc.) while <b>-H</b> uses SI prefixes (k, M, G as 10^3, 10^6 etc.). <b>-k</b>, <b>-m</b> and <b>-g</b> show plain numbers respectivaly in kibis (binary kilo - 1024), mebis (binary mega - 1024^2) and gibis (binary giga - 1024^3). The same can be achieved by setting <b>MFSHRFORMAT</b> environment variable to: <b>0</b> (exact numbers), <b>1</b> or <b>h</b> (binary prefixes), <b>2</b> or <b>H</b> (SI prefixes), <b>3</b> or <b>h+</b> (exact numbers and binary prefixes), <b>4</b> or <b>H+</b> (exact numbers and SI prefixes). The default is to print just exact numbers.</p>
<p>Option <b>-?</b> displays short usage message.</p> <h3>SHOW OPTIONS</h3>
<dl> 
<dt><b>-i</b></dt> 
<dd>show number of inodes</dd> 
<dt><b>-d</b></dt> 
<dd>show number of directories</dd> 
<dt><b>-f</b></dt> 
<dd>show number of files</dd> 
<dt><b>-c</b></dt> 
<dd>show number of chunks</dd> 
<dt><b>-l</b></dt> 
<dd>show length (sum of file lengths)</dd> 
<dt><b>-s</b></dt> 
<dd>show size (sum of chunks lengths)</dd> 
<dt><b>-r</b></dt> 
<dd>show realsize (estimated hdd usagesimple - usually size multiplied by current goal)</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmount</b>(8), <b>mfstools</b>(1), <b>mfsmetadirinfo</b>(8)</p>
