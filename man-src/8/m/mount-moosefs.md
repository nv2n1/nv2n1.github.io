---
title: "mount.moosefs(8)"
name: "mount-moosefs"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mount-moosefs/"
description: "mfsmount – mount MooseFS"
---

<p>mfsmount – mount MooseFS</p> <h2>SYNOPSIS</h2>
<p>mfsmount [HOST[:PORT]:[PATH]] [options] mountpoint</p><p>mfsmount -h|--help</p><p>mfsmount -V|--version</p><p>Since 3.0.75 (Linux only):</p><p>mount -t moosefs [options] [HOST[:PORT]:[PATH]] mountpoint</p><h2>DESCRIPTION</h2>
<p>Mount MooseFS.</p> <h2>OPTIONS</h2> <h3>GENERAL OPTIONS</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display help and exit</dd> 
<dt><b>-V</b></dt> 
<dd>display version information and exit</dd>
</dl> <h3>FUSE OPTIONS</h3>
<dl> 
<dt><b>-d</b>, <b>-o debug</b></dt> 
<dd>enable debug mode (implies <b>-f</b>)</dd> 
<dt><b>-f</b></dt> 
<dd>foreground operation</dd> 
<dt><b>-s</b></dt> 
<dd>disable multi-threaded operation</dd>
</dl> <h3>MOOSEFS OPTIONS</h3>
<dl> 
<dt><b>-c</b> <i>CFGFILE</i>, <b>-o mfscfgfile=</b><i>CFGFILE</i></dt> 
<dd>loads file with additional mount options</dd> 
<dt><b>-m</b>, <b>--meta</b>, <b>-o mfsmeta</b></dt> 
<dd>mount MFSMETA companion filesystem instead of primary MooseFS</dd> 
<dt><b>-n</b></dt> 
<dd>omit default mount options (<b>-o allow_other</b>)</dd> 
<dt><b>-p</b></dt> 
<dd>prompt for password (interactive version of <b>-o mfspassword=</b><i>PASS</i>)</dd> 
<dt><b>-H</b> <i>HOST</i>, <b>-o mfsmaster=</b><i>HOST</i></dt> 
<dd>connect with MooseFS master on <i>HOST</i> (default is mfsmaster)</dd> 
<dt><b>-P</b> <i>PORT</i>, <b>-o mfsport=</b><i>PORT</i></dt> 
<dd>connect with MooseFS master on <i>PORT</i> (default is 9421)</dd> 
<dt><b>-B</b> <i>IP</i>, <b>-o mfsbind=</b><i>IP</i></dt> 
<dd>local address to use for connecting with master instead of default one</dd> 
<dt><b>-L</b> <i>IP</i>, <b>-o mfsproxy=</b><i>IP</i></dt> 
<dd>define listen ip address of local master proxy for communication with tools (default: 127.0.0.1)</dd> 
<dt><b>-S</b> <i>PATH</i>, <b>-o mfssubfolder=</b><i>PATH</i></dt> 
<dd>mount specified MooseFS directory (default is /, i.e. whole filesystem)</dd> 
<dt><b>-o mfspassword=</b><i>PASSWORD</i></dt> 
<dd>authenticate to MooseFS master with <i>PASSWORD</i></dd> 
<dt><b>-o mfspassfile=</b><i>FILENAME</i></dt> 
<dd>authenticate to MooseFS master with password stored in first line of file pointed by <i>FILENAME</i></dd> 
<dt><b>-o mfsmd5pass=</b><i>MD5</i></dt> 
<dd>authenticate to MooseFS master using directly given <i>MD5</i> (only if <b>mfspassword</b> option is not specified)</dd> 
<dt><b>-o mfsdonotrememberpassword</b></dt> 
<dd>do not remember password in memory - more secure, but when session is lost then new session is created without password</dd> 
<dt><b>-o mfsdebug</b></dt> 
<dd>print some MooseFS-specific debugging information</dd> 
<dt><b>-o mfsmemlock</b></dt> 
<dd>try to lock memory (all allocated memory will be mapped to physical RAM - which also means no swapping)</dd> 
<dt><b>-o allowoomkiller</b></dt> 
<dd>do not disable out of memory killer (Linux only)</dd> 
<dt><b>-o mfslimitarenas=</b><i>N</i></dt> 
<dd>if N&gt;0 then limit glibc malloc arenas (Linux only - default: 4)</dd> 
<dt><b>-o mfsflattrash</b></dt> 
<dd>use flat trash structure in meta (option added for compatibility reasons - since version 3.0.64 trash is split into 4096 subfolders which reduces problems with big trashes)</dd> 
<dt><b>-o mfsdelayedinit</b></dt> 
<dd>connection with master is done in background - with this option mount can be run without network (good for being run from fstab / init scripts etc.)</dd> 
<dt><b>-o mfsmkdircopysgid=</b><i>N</i></dt> 
<dd>sgid bit should be copied during mkdir operation (default depends on operating system)</dd> 
<dt><b>-o mfssugidclearmode=</b><i>SMODE</i></dt> 
<dd>set sugid clear mode (see <b>SUGID CLEAR MODES</b>; default depends on operating system)</dd> 
<dt><b>-o mfscachemode=</b><i>CMODE</i></dt> 
<dd>set cache mode (see <b>DATA CACHE MODES</b>; default is AUTO)</dd> 
<dt><b>-o mfscachefiles</b></dt> 
<dd>(deprecated) preserve file data in cache (equivalent to '<b>-o mfscachemode=YES</b>')</dd> 
<dt><b>-o mfsreaddirplusminto=</b><i>SEC</i></dt> 
<dd>set minimal entry/attributes cache timeout for readdirplus in seconds (default: 0.0001)</dd> 
<dt><b>-o mfsattrcacheto=</b><i>SEC</i></dt> 
<dd>set attributes cache timeout in seconds (default: 1.0)</dd> 
<dt><b>-o mfsxattrcacheto=</b><i>SEC</i></dt> 
<dd>set extended attributes (xattr) cache timeout in seconds (default: 30.0)</dd> 
<dt><b>-o mfsentrycacheto=</b><i>SEC</i></dt> 
<dd>set file entry cache timeout in seconds (default: 0.0, i.e. no cache)</dd> 
<dt><b>-o mfsdirentrycacheto=</b><i>SEC</i></dt> 
<dd>set directory entry cache timeout in seconds (default: 1.0)</dd> 
<dt><b>-o mfsnegentrycacheto=</b><i>SEC</i></dt> 
<dd>set negative entry cache timeout in seconds (default: 0.0)</dd> 
<dt><b>-o mfssymlinkcacheto=</b><i>SEC</i></dt> 
<dd>set symbolic link cache timeout in seconds (default: 300.0)</dd> 
<dt><b>-o mfsgroupscacheto=</b><i>SEC</i></dt> 
<dd>set supplementary groups cache timeout in seconds (default: 300.0); setting this value to 0 disables supplementary groups support</dd> 
<dt><b>-o mfsrlimitnofile=</b><i>N</i></dt> 
<dd>try to change limit of simultaneously opened file descriptors on startup (default: 100000)</dd> 
<dt><b>-o mfsnice=</b><i>LEVEL</i></dt> 
<dd>try to change nice level to specified value on startup (default: -19)</dd> 
<dt><b>-o mfswritecachesize=</b><i>N</i></dt> 
<dd>specify write cache size in MiB (in range: 16..2048 - default: 256)</dd> 
<dt><b>-o mfsreadaheadsize=</b><i>N</i></dt> 
<dd>define size of all read ahead buffers in MiB (in range: 16..2048 - default: 256)</dd> 
<dt><b>-o mfsreadaheadleng=</b><i>N</i></dt> 
<dd>define amount of bytes to be additionally read (in range: 128KiB..2MiB - default: 1048576)</dd> 
<dt><b>-o mfsreadaheadtrigger=</b><i>N</i></dt> 
<dd>define amount of bytes read sequentially that turns on read ahead (default: 10 * <b>mfsreadaheadleng</b>)</dd> 
<dt><b>-o mfserroronlostchunk</b></dt> 
<dd>when all known chunkservers are connected to the master and the required chunk is missing then immediately finish I/O and return an error</dd> 
<dt><b>-o mfserroronnospace</b></dt> 
<dd>when all known chunkservers are connected to the master and there is no free space then immediately finish I/O and return an error</dd> 
<dt><b>-o mfsioretries=</b><i>N</i></dt> 
<dd>specify number of retries before I/O error is returned (default: 30)</dd> 
<dt><b>-o mfstimeout=</b><i>N</i></dt> 
<dd>define maximum timeout in seconds before I/O error is returned (default: 0 - which means no timeout)</dd> 
<dt><b>-o mfslogretry=</b><i>N</i></dt> 
<dd>define minimal retry counter on which system will start log I/O messages (default: 5)</dd> 
<dt><b>-o mfsfsyncmintime=</b><i>SEC</i></dt> 
<dd>force fsync before last file close when file was opened/created at least SEC seconds earlier (default: 0.0 - always do fsync before close)</dd> 
<dt><b>-o mfspreflabels=</b><i>LABELEXPR</i></dt> 
<dd>specify preferred labels for choosing chunkservers during I/O</dd> 
<dt><b>-o mfsnoxattrs</b></dt> 
<dd>turn off xattr support</dd> 
<dt><b>-o mfsnoposixlocks</b></dt> 
<dd>turn off support for global posix locks (lockf + ioctl) - locks will work locally</dd> 
<dt><b>-o mfsnobsdlocks</b></dt> 
<dd>turn off support for global BSD locks (flock) - locks will work locally</dd>
</dl> <h3>MOUNT OPTIONS</h3>
<p>General mount options (see <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) manual):</p>
<dl> 
<dt><b>-o rw</b>|<b>-o ro</b></dt> 
<dd>Mount file-system in read-write (default) or read-only mode respectively.</dd> 
<dt><b>-o suid</b>|<b>-o nosuid</b></dt> 
<dd>Enable or disable suid/sgid attributes to work.</dd> 
<dt><b>-o dev</b>|<b>-o nodev</b></dt> 
<dd>Enable or disable character or block special device files interpretation.</dd> 
<dt><b>-o exec</b>|<b>-o noexec</b></dt> 
<dd>Allow or disallow execution of binaries.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>mfsmount.cfg</b></dt> 
<dd>configuration file for MooseFS mount daemon; refer to <b>mfsmount.cfg</b>(5) manual for details</dd>
</dl> <h2>NOTES</h2> <h3>SUGID CLEAR MODE</h3>
<p>During attribute change file systems sometimes clear flags suid and/or sgid. Behavior is different on different file systems. MFS tries to mimic behavior of most popular file system on given operating systems.</p>
<dl> 
<dt><b>NEVER</b></dt> 
<dd>MFS will not change suid and sgid bit on chown</dd> 
<dt><b>ALWAYS</b></dt> 
<dd>clear suid and sgid on every chown - safest operation</dd> 
<dt><b>OSX</b></dt> 
<dd>standard behavior in OS X and Solaris (chown made by unprivileged user clear suid and sgid)</dd> 
<dt><b>BSD</b></dt> 
<dd>standard behavior in *BSD systems (like in OSX, but only when something is really changed)</dd> 
<dt><b>EXT</b></dt> 
<dd>standard behavior in most file systems on Linux (directories not changed, others: suid cleared always, sgid only when group exec bit is set)</dd> 
<dt><b>XFS</b></dt> 
<dd>standard behavior in XFS on Linux (like EXT but directories are changed by unprivileged users)</dd>
</dl> <h3>DATA CACHE MODES</h3>
<p>There are four cache modes: <b>DIRECT</b>, <b>NO</b>, <b>YES</b> and <b>AUTO</b>. Default option is <b>AUTO</b> and you shuldn't change it unless you really know what you are doing. In <b>AUTO</b> mode data cache is managed automatically by mfsmaster.</p>
<dl> 
<dt><b>DIRECT</b></dt> 
<dd>forces direct io (bypasses cache)</dd> 
<dt><b>NO</b>,<b>NONE</b> or <b>NEVER</b></dt> 
<dd>never allow files data to be kept in cache (safest but can reduce efficiency)</dd> 
<dt><b>YES</b> or <b>ALWAYS</b></dt> 
<dd>always allow files data to be kept in cache (dangerous)</dd> 
<dt><b>AUTO</b></dt> 
<dd>file cache is managed by mfsmaster automatically (should be very safe and efficient)</dd>
</dl> <h3>LABEL EXPRESSIONS</h3>
<p><b>LABELEXPR</b> grammar:</p>
<dl> 
<dt><i>LABELEXPR</i></dt> 
<dd>-&gt; <i>S</i> <b>;</b> <i>LABELEXPR</i> | <i>S</i></dd> 
<dt><i>S</i></dt> 
<dd>-&gt; <i>S</i> <b>+</b> <i>M</i> | <i>M</i></dd> 
<dt><i>M</i></dt> 
<dd>-&gt; <i>M</i> <i>L</i> | <i>L</i></dd> 
<dt><i>L</i></dt> 
<dd>-&gt; <b>a</b> .. <b>z</b> | <b>A</b> .. <b>Z</b> | <b>(</b> <i>S</i> <b>)</b> | <b>[</b> <i>S</i> <b>]</b></dd>
</dl>
<p>Subexpressions should be placed in priority order. Up to nine subexpressions (priorities) can be specified.</p> <h3>FSTAB</h3>
<p>On most Unix systems mfsmount can be invoked automatically from <b>/etc/fstab</b>. Be aware that <b>rw</b> or <b>ro</b> option has to be specified in <i>options</i>. Also on many systems there should be option which informs the system that this mountpoint should be mounted after starting networking services (options such as <b>_netdev</b> or <b>late</b>).</p>
<p>Linux:</p>
<p><b>mfsmount</b> <i>mountpoint</i> <b>fuse</b> <i>options</i> 0 0</p>
<p>*BSD:</p>
<p><b>mfsmount_magic</b> <i>mountpoint</i> <b>moosefs</b> <i>options</i><b>,mountprog=/usr/local/bin/mfsmount</b> 0 0</p>
<p>Since version 3.0.75 alternative form can be used:</p>
<p>Linux:</p>
<p><i>HOST</i>[<b>:</b><i>PORT</i>]<b>:</b>[<i>PATH</i>] <i>mountpoint</i> <b>moosefs</b> <i>options</i> 0 0</p>
<p>*BSD:</p>
<p><i>HOST</i>[<b>:</b><i>PORT</i>]<b>:</b>[<i>PATH</i>] <i>mountpoint</i> <b>moosefs</b> <i>options</i><b>,mountprog=/usr/local/bin/mfsmount</b> 0 0</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmaster</b>(8), <b>mfstools</b>(1), <b>mfsmount.cfg</b>(5), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p>
