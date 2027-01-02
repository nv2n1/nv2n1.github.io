---
title: "sfsexports.cfg(5)"
name: "sfsexports-cfg"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sfsexports-cfg/"
description: "sfsexports.cfg – SaunaFS access control for sfsmounts"
---

<p>sfsexports.cfg – SaunaFS access control for sfsmounts</p> <h2>DESCRIPTION</h2>
<p>The file <b>sfsexports.cfg</b> contains SaunaFS access list for <b>sfsmount</b> clients.</p> <h2>SYNTAX</h2>
<p>Syntax is:</p>
<p><i>ADDRESS</i> <i>DIRECTORY</i> [<i>OPTIONS</i>]</p>
<p>Lines starting with <b>#</b> character are ignored.</p>
<p><i>ADDRESS</i> can be specified in several forms:</p>

<p>•<b>*</b> all addresses</p>

<p>•<b>n.n.n.n</b> single IP address</p>

<p>•<b>n.n.n.n/b</b> IP class specified by network address and bits number</p>

<p>•<b>n.n.n.n/m.m.m.m</b> IP class specified by network address and mask</p>

<p>•<b>f.f.f.f-t.t.t.t</b> IP range specified by from-to addresses (inclusive)</p>
<p><i>DIRECTORY</i> could be <b>/</b> or path relative to SaunaFS root; special value <b>.</b> means SFSMETA companion filesystem.</p> <h2>OPTIONS</h2>
<p><b>ro</b>, <b>readonly</b></p>
<p>export tree in read-only mode (default)</p>
<p><b>rw</b>, <b>readwrite</b></p>
<p>export tree in read-write mode</p>
<p><b>ignoregid</b></p>
<p>disable testing of group access at <b>sfsmaster</b> level (it’s still done at <b>sfsmount</b> level) - in this case &quot;group&quot; and &quot;other&quot; permissions are logically added; needed for supplementary groups to work (<b>sfsmaster</b> receives only user primary group information)</p>
<p><b>caseinsensitive</b></p>
<p>This option allows the client to treat all file and folder names as case-insensitive. When enabled, the client will not differentiate between uppercase and lowercase characters in file and folder names.</p>

<p><br/>
<b>Note</b></p><p>System administrators are strongly advised <b>not</b> to allow simultaneous access <br/> to the same directory or subdirectory by multiple clients where some have the <b>caseinsensitive</b> option enabled and others do not, especially if these clients connect from different session IPs. This configuration can lead to filesystem inconsistencies and unpredictable behavior. For any given path or subfolder, ensure that all accessing clients either use this option or none do.</p>
 <p><b>dynamicip</b></p>
<p>allows reconnecting of already authenticated client from any IP address (the default is to check IP address on reconnect)</p>
<p><b>maproot=</b><i>USER</i>[<b>:</b><i>GROUP</i>]</p>
<p>maps root (uid=0) accesses to given user and group (similarly to maproot option in NFS mounts); <i>USER</i> and <i>GROUP</i> can be given either as name or number; if no group is specified, <i>USER</i>'s primary group is used. Names are resolved on <b>sfsmaster</b> side (see note below).</p>
<p><b>mapall=</b><i>USER</i>[<b>:</b><i>GROUP</i>]</p>
<p>like above but maps all non privileged users (uid!=0) accesses to given user and group (see notes below).</p>
<p><b>minversion=</b><i>VER</i></p>
<p>rejects access from clients older than specified</p>
<p><b>mingoal=</b><i>N</i>, <b>maxgoal=</b><i>N</i></p>
<p>specify range in which goal can be set by users</p>
<p><b>mintrashtime=</b><i>TDUR</i>, <b>maxtrashtime=</b><i>TDUR</i></p>
<p>specify range in which trashtime can be set by users</p>
<p><b>password=</b><i>PASS</i>, <b>md5pass=</b><i>MD5</i></p>
<p>requires password authentication in order to access specified resource</p>
<p><b>alldirs</b></p>
<p>allows to mount any subdirectory of specified directory (similarly to NFS)</p>
<p><b>nonrootmeta</b></p>
<p>allows non-root users to use filesystem mounted in the meta mode (option available only in this mode)</p>
<p>Default options are: <b>ro,maproot=999:999</b>.</p> <h2>NOTES</h2>
<p><i>USER</i> and <i>GROUP</i> names (if not specified by explicit uid/gid number) are resolved on <b>sfsmaster</b> host.</p>
<p>TDUR can be specified as number without time unit (number of seconds) or combination of numbers with time units. Time units are: <b>W</b>,<b>D</b>,<b>H</b>,<b>M</b>,<b>S</b>. Order is important - less significant time units can’t be defined before more significant time units.</p>
<p>Option <b>mapall</b> works in SaunaFS in different way than in NFS, because of using FUSE’s &quot;default_permissions&quot; option. When mapall option is used, users see all objects with uid equal to mapped uid as their own and all other as root’s objects. Similarly objects with gid equal to mapped gid are seen as objects with current user’s primary group and all other objects as objects with group 0 (usually wheel). With <b>mapall</b> option set attribute cache in kernel is always turned off.</p> <h2>EXAMPLES</h2>
<p>•<b>* / ro</b></p>

<p>•<b>192.168.1.0/24 / rw</b></p>

<p>•<b>192.168.1.0/24 / rw,alldirs,maproot=0,password=passcode</b></p>

<p>•<b>10.0.0.0-10.0.0.5 /test rw,maproot=nobody,password=test</b></p>

<p>•<b>10.1.0.0/255.255.0.0 /public rw,mapall=1000:1000</b></p>

<p>•<b>10.2.0.0/16 / rw,alldirs,maproot=0,mintrashtime=2h30m,maxtrashtime=2w</b></p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>sfsmaster(8), sfsmaster.cfg(5)</p>
