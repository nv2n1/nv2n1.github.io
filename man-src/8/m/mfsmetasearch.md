---
title: "mfsmetasearch(8)"
name: "mfsmetasearch"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mfsmetasearch/"
description: "mfsmetasearch – uses MooseFS metadata to find specific files"
---

<p>mfsmetasearch – uses MooseFS metadata to find specific files</p> <h2>SYNOPSIS</h2>
<pre><code>mfsmetasearch [-f J|C|C x] [-o output_file] [-e expr | -c chunkid_file] metadata_file</code></pre><h2>DESCRIPTION</h2>
<p><b>mfsmetasearch</b> is a tool that finds files and other objects in MooseFS's metadata that either match the provided expression (if <b>-e</b> option is used) or contain one or more of the chunk numbers listed in hexadecimal format in the provided file (if <b>-c</b> option is used).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>switch the default TXT output format to JSON (<b>J</b>) or CSV (<b>C</b>); for CSV, if only <b>C</b> is specified, default separator will be used (comma), if second character is specified, this character will be used as the separator in CSV data</dd> 
<dt><b>-o</b></dt> 
<dd>write output to <i>output_file</i> instead of stdout</dd> 
<dt><b>-e</b></dt> 
<dd>expression <i>expr</i> that a file or object must match to be listed in output</dd> 
<dt><b>-c</b></dt> 
<dd>file <i>chunkid_file</i> containing chunk ids, only files containing one of these chunks will be listed in output; chunks ids must be listed in hexadecimal format, only last 56 bits of read values will be considered chunk ids, meaning bits denoting EC parts don't have to be stripped in this case</dd> 
<dt><b>metadata_file</b></dt> 
<dd>path to metadata.mfs file</dd>
</dl> <h3>EXPRESSIONS</h3>
<p>The expression can consist of a number of symbols, values and operators. A symbol is a property of a file, a value is the value of that property for a particular file and operators build the entire expression to indicate if a certain property should match, be different etc.</p>
<p>Symbols and values:</p>
<pre>inode		inode number (value: numeric)
type			inode type (constants list: file,directory,symlink,fifo,blockdev,chardev,socket,trash,sustained)
eattr		extra attributes bit mask (bit constants list: noowner,noattrcache,noentrycache,nodatacache,snapshot,undeletable,appendonly,immutable)
sclass		number of storage class (value: numeric; class numbers can be checked via GUI or CLI)
uid			user id (value: numeric)
gid			group id (value: numeric)
mode			access mode bit mask (bit constants list: sticky,sgid,suid,ur,uw,ux,gr,gw,gx,or,ow,ox)
umode		access mode for uid bit mask (bit constants list: read,write,execute)
gmode		access mode for gid bit mask (bit constants list: read,write,execute)
omode		access mode for others bit mask (bit constants list: read,write,execute)
atime		access time (value: numeric - unix timestamp in seconds)
mtime		modify time (value: numeric - unix timestamp in seconds)
ctime		change time (value: numeric - unix timestamp in seconds)
tretention	trash retention in hours (value: numeric)
length		file length (value: numeric; zero for other objects)
major		major id (value: numeric; for blockdev and chardev only)
minor		minor id (value: numeric; for blockdev and chardev only)
chunkid		chunk's numerical id (value: numeric; expression will be tested for all file chunks and accepted if one of them is true)</pre>
<p>Accepted operators (C-style): - + * / % &gt;&gt; &lt;&lt; &lt; &lt;= &gt; &gt;= == != ~ &amp; ^ | ! &amp;&amp; ^^ || ?:</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>mfsmetasearch -e 'length&lt;4096' /var/lib/mfs/metadata.mfs.back</b></dt> 
<dd>this will show all files shorter than 4096 bytes (having size smaller than 4096 bytes) and all objects other than files</dd> 
<dt><b>mfsmetasearch -e 'type==file &amp;&amp; length&lt;4096' /var/lib/mfs/metadata.mfs.back</b></dt> 
<dd>this will show all files shorter than 4096 bytes (having size smaller than 4096 bytes)</dd> 
<dt><b>mfsmetasearch -e 'umode&amp;execute &amp;&amp; gmode&amp;execute &amp;&amp; !(omode&amp;execute)' /var/lib/mfs/metadata.mfs.back</b></dt> 
<dd>this will show all inodes that have the execute bit set for both user and group, but not others</dd> 
<dt><b>mfsmetasearch -e 'chunkid==101020 || chunkid==0xFF77AA || chunkid==01234 || chunkid==0b1010101' /var/lib/mfs/metadata.mfs.back</b></dt> 
<dd>this will show all files that contain chunk with decimal id 101020 or chunk with hex id FF77AA or chunk with octal id 1234 or chunk with binary id 1010101</dd> 
<dt><b>mfsmetasearch -e 'sclass==11' /var/lib/mfs/metadata.mfs.back</b></dt> 
<dd>this will show all objects that have storage class set to the class with number 11</dd> 
<dt><b>mfsmetasearch -c /tmp/mychunkids.txt /var/lib/mfs/metadata.mfs.back</b></dt> 
<dd>this will show all files, that contain one of the chunks listed in text file /tmp/mychunkids.txt</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmaster</b>(8), <b>mfsmetadump</b>(8)</p>
