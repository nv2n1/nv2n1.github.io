---
title: "mfsmetadirinfo(8)"
name: "mfsmetadirinfo"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mfsmetadirinfo/"
description: "mfsmetadirinfo – uses MooseFS metadata to calculate precise directory information (similar to mfsdirinfo)"
---

<p>mfsmetadirinfo – uses MooseFS metadata to calculate precise directory information (similar to mfsdirinfo)</p> <h2>SYNOPSIS</h2>
<pre><code>mfsmetadirinfo [-f J|C|C x] [-o outputfile] [-a sum_name] metadata_file PATH [PATH...]</code></pre><h2>DESCRIPTION</h2>
<p><b>mfsmetadirinfo</b> is a tool that can be used to calculate precise directory information such as number of inodes, number of chunks, total length of all files, size, real size etc. Output can be generated as plain text, CSV or JSON. Data for calculations is read from indicated <i>metadata.mfs</i> mfs master metadata file and is calculated for directory(ies) specified by <i>PATH</i> parameter(s) - relative in mfs instance. Default output is human-readable plain text, JSON or CSV can be selected using options.</p>
<p>Options:</p>
<dl> 
<dt><b>-f</b></dt> 
<dd>switch output format to JSON (<b>J</b>) or CSV (<b>C</b>); for CSV, if only <b>C</b> is specified, default separator will be used (comma), if second character is specified, this character will be used as the separator in CSV data</dd> 
<dt><b>-o</b></dt> 
<dd>write output to <i>outputfile</i> instead of stdout</dd> 
<dt><b>-a</b></dt> 
<dd>optional parameter that indicates the tool should calculate the information for all supplied paths together (a sum), this calculation is indicated by <i>sum_name</i> in output data</dd> 
<dt><b>metadata_file</b></dt> 
<dd>path to metadata.mfs file</dd>
</dl> <h3>OUTPUT FIELDS</h3>
<p>For each <i>PATH</i> and, if defined, for <i>sum_name</i>, following information will be indicated:</p>
<dl> 
<dt>inodes</dt> 
<dd>number of all unique inodes (file system objects)</dd> 
<dt>files</dt> 
<dd>number of all unique files</dd> 
<dt>dirs</dt> 
<dd>number of all unique directories</dd> 
<dt>chunks</dt> 
<dd>number of all unique chunks</dd> 
<dt>kchunks</dt> 
<dd>number of all unique chunks using KEEP policy</dd> 
<dt>achunks</dt> 
<dd>number of all unique chunks using ARCH policy</dd> 
<dt>length</dt> 
<dd>total length of all unique files</dd> 
<dt>size</dt> 
<dd>total size of all unique chunks</dd> 
<dt>rsize</dt> 
<dd>total real size of all unique chunks (number of copies taken into account)</dd> 
<dt>ksize</dt> 
<dd>hypothetical real size of all unique chunks if all were using KEEP policy</dd> 
<dt>asize</dt> 
<dd>hypothetical real size of all unique chunks if all were using ARCH policy</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmaster</b>(8), <b>mfsmetadump</b>(8), <b>mfsdirinfo</b>(1)</p>
