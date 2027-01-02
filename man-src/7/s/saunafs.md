---
title: "saunafs(7)"
name: "saunafs"
section: "7"
letter: "s"
url: "/docs/linux/man/7-saunafs/"
description: "saunafs, sfs – a networking, distributed, highly available file system"
---

<p>saunafs, sfs – a networking, distributed, highly available file system</p> <h2>DESCRIPTION</h2>
<p>SaunaFS is a networking, highly available, distributed file system. It spreads data over several physical localisations (servers), which are visible to a user as one resource. For standard file operations SaunaFS acts as other Unix-alike file systems. It has hierarchical structure (directory tree), stores files' attributes (permissions, last access and modification times) as well as makes it possible to create special files (block and character devices, pipes and sockets), symbolic links (file names pointing to another files accessible locally, not necessarily on SaunaFS) and hard links (different names of files which refer to the same data on SaunaFS). Access to the file system can be limited basing on IP address and/or password.</p>
<p>Distinctive features of SaunaFS are:</p>

<p>•higher reliability (data can be stored in several copies on separate computers)</p>

<p>•dynamically expanding disk space by attaching new computers/disks</p>

<p>•possibility of storing deleted files for a defined period of time (&quot;trash bin&quot; service on a file system level)</p>

<p>•possibility of creating snapshot of a file, which means coherent copy of them whole file, even while the file is being written.</p> <h2>ARCHITECTURE</h2>
<p>SaunaFS installation consists of five types of machines:</p>

<p>•master metadata server (or ‘the master’) a managing server - single computer managing the whole filesystem, storing metadata for every file (information on size, attributes and file localisation(s), including all information about non-regular files, i.e. directories, sockets, pipes and devices.</p>

<p>•metadata server shadows (or ‘the shadow’) - almost identical to the master, there can be any number of those, they work as master metadata server backup and they are ready for immediate deployment as new master in case of current master failure.</p>

<p>•data servers (any number of commodity servers storing files data and replicating it among themselves (if a certain file is supposed to exist in more than one copy).</p>

<p>•metadata backup servers - any number of servers, all of which store metadata changelogs and periodically downloading base metadata file; it’s easy to run sfsmaster process on such machine when primary master stops working.</p>

<p>•client computers referring to SaunaFS stored files - any number of machines with working sfsmount process that communicates with the managing server to receive and modify file information and with chunkservers to exchange actual file data.</p>
<p>Metadata is stored in memory of the managing server and simultaneously is being saved on disk (as a periodically updated binary file and immediately updated incremental logs). The main binary file as well as the logs are replicated to metaloggers (if present).</p>
<p>File data is divided to fragments (chunks) of maximum size 64MB each which are stored as files on selected disks on data servers (chunkservers). Each chunk is saved on different computers in a number of copies equal to a &quot;goal&quot; for the given file.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>sfschunkserver(8), sfsmaster(8), sfsmetalogger(8), sfsmount(1), saunafs-admin(8)</p>
