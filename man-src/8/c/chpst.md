---
title: "chpst(8)"
name: "chpst"
section: "8"
letter: "c"
url: "/docs/linux/man/8-chpst/"
description: "chpst – runs a program with a changed process state"
---

<p>chpst – runs a program with a changed process state</p> <h2>SYNOPSIS</h2>
<pre><code>chpst [-vVP012] [-u user] [-U user] [-b argv0] [-e dir] [-/ root] [-C pwd] [-n inc] [-l|-L lock] [-m bytes] [-d bytes] [-o n] [-p n] [-f bytes] [-c bytes] [-t seconds] prog</code></pre><h2>DESCRIPTION</h2>
<p><i>prog</i> consists of one or more arguments.</p>
<p><b>chpst</b> changes the process state according to the given options, and runs <i>prog</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-u <i>[:]user[:group]</i></b></dt> 
<dd>setuidgid. Set uid and gid to the <i>user</i>'s uid and gid, as found in <i>/etc/passwd</i>. If <i>user</i> is followed by a colon and a <i>group</i>, set the gid to <i>group</i>'s gid, as found in <i>/etc/group</i>, instead of <i>user</i>'s gid. If <i>group</i> consists of a colon-separated list of group names, <b>chpst</b> sets the group ids of all listed groups. If <i>user</i> is prefixed with a colon, the <i>user</i> and all <i>group</i> arguments are interpreted as uid and gids respectively, and not looked up in the password or group file. All initial supplementary groups are removed.</dd> 
<dt><b>-U <i>[:]user[:group]</i></b></dt> 
<dd>envuidgid. Set the environment variables $UID and $GID to the <i>user</i>'s uid and gid, as found in <i>/etc/passwd</i>. If <i>user</i> is followed by a colon and a <i>group</i>, set $GID to the <i>group</i>'s gid, as found in <i>/etc/group</i>, instead of <i>user</i>'s gid. If <i>user</i> is prefixed with a colon, the <i>user</i> and <i>group</i> arguments are interpreted as uid and gid respectively, and not looked up in the password or group file.</dd> 
<dt><b>-b <i>argv0</i></b></dt> 
<dd>argv0. Run <i>prog</i> with <i>argv0</i> as the 0th argument.</dd> 
<dt><b>-e <i>dir</i></b></dt> 
<dd>envdir. Set various environment variables as specified by files in the directory <i>dir</i>: If <i>dir</i> contains a file named <i>k</i> whose first line is <i>v</i>, <b>chpst</b> removes the environment variable <i>k</i> if it exists, and then adds the environment variable <i>k</i> with the value <i>v</i>. The name <i>k</i> must not contain =. Spaces and tabs at the end of <i>v</i> are removed, and nulls in <i>v</i> are changed to newlines. If the file <i>k</i> is empty (0 bytes long), <b>chpst</b> removes the environment variable <i>k</i> if it exists, without adding a new variable.</dd> 
<dt><b>-/ <i>root</i></b></dt> 
<dd>chroot. Change the root directory to <i>root</i> before starting <i>prog</i>.</dd> 
<dt><b>-C <i>pwd</i></b></dt> 
<dd>chdir. Change the working directory to <i>pwd</i> before starting <i>prog</i>. When combined with -/, the working directory is changed after the chroot.</dd> 
<dt><b>-n <i>inc</i></b></dt> 
<dd>nice. Add <i>inc</i> to the <b><a href="/docs/linux/man/2-nice/">nice</a></b>(2) value before starting <i>prog</i>. <i>inc</i> must be an integer, and may start with a minus or plus.</dd> 
<dt><b>-l <i>lock</i></b></dt> 
<dd>lock. Open the file <i>lock</i> for writing, and obtain an exclusive lock on it. <i>lock</i> will be created if it does not exist. If <i>lock</i> is locked by another process, wait until a new lock can be obtained.</dd> 
<dt><b>-L <i>lock</i></b></dt> 
<dd>The same as -l, but fail immediately if <i>lock</i> is locked by another process.</dd> 
<dt><b>-m <i>bytes</i></b></dt> 
<dd>limit memory. Limit the data segment, stack segment, locked physical pages, and total of all segment per process to <i>bytes</i> bytes each.</dd> 
<dt><b>-d <i>bytes</i></b></dt> 
<dd>limit data segment. Limit the data segment per process to <i>bytes</i> bytes.</dd> 
<dt><b>-o <i>n</i></b></dt> 
<dd>limit open files. Limit the number of open file descriptors per process to <i>n</i>.</dd> 
<dt><b>-p <i>n</i></b></dt> 
<dd>limit processes. Limit the number of processes per uid to <i>n</i>.</dd> 
<dt><b>-f <i>bytes</i></b></dt> 
<dd>limit output size. Limit the output file size to <i>bytes</i> bytes.</dd> 
<dt><b>-c <i>bytes</i></b></dt> 
<dd>limit core size. Limit the core file size to <i>bytes</i> bytes.</dd> 
<dt><b>-t <i>seconds</i></b></dt> 
<dd>limit CPU time. Limit CPU time to <i>seconds</i> seconds, delivering a SIGXCPU thereafter.</dd> 
<dt><b>-v</b></dt> 
<dd>verbose. Print verbose messages to standard error. This includes warnings about limits unsupported by the system.</dd> 
<dt><b>-V</b></dt> 
<dd>version string. Print a version string to standard error.</dd> 
<dt><b>-P</b></dt> 
<dd>pgrphack. Run <i>prog</i> in a new process group.</dd> 
<dt><b>-0</b></dt> 
<dd>Close standard input before starting <i>prog</i>.</dd> 
<dt><b>-1</b></dt> 
<dd>Close standard output before starting <i>prog</i>.</dd> 
<dt><b>-2</b></dt> 
<dd>Close standard error before starting <i>prog</i>.</dd>
</dl> <h2>EXIT CODES</h2>
<p><b>chpst</b> exits 100 when called with wrong options. It prints an error message and exits 111 if it has trouble changing the process state. Otherwise its exit code is the same as that of <i>prog</i>.</p> <h2>EMULATION</h2>
<p>If <b>chpst</b> is called as <b>envdir</b>, <b>envuidgid</b>, <b>pgrphack</b>, <b>setlock</b>, <b>setuidgid</b>, or <b>softlimit</b>, it emulates the functionality of these programs from the daemontools package respectively.</p> <h2>SEE ALSO</h2>
<p>sv(8), runsv(8), <a href="/docs/linux/man/2-setsid/">setsid</a>(2), runit(8), runit-init(8), runsvdir(8), runsvchdir(8)</p>
<p> <br/> https://smarden.org/runit/ <br/> https://cr.yp.to/daemontools.html</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
