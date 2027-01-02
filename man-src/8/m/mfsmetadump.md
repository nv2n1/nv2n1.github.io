---
title: "mfsmetadump(8)"
name: "mfsmetadump"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mfsmetadump/"
description: "mfsmetadump – dump MooseFS metadata info in human readable format"
---

<p>mfsmetadump – dump MooseFS metadata info in human readable format</p> <h2>SYNOPSIS</h2>
<pre><code>mfsmetadump [-d] [-s section_name] metadata_file</code></pre><h2>DESCRIPTION</h2>
<p><b>mfsmetadump</b> dumps MooseFS metadata info in human readable format. Output consists of several sections with different types of information. Every section consist of header data - rows starting with hash (#) sign - and content data (may be empty).</p> <h2>OPTIONS</h2>
<p><b>-d</b> - replace all non-printable characters (codes &lt; 32 and &gt; 126) with '.' (it was default behaviour in version &lt; 3.0.110).</p>
<p><b>-s</b> - dump only specified section of the file. Possible sections:</p>
<pre>	HEAD - header info
	SESS - client sessions
	LABS - labels (not used)
	SCLA - storage classes
	PATT - pattern overrides
	NODE - tree nodes (i-nodes)
	EDGE - tree edges (file names)
	FREE - free nodes (deleted i-nodes)
	QUOT - quota definitions
	XATR - xattr data
	PACL - posix acl data
	OPEN - open files
	FLCK - flock data
	PLCK - posix locks (lockf,ioctl) data
	CSDB - active chunkservers
	CHNK - chunks</pre>
<dl> 
<dt><b>metadata_file</b></dt> 
<dd>path to metadata.mfs file</dd>
</dl> <h2>NOTES</h2>
<p>Each metadata section - with the exception of the HEAD section - consist of a constant set of HEADER fields and a variable set of this section specific fields. HEAD section contains only section specific fields. The HEADER fields and all the section fields are listed below:</p> <h3>SECTION HEADER</h3>
<dl> 
<dt>section header</dt> 
<dd>section header (section type + version)</dd> 
<dt>length</dt> 
<dd>length of section</dd> 
<dt>section type</dt> 
<dd>name of section</dd> 
<dt>version</dt> 
<dd>hexadecimal representation of section version</dd>
</dl> <h3>FILE HEADER SECTION (HEAD)</h3>
<dl> 
<dt>header</dt> 
<dd>MooseFS version</dd> 
<dt>version</dt> 
<dd>metadata file version</dd> 
<dt>fileid</dt> 
<dd>metadata file id</dd>
</dl> <h3>SESSIONS SECTION (SESS)</h3>
<dl> 
<dt>nextsessionid</dt> 
<dd>first free session id</dd> 
<dt>statscount</dt> 
<dd>number of stats remembered in each session</dd> 
<dt>SESSION</dt> 
<dd>line describing a single session <pre>s	session id
e	exports checksum
p	IP address
r	root inode number
f	session flags
u	umask
g	min and max goal (redundancy level)
t	min and max trash retention
m	maproot uid,gid and mapall uid,gid
x	disabled operations
d	disconnection time (optional)
c	current hour stats data
l	last hour stats data
i	session name (usually local mount point)</pre> </dd>
</dl> <h3>STORAGE CLASS SECTION (SCLA), formerly LABELS SECTION (LABS)</h3>
<dl> 
<dt>LABELDESC</dt> 
<dd>line with label description (existed only in LABS) <pre>l	label letter
n	label description</pre> </dd> 
<dt>SCLASS</dt> 
<dd>(formerly LABELSET) line with storage class used in system <pre>#	storage class id
x	admin only
m	mode
d	arch delay
c	create labels
k	keep labels
a	archive labels
n	name</pre> </dd> 
<dt>SCLASSMAIN</dt> 
<dd>(used in version 4.0+ instead of SCLASS) line with common parameters of storage class <pre>#	storage class id
x	admin only
m	create mode
a	arch mode
d	arch delay
t	min trash retention
n	name</pre> </dd> 
<dt>SCLASSEXPR</dt> 
<dd>(used in version 4.0+ instead of SCLASS) line with label expression <pre>#	storage class id
t	type ([C]reate,[K]eep,[A]rchive or [T]rash)
e	expression</pre> </dd>
</dl> <h3>PATTERNS SECTION (PATT)</h3>
<dl> 
<dt>PATTERN</dt> 
<dd>line with pattern definition <pre>v	priority
#	storage class id
t	trash retention
e	flags (extra mfs attributes)
u	uid
g	gid
p	pattern</pre> </dd>
</dl> <h3>NODES SECTION (NODE)</h3>
<dl> 
<dt>maxinode</dt> 
<dd>maximum inode number used by system</dd> 
<dt>hashelements</dt> 
<dd>number of inodes in hash tabble</dd> 
<dt>NODE</dt> 
<dd>line with node (inode) description <pre>k	node type (-,D,S,F,B,C,L,T,R)
	-	file
	D	directory
	S	socket
	F	fifo
	B	block device
	C	character device
	L	symbolic link
	T	trash file
	R	sustained file (removed open file)
i	inode number
#	storage class id
e	flags (extra mfs attributes)
w	windows attributes
m	mode
u	uid
g	gid
a,m,c	atime, mtime, ctime
t	trash retention
d	rdevhi,rdevlo (only block and character devices)
p	path (only symbolic links)
l	file length (only files)
c	chunk list (only files)
r	sessions that have this file open (only files)</pre> </dd>
</dl> <h3>EDGES SECTION (EDGE)</h3>
<dl> 
<dt>nextedgeid</dt> 
<dd>next available edge id (descending)</dd> 
<dt>EDGE</dt> 
<dd>line with edge description <pre>p	parent inode number
c	child inode number
i	edge id
n	edge name</pre> </dd>
</dl> <h3>FREE NODES SECTION (FREE)</h3>
<dl> 
<dt>free nodes</dt> 
<dd>number of free (reusable) nodes</dd> 
<dt>FREEID</dt> 
<dd>line with free inode description <pre>i	inode number
f	deletion timestamp</pre> </dd>
</dl> <h3>QUOTA SECTION (QUOT)</h3>
<dl> 
<dt>quota nodes</dt> 
<dd>number of nodes with quota</dd> 
<dt>QUOTA</dt> 
<dd>line with quota description <pre>i	inode number
g	grace period
e	exceeded
f	flags
s	soft quota exceeded timestamp
si	soft inode quota
hi	hard inode quota
sl	soft length quota
hl	hard length quota
ss	soft size quota
hs	hard size quota
sr	soft real size quota
hr	hard real size quota</pre> </dd>
</dl> <h3>XATTR SECTION (XATR)</h3>
<dl> 
<dt>XATTR</dt> 
<dd>line with xattr description <pre>i	inode number
n	xattr name
v	xattr value</pre> </dd>
</dl> <h3>POSIX ACL SECTION (PACL)</h3>
<dl> 
<dt>POSIXACL</dt> 
<dd>line with acl description <pre>i	inode number
t	acl type
u	user (file owner) permissions
g	group permissions
o	other permissions
m	permission mask
n	named permissions - list of objects:
u(U):P	permissions <i>P</i> for user with uid <i>U</i>
g(G):P	permissions <i>P</i> for group with gid <i>G</i></pre> </dd>
</dl> <h3>OPEN FILES SECTION (OPEN)</h3>
<dl> 
<dt>OPENFILE</dt> 
<dd>line with open file description <pre>s	session id
i	inode number</pre> </dd>
</dl> <h3>FLOCK LOCK SECTION (FLCK)</h3>
<dl> 
<dt>FLOCK</dt> 
<dd>line with flock-lock description <pre>i	inode number
s	session id
o	lock owner (FUSE lock owner)
t	lock type ('R' - shared lock, 'W' - exclusive lock)</pre> </dd>
</dl> <h3>POSIX LOCK SECTION (PLCK)</h3>
<dl> 
<dt>POSIXLOCK</dt> 
<dd>line with posix-lock description <pre>i	inode number
s	session id
o	lock owner (FUSE lock owner)
p	local process id (owner pid)
r	lock range in format &lt;<i>START</i>,<i>END</i>)
t	lock type ('R' - shared lock, 'W' - exclusive lock)</pre> </dd>
</dl> <h3>CHUNKSERVERS SECTION (CSDB)</h3>
<dl> 
<dt>chunk servers</dt> 
<dd>number of chunkservers</dd> 
<dt>CHUNCKSERVER</dt> 
<dd>line with chunk server description <pre>i	server ip
p	server port
#	server id
m	maintenance mode
t	maintenance timeout timestamp</pre> </dd>
</dl> <h3>CHUNKS SECTION (CHNK)</h3>
<dl> 
<dt>nextchunkid</dt> 
<dd>first available chunk number</dd> 
<dt>CHUNK</dt> 
<dd>line with chunk description <pre>i	chunk number
v	chunk version
t	timestamp, if in the future, means lock timestamp, if in the past, last modification timestamp
a	archive flag
(s,#)	list of entries, s is storage class id, # is number of files in this storage class containing this chunk
c	calculated storage class id (effectively used class id, if a chunk has more than one)</pre> </dd>
</dl>
<p>NOTICE! If a chunk's timestamp equals 0, it means the chunk was created by MooseFS version older than 4.45.0 and has not been locked or modified since.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmaster</b>(8)</p>
