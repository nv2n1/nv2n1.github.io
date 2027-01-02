---
title: "sfsmount(1)"
name: "sfsmount"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfsmount/"
description: "sfsmount – mount Sauna File System"
---

<p>sfsmount – mount Sauna File System</p> <h2>SYNOPSIS</h2>
<pre><code>sfsmount [HOST:[PORT]]:[PATH] [-d] [-f] [-s] [-m] [-n] [-p]
         [-H HOST] [-P PORT] [-S PATH] [-o opt[,opt]...]
sfsmount -h|--help
sfsmount -V|--version</code></pre><h2>DESCRIPTION</h2>
<p>Mount Sauna File System.</p>
<p>General options:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help and exit.</p>
<p><b>-V</b></p>
<p>Display version information and exit.</p>
<p>FUSE options:</p>
<p><b>-d</b>, <b>-o debug</b></p>
<p>Enable debug mode (implies <b>-f</b>).</p>
<p><b>-f</b></p>
<p>Foreground operation.</p>
<p><b>-s</b></p>
<p>Disable multi-threaded operation.</p>
<p>SaunaFS options:</p>
<p><b>-c</b> <i>CFGFILE</i>, <b>-o sfscfgfile=</b><i>CFGFILE</i></p>
<p>Loads file with additional mount options.</p>
<p><b>-m</b>, <b>--meta</b>, <b>-o sfsmeta</b></p>
<p>Mount SFSMETA companion filesystem instead of primary SaunaFS. This allows you to interact with trashed and reserved files. (See NOTES)</p>
<p><b>-n</b>, <b>--nostdopts</b></p>
<p>Omit default mount options (<b>-o allow_other,default_permissions</b>). Equivalent to <b>-o nostdmountoptions</b>.</p>
<p><b>--nonempty</b></p>
<p>Allow mounts over non-empty file/dir. Equivalent to <b>-o nonempty</b>.</p>
<p><b>-p</b>, <b>-o askpassword</b></p>
<p>Prompt for password (interactive version of <b>-o sfspassword=</b><i>PASS</i>).</p>
<p><b>-H</b> <i>HOST</i>, <b>-o sfsmaster=</b><i>HOST</i></p>
<p>Connect with SaunaFS master on <i>HOST</i> (default is sfsmaster).</p>
<p><b>-P</b> <i>PORT</i>, <b>-o sfsport=</b><i>PORT</i></p>
<p>Connect with SaunaFS master on <i>PORT</i> (default is 9421).</p>
<p><b>-B</b> <i>HOST</i>, <b>-o sfsbind=</b><i>HOST</i></p>
<p>Local address to use for connecting with master instead of default one.</p>
<p><b>-S</b> <i>PATH</i>, <b>-o sfssubfolder=</b><i>PATH</i></p>
<p>Mount specified SaunaFS directory (default is <b>/</b>, i.e. whole filesystem).</p>
<p><b>-o enablefilelocks=</b>[0,1]</p>
<p>Enables/disables global file locking (disabled by default).</p>
<p><b>-o sfspassword=</b><i>PASSWORD</i></p>
<p>Authenticate to SaunaFS master with <i>PASSWORD</i>.</p>
<p><b>-o sfsmd5pass=</b><i>MD5</i></p>
<p>Authenticate to SaunaFS master using directly given <i>MD5</i> (only if <b>sfspassword</b> option is not specified).</p>
<p><b>-o tlsconfigfile=</b><i>PATH</i></p>
<p>Path to the TLS configuration file for client-side TLS settings. (there is no default value).</p>
<p><b>-o sfsdelayedinit</b></p>
<p>Connection with master is done in background - with this option mount can be run without network (good for being run from fstab / init scripts etc.).</p>
<p><b>-o sfsacl</b></p>
<p>Enable ACL support (disabled by default).</p>
<p><b>-o sfsaclcacheto=</b><i>SEC</i></p>
<p>Set ACL cache timeout in seconds (default: 1.0).</p>
<p><b>-o sfsaclcachesize=</b><i>N</i></p>
<p>Define ACL cache size in number of entries (0: no cache; default: 1000).</p>
<p><b>-o sfsrwlock=</b><i>0|1</i></p>
<p>When set to 1, parallel reads from the same descriptor are performed (default: 1).</p>
<p><b>-o sfsmkdircopysgid=</b><i>N</i></p>
<p>sgid bit should be copied during mkdir operation (on Linux default: 1, otherwise: 0).</p>
<p><b>-o sfssugidclearmode=</b><i>SMODE</i></p>
<p>Set sugid clear mode (see below).</p>
<p><b>-o sfsdebug</b></p>
<p>Print some SaunaFS-specific debugging information.</p>
<p><b>-o sfscachemode=</b><i>CACHEMODE</i></p>
<p>Set cache mode (see <b>DATA CACHE MODES</b>; default is AUTO).</p>
<p><b>-o sfsattrcacheto=</b><i>SEC</i></p>
<p>Set attributes cache timeout in seconds (default: 1.0).</p>
<p><b>-o sfsentrycacheto=</b><i>SEC</i></p>
<p>Set file entry cache timeout in seconds (default: 0.0, i.e. no cache).</p>
<p><b>-o sfsdirentrycacheto=</b><i>SEC</i></p>
<p>Set directory entry cache timeout in seconds (default: 1.0).</p>
<p><b>-o sfswritecachesize=</b><i>N</i></p>
<p>Specify write cache size in MiB (in range: 16..2048 - default: 128).</p>
<p><b>-o sfschunkserverwavewriteto=</b><i>MSEC</i></p>
<p>Set timeout for executing each wave of a write operation in milliseconds (default: 50).</p>
<p><b>-o sfscacheperinodepercentage=</b><i>N</i></p>
<p>Specify what part of the write cache non occupied by other inodes can a single inode occupy (measured in %). E.g. When N=75 and the inode X uses 10 MiB, and all other inodes use 20 MiB out of 100 MiB cache, X can use 50 MiB more (since 75% of 80 MiB is 60 MiB). Default: 25.</p>
<p><b>-o sfschunkserverreadto=</b><i>MSEC</i></p>
<p>Set timeout for whole communication with a chunkserver during read operation in milliseconds (default: 2000).</p>
<p><b>-o sfschunkserverwriteto=</b><i>MSEC</i></p>
<p>Set chunkserver response timeout during write operation in milliseconds (default: 5000).</p>
<p><b>-o sfschunkserverrtt=</b><i>MSEC</i></p>
<p>Set timeout after which SYN packet is considered lost during the first retry of connecting a chunkserver (default: 200).</p>
<p><b>-o sfschunkserverconnectreadto=</b><i>MSEC</i></p>
<p>Set timeout for connecting with chunkservers during read operation in milliseconds (default: 2000).</p>
<p><b>-o sfschunkserverwavereadto=</b><i>MSEC</i></p>
<p>Set timeout for executing each wave of a read operation in milliseconds (default: 500).</p>
<p><b>-o sfschunkservertotalreadto=</b><i>MSEC</i></p>
<p>Set timeout for the whole communication with chunkservers during a read operation in milliseconds (default: 2000).</p>
<p><b>-o cacheexpirationtime=</b><i>MSEC</i></p>
<p>Set timeout for read cache entries to be considered valid in milliseconds. 0 disables cache (default: 1000).</p>
<p><b>-o readbuffersexpirationtime=</b><i>MSEC</i></p>
<p>Set timeout for read cache buffers to expire. Read buffers will be recycled among read operations to save allocation and deallocation of that memory. Those buffers will be held aside for this amount of milliseconds before releasing them (default: 1000).</p>
<p><b>-o readaheadmaxwindowsize=</b><i>KB</i></p>
<p>Set max value of readahead window per single descriptor in kibibytes (default: 16384).</p>
<p><b>-o readcachemaxsizepercentage=</b><i>P</i></p>
<p>Set percentage of system memory used for max value of read cache size (default: 60%).</p>
<p><b>-o readworkers=</b><i>N</i></p>
<p>Define number of read workers (default: 30).</p>
<p><b>-o maxreadaheadrequests=</b><i>N</i></p>
<p>Define number of readahead requests per inode (default: 2).</p>
<p><b>-o sfsrlimitnofile=</b><i>N</i></p>
<p>Try to change limit of simultaneously opened file descriptors on startup (default: 100000).</p>
<p><b>-o sfsnice=</b><i>LEVEL</i></p>
<p>Try to change nice level to specified value on startup (default: -19).</p>
<p><b>-o sfswriteworkers=</b><i>N</i></p>
<p>Define number of write workers (default: 10).</p>
<p><b>-o sfswritewindowsize=</b><i>N</i></p>
<p>Define write window size (in blocks) for each chunk (default: 15).</p>
<p><b>-o sfsmemlock</b></p>
<p>Try to lock memory (must be enabled at build time).</p>
<p><b>-o sfsdonotrememberpassword</b></p>
<p>Do not remember password in memory - more secure, but when session is lost then new session is created without password.</p>
<p><b>-o sfsioretries=</b><i>N</i></p>
<p>Specify number of retries before I/O error is returned (default: 30).</p>
<p><b>-o sfsreportreservedperiod=</b><i>N</i></p>
<p>Specify interval for reporting reserved inodes in seconds (default: 30).</p>
<p><b>-o sfsiolimits=</b><i>PATH</i></p>
<p>Specify local I/O limiting configuration file (default: no I/O limiting).</p>
<p><b>-o symlinkcachetimeout=</b><i>N</i></p>
<p>Set timeout value for symlink cache timeout in seconds. Default value is 3600.</p>
<p><b>-o bandwidthoveruse=</b><i>N</i></p>
<p>Define ratio of allowed bandwidth overuse when fetching data. Default value is 1.0. This option is effective only with N+M goals (erasure codes).</p>
<p><b>-o nostdmountoptions</b></p>
<p>Equivalent to <b>--nostdopts</b> (<b>-n</b>) option for use in fstab.</p>
<p><b>-o nonempty</b></p>
<p>Equivalent to <b>--nonempty</b> option for use in fstab.</p>
<p><b>-o sfsuseinodebasedwritealgorithm=</b><i>0|1</i></p>
<p>Use inode based write algorithm when set to 1. Use chunk based write algorithm when set to 0. Though chunk based algorithm is faster in most cases, inode based algorithm may prove useful in some scenarios (default: 0).</p>
<p><b>-o sfsignoreflush=</b><i>0|1</i></p>
<p>Advanced: use with caution. Ignore flush usual behavior by replying SUCCESS to it immediately. Targets fast creation of small files, but may cause data loss during crashes when allegedly flushed data is still being processed (default: 0).</p>
<p><b>-o sfsdirectio=</b><i>0|1</i></p>
<p>Whether to use FUSE DirectIO. This may improve performance when reading large files under certain conditions.</p>
<p><b>-o limitglibcmallocarenas=</b><i>N</i></p>
<p>Linux only: limit glibc malloc arenas to given value - prevents from using huge amount of virtual memory. This can influence performance by reducing memory fragmentation and improving cache locality, but it may also lead to contention and reduced parallelism in multi-threaded applications. Use it in constrained memory environments, recommended values are 4 or 8. (default is 0: disabled or let glibc decide).</p>
<p><b>-o malloctrimperiod=</b><i>MSEC</i></p>
<p>Linux only: call malloc_trim on a periodical basis - prevents from using huge amount of virtual memory by returning already freed memory to OS. This can influence performance by increasing memory fragmentation and worsening cache locality. Use it in constrained memory environments, recommended values are 300 or 1000. Minimum value is 100 to avoid excessive calls to malloc_trim. (default is 0: disabled periodic trimming).</p>
<p><b>-o sfslognotificationarea=</b><i>0|1</i></p>
<p>Enable/disable logging to Linux notification area (default: 0).</p>
<p><b>-o sfsmessagesuppressionperiod=</b><i>N</i></p>
<p>Set period of message suppression in seconds for logging on notification area (default: 10).</p>
<p><b>-o statfscachetimeout=</b><i>MSEC</i></p>
<p>Set statfs cache timeout in milliseconds. When equal to 0 the cache is disabled (default: 0).</p>
<p><b>-o usequotainvolumesize=</b><i>0|1</i></p>
<p>When set to 1, use the user and group specific quota hard limit to calculate the volume size (default: 0).</p>
<p><b>-o maxwaitretrytime=</b><i>SECS</i></p>
<p>Set the maximum wait time in seconds for retrying a master server communication attempt in seconds (default: 10).</p>
<p><b>-o mastercommsleeptimedivisor=</b><i>N</i></p>
<p>Specify the number of retry attempts between each increase of the master-communication sleep interval. The client starts with a 1 second pause and adds 1 second every N retries, up to the maxwaitretrytime limit. When reconnecting, the client makes up to sfsioretries attempts, applying the computed pause at each zero-based retry. For example, with mastercommsleeptimedivisor=2, maxwaitretrytime=3 and sfsioretries=10 the sleep intervals are: try 0 → 1 s, try 1 → 1 s, try 2 → 2 s, try 3 → 2 s, try 4 → 3 s, then 3 s for all subsequent retries until reaching the last retry counter index, which would be try 9 (default: 3).</p>
<p>General mount options (see <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) manual):</p>
<p><b>-o rw</b> | <b>-o ro</b></p>
<p>Mount file-system in read-write (default) or read-only mode respectively.</p>
<p><b>-o suid</b> | <b>-o nosuid</b></p>
<p>Enable or disable suid/sgid attributes to work.</p>
<p><b>-o dev</b> | <b>-o nodev</b></p>
<p>Enable or disable character or block special device files interpretation.</p>
<p><b>-o exec</b> | <b>-o noexec</b></p>
<p>Allow or disallow execution of binaries.</p> <h2>DATA CACHE MODES</h2>
<p>There are three cache modes: <b>NO</b>, <b>YES</b> and <b>AUTO</b>. Default option is <b>AUTO</b> and you shouldn’t change it unless you really know what you are doing. In <b>AUTO</b> mode data cache is managed automatically by sfsmaster.</p>
<p><b>NO</b>, <b>NONE</b> or <b>NEVER</b></p>
<p>never allow files data to be kept in cache (safest but can reduce efficiency)</p>
<p><b>YES</b> or <b>ALWAYS</b></p>
<p>always allow files data to be kept in cache (dangerous)</p>
<p><b>AUTO</b></p>
<p>file cache is managed by sfsmaster automatically (should be very safe and efficient)</p> <h2>SUGID CLEAR MODE</h2>
<p>SMODE can be set to:</p>

<p>•<b>NEVER</b> - SFS will not change suid and sgid bit on chown</p>

<p>•<b>ALWAYS</b> - clear suid and sgid on every chown - safest operation</p>

<p>•<b>OSX</b> - standard behavior in OS X and Solaris (chown made by unprivileged user clear suid and sgid)</p>

<p>•<b>BSD</b> - standard behavior in BSD systems (like in OSX, but only when something is really changed)</p>

<p>•<b>EXT</b> - standard behavior in most file systems on Linux (directories not changed, others: suid cleared always, sgid only when group exec bit is set)</p>

<p>•<b>SFS</b> - standard behavior in SFS on Linux (like EXT but directories are changed by unprivileged users)</p>
<p>SMODE extra info:</p>
<p>btrfs, ext2, ext3, ext4, hfs[+], jfs, ntfs and reiserfs on Linux work as <i>EXT</i>.</p>
<p>Only sfs on Linux works a little different. Beware that there is a strange operation - chown(-1,-1) which is usually converted by a kernel into something like <i>chmod ug-s</i>, and therefore can’t be controlled by SFS as <i>chown</i></p> <h2>FSTAB</h2>
<p>You can define your /etc/fstab SaunaFS share like this:</p>
 <pre>saunafs-master:/ /mnt/saunafs safs default 0 0</pre> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>NOTES</h2>
<p>The metadata mount point has two directories available: <i>trash</i> and <i>reserved</i>.</p>
<p>In <i>trash</i> you can see files that have been deleted but are still being kept in master trash. You can undelete them by moving the files into <i>trash/undel</i>, and delete permanently by deleting them again.</p>
<p>There is a bug with this though. See BUGS for more details.</p> <h2>BUGS</h2>
<p>Due to a limit in the protocol, the metadata mount point can at most return the first 1 million trash/reserved files. To see more, you will need to either delete or undelete the existing files. Older versions of master (4.9.0 or earlier) will crash when reading a lot of files in trash/reserved. After more than 1 million files in trash/reserved, it becomes unsafe to read trash on those versions.</p>
<p>This limit was fixed and removed in master and sfsmount version 5.3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>sfsmaster(8) sfs(7), <a href="/docs/linux/man/8-mount/">mount</a>(8)</p>
