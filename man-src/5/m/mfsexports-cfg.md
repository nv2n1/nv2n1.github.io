---
title: "mfsexports.cfg(5)"
name: "mfsexports-cfg"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mfsexports-cfg/"
description: "mfsexports.cfg – MooseFS access control for mfsmounts"
---

<p>mfsexports.cfg – MooseFS access control for <b>mfsmount</b>s</p> <h2>DESCRIPTION</h2>
<p>The file <b>mfsexports.cfg</b> contains MooseFS access list for <b>mfsmount</b> clients.</p> <h2>SYNTAX</h2>
<p>Syntax is:</p>
<dl> 
<dt><i>ADDRESS</i> <i>DIRECTORY</i> [<i>OPTIONS</i>]</dt> 

</dl>
<p>Lines starting with <b>#</b> character are ignored as comments.</p>
<p><i>ADDRESS</i> can be specified in several forms:</p>

<pre><b>*</b>	all addresses
<b>n.n.n.n</b>	single IP address
<b>n.n.n.n/b</b>	IP class specified by network address and number of significant bits
<b>n.n.n.n/m.m.m.m</b>	IP class specified by network address and mask
<b>f.f.f.f-t.t.t.t</b>	IP range specified by from-to addresses (inclusive)</pre>
<p><i>DIRECTORY</i> can be <b>/</b> or path relative to MooseFS root; special value <b>.</b> means MFSMETA companion filesystem.</p>
<p><i>OPTIONS</i> list:</p>
<dl> 
<dt><b>ro</b>, <b>readonly</b></dt> 
<dd>export tree in read-only mode; this is default</dd> 
<dt><b>rw</b>, <b>readwrite</b></dt> 
<dd>export tree in read-write mode</dd> 
<dt><b>alldirs</b></dt> 
<dd>allows to mount any subdirectory of specified directory (similarly to NFS)</dd> 
<dt><b>dynamicip</b></dt> 
<dd>allows reconnecting of already authenticated client from any IP address (the default is to check IP address on reconnect)</dd> 
<dt><b>ignoregid</b></dt> 
<dd>disable testing of group access at <b>mfsmaster</b> level (it's still done at <b>mfsmount</b> level) - in this case &quot;group&quot; and &quot;other&quot; permissions are logically added; needed for supplementary groups to work (<b>mfsmaster</b> receives only user primary group information)</dd> 
<dt><b>admin</b></dt> 
<dd>administrative privileges: <p>changing quota values</p> <p>storage classes management - adding, deleting, modifying</p> <p>patterns management - adding, deleting</p> <p>using storage classes with admin flag (setting, overwriting)</p> <p>manipulating UNDELETABLE, APPENDONLY and IMMUTABLE flags in filesystem objects</p> </dd> 
<dt><b>maproot=</b><i>USER</i>[<b>:</b><i>GROUP</i>]</dt> 
<dd>maps root (uid=0) accesses to given user and group (similarly to maproot option in NFS mounts); <i>USER</i> and <i>GROUP</i> can be given either as name or number; if no group is specified, <i>USER</i>'s primary group is used. Names are resolved on <b>mfsmaster</b> side (see note below).</dd> 
<dt><b>mapall=</b><i>USER</i>[<b>:</b><i>GROUP</i>]</dt> 
<dd>like above but maps all non privileged users (uid!=0) accesses to given user and group (see notes below).</dd> 
<dt><b>umask=</b><i>0###</i></dt> 
<dd>this umask is added (OR) to user's umask and the resulting umask is used in this mount point</dd> 
<dt><b>sclassgroups=</b><i>-|N[:N[:...]]</i></dt> 
<dd>if this option is not defined, any storage class can be set by user in this mount point, if it is defined, only storage classes belonging to listed groups can be set; to define no groups (user cannot set any storage class) use '-' (minus) sign; for explanation on how to add a storage class to a group see <b>mfsscadmin</b>(1); for more detailed explanation see <b>STORAGE CLASS GROUPS</b></dd> 
<dt><b>password=</b><i>PASS</i>, <b>md5pass=</b><i>MD5</i></dt> 
<dd>requires password authentication in order to access specified resource</dd> 
<dt><b>minversion=</b><i>VER</i></dt> 
<dd>rejects access from clients older than specified</dd> 
<dt><b>mintrashretention=</b><i>TIME</i>, <b>maxtrashretention=</b><i>TIME</i></dt> 
<dd>specify range in which trash retention can be set by users</dd> 
<dt><b>mintrashtime=</b><i>TDUR</i>, <b>maxtrashtime=</b><i>TDUR</i></dt> 
<dd>deprecated options (function similalry as above)</dd> 
<dt><b>disable=</b><i>OPERATION[:OPERATION[:...]]</i></dt> 
<dd>do not allow the client to perform certain operations</dd>
</dl>
<p>Default options are: <b>ro, maproot=999:999, mintrashretention=0, maxtrashretention=4294967295</b>.</p>
<p>Note! Default value for maxtrashretention is impossible to be set by user, so if the value is not set, then it can be considered close to infinity, but if it is set, then the maximum is 65535 hours (~390 weeks).</p> <h2>NOTES</h2>
<p><i>USER</i> and <i>GROUP</i> names (if not specified by explicit uid/gid number) are resolved on <b>mfsmaster</b> host.</p>
<p>TDUR (deprecated) can be specified as number without time unit (number of seconds) or combination of numbers with time units. Time units are: <b>W</b>,<b>D</b>,<b>H</b>,<b>M</b>,<b>S</b>. Order is important - less significant time units can't be defined before more significant time units.</p>
<p>TIME can be specified as a number of hours (integer) or as a time period in one of two possible formats: first format: #.#T where T is one of: h-hours, d-days or w-weeks; fractions of minimum unit will be rounded to integer value; second format: #w#d#h, any number of definitions can be omitted, but the remaining definitions must be in order (so #w#h is still a valid definition, but #h#w is not); ranges: h: 0 to 23, d: 0 to 6, w is unlimited and the first definition is also always unlimited (i.e. for #d#h d will be unlimited)</p>
<p>Time units/periods are case insensitive.</p>
<p>Option <b>mapall</b> works in MooseFS in different way than in NFS, because MooseFS is using FUSE's &quot;default_permissions&quot; option. When <b>mapall</b> option is used, users see all objects with uid equal to mapped uid as their own and all other as root's objects. Similarly objects with gid equal to mapped gid are seen as objects with current user's primary group and all other objects as objects with group 0 (usually wheel). With <b>mapall</b> option set attribute cache in kernel is always turned off.</p>
<p>Option <b>disable</b> can take many parameters (operations to disable) in two ways: as a list separated by colons (:) or by repeating the option many times. List of operations that can be disabled:</p>
<pre>chown        - don't allow the client to perform the chown operation
chmod        - don't allow the client to perform the chmod operation
symlink      - don't allow the client to create symbolic links
mkfifo       - don't allow the client to create FIFOs
mkdev        - don't allow the client to create devices
mksock       - don't allow the client to create sockets
mkdir        - don't allow the client to create directories
unlink       - don't allow the client to remove non directory objects (will also deny move/rename operation if target inode already exists!)
rmdir        - don't allow the client to remove directories (will also deny move/rename operation if target inode already exists!)
rename       - don't allow the client to change inodes (files, directories) names
move         - don't allow the client to move inodes (files, directories) to another path
link         - don't allow the client to create hard links
create       - don't allow the client to create new files
readdir      - don't allow the client to list directories ('ls' command will not work)
read         - don't allow the client to read from files
write        - don't allow the client to write to files
truncate     - don't allow the client to shorten the length of a file with truncate command
setlength    - don't allow the client to increase the length of a file with truncate command
appendchunks - don't allow the client to add chunks from one file to another (mfsappendchunks)
snapshot     - don't allow the client to create snapshots
settrash     - don't allow the client to change trash retention time
setsclass    - don't allow the client to set storage classes
seteattr     - don't allow the client to set mfs extra attributes
setxattr     - don't allow the client to set XATTRs
setfacl      - don't allow the client to set ACLs</pre> <h3>STORAGE CLASS GROUPS</h3>
<p>A system admin may not want MooseFS users to be able to apply just any Storage Class to data, for security reasons. Therefore MooseFS provides a way to only allow for certain Storage Classes to be used in a mountpoint.</p>
<p>First, selected Storage Classes must be assigned to one of 16 (numbered from 0 to 15) Storage Class Groups. This is done when creating or modifying a Storage Class with <b>mfsscadmin</b> tool (see <b>mfsscadmin</b>(1)). Once a group is properly defined, when option <b>sclassgroups</b> is used in a definition of a mountpoint export, a user using this mountpoint export can only apply (set) Storage Classes from the defined group, when they use the <b>mfssclass</b> tool.</p>
<p>Example: if there are four different Storage Classes defined in a cluster, two of them assigned to group 0, two to group 1, and a mountpoint export only allows to use Storage Classes from group 1, users will only be able to set the two Storage Classes that are assigned to group 1, an attempt to set a Storage Class assigned to group 0 will result in an error and the file's class will not be changed. This does NOT affect the Storage Class inheritance rule, that is, if a user creates a new file in a directory belonging to a Storage Class in group 0, this file will belong to the same class in group 0. But if the user subsequently changes the file's Storage Class to one of the classes they are allowed to use (from group 1), they cannot change it back to its original Storage Class, as that class belongs to &quot;forbidden&quot; group 0.</p>
<p><b>Important!</b> Default Storage Class group is 0, unless another is explicitly set when creating or modifying a Storage Class, so for the purpose of limiting the availability of Storage Classes for users it's better to use group numbers greater than 0.</p>
<p><b>Legacy systems</b> Up to MooseFS version 4.56.6 the mechanism of Storage Class Groups did not exist. Instead, there were two options <b>mingoal</b> and <b>maxgoal</b>, inherited from previous versions of MooseFS. If any of them were set, a user would be allowed to use only legacy Storage Classes (classes with IDs 1 to 9, named &quot;1&quot; to &quot;9&quot;, with KEEP definitions 1* to 9*) with name not lower than <b>mingoal</b> and not higher than <b>maxgoal</b> plus any admin defined classes (ID&gt;9). To simulate this behaviour, in case of an upgrade from a version that still had these classes and also used <b>mingoal</b> and <b>maxgoal</b> in config, the system will assign those legacy classes &quot;1&quot; to &quot;9&quot; to groups 1 to 9, respectively and will convert any <b>mingoal</b> and <b>maxgoal</b> to appropriate <b>sclassgroups</b> expression. Example: if <b>mingoal</b> is set to 3 and <b>maxgoal</b> is set to 5, <b>sclassgroups</b> will be set to 0,3,4,5 - 0 to allow users to use admin-defined classes, 3,4,5 to allow the use of legacy classes &quot;3&quot;,&quot;4&quot; and &quot;5&quot;. The old settings should not be used, system admins should instead define Storage Class Groups of their choice and use the <b>sclassgroups</b> option explicitly.</p> <h2>EXAMPLES</h2>
<pre><b>*                    /       ro</b>
<b>192.168.1.0/24       /       rw</b>
<b>192.168.1.0/24       /       rw,alldirs,maproot=0,password=passcode</b>
<b>10.0.0.0-10.0.0.5    /test   rw,maproot=nobody,password=test</b>
<b>10.1.0.0/255.255.0.0 /public rw,mapall=1000:1000</b>
<b>10.2.0.0/16          /       rw,alldirs,maproot=0,mintrashretention=2d12h,maxtrashretention=2w</b>
<b>192.168.1.0/24       /       rw,disable=unlink:rmdir:truncate</b>
<b>192.168.1.0/24       /       rw,disable=unlink,disable=rmdir,disable=truncate</b></pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmaster</b>(8), <b>mfsmaster.cfg</b>(5)</p>
