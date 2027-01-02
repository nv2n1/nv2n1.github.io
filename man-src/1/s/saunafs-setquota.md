---
title: "saunafs-setquota(1)"
name: "saunafs-setquota"
section: "1"
letter: "s"
url: "/docs/linux/man/1-saunafs-setquota/"
description: "saunafs-repquota, saunafs-setquota – retrieves and sets quotas for specified users and groups"
---

<p>saunafs-repquota, saunafs-setquota – retrieves and sets quotas for specified users and groups</p> <h2>SYNOPSIS</h2>
<pre><code>saunafs repquota [-nhH] (-u 'UID' | -g 'GID')+ 'MOUNTPOINT-ROOT-PATH'
saunafs repquota [-nhH] -a 'MOUNTPOINT-ROOT-PATH'
saunafs repquota [-nhH] -d 'DIRECTORY-PATH'
saunafs setquota (-u 'UID' | -g 'GID') 'SOFT-LIMIT-SIZE' 'HARD-LIMIT-SIZE'
              'SOFT-LIMIT-INODES' 'HARD-LIMIT-INODES' 'MOUNTPOINT-ROOT-PATH'
saunafs setquota -d 'SOFT-LIMIT-SIZE' 'HARD-LIMIT-SIZE'
              'SOFT-LIMIT-INODES' 'HARD-LIMIT-INODES' 'DIRECTORY-PATH'</code></pre><h2>OPTIONS</h2>
<p><b>-u</b> 'UID'</p>
<p>Quota for the user with uid 'UID'.</p>
<p><b>-g</b> 'GID'</p>
<p>Quota for the group with gid 'GID'.</p>
<p><b>-a</b></p>
<p>Quota for all users and groups.</p>
<p><b>-d</b></p>
<p>Quota for directory.</p> <h2>DESCRIPTION</h2>
<p>Quota mechanism can be used to limit inodes usage and space usage for users and groups. Once hard limit for inodes or space is reached, no new files can be created for specified user (or group) as long as the quota is not raised or some data is deleted. Also, if hard limit for size is reached, user cannot extend existing files by adding new chunks to them.</p>
<p>In general quotas can be set only by a superuser, but there is a workaround available - one can set SESFLAG_ALLCANCHANGEQUOTA in sfsexports.cfg file. A user can only retrieve a quota of his own (and of his primary group).</p>
<p><b>repquota</b> prints a summary of the limits that were set and inode/space usage for specified user/group (or all of them) in the following format:</p>
 <pre># User/Group ID/Inode; Bytes: current usage, soft limit, hard limit; Inodes:
# current usage, soft limit, hard limit;
'User/Group/Inode' 'ID' '(`+`/-)(`+`/-)' 'USED-BYTES' 'SOFT-LIMIT-BYTES'
'HARD-LIMIT-BYTES' 'USED-INODES' 'SOFT-LIMIT-INODES' 'HARD-LIMIT-INODES'</pre> <p>‘`' indicates that the soft was exceeded or the hard limit was reached. '-' indicates otherwise. The first '`’ or '-' corresponds to bytes limit, while the second one to inodes.</p>
<p><b>setquota</b> sets quotas for a user or a group on SaunaFS. The quotas are not strict, i.e. it is possible to exceed hard limits a bit, mostly by appending data to existing files, but only to certain level (new chunks cannot be created).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>saunafs(1)</p>
