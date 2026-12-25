---
title: "tcl_access(3)"
name: "tcl_access"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_access/"
description: "Tcl_Access, Tcl_Stat – check file permissions and other attributes"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_Access, Tcl_Stat - check file permissions and other attributes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_Access(path, mode)
int
Tcl_Stat(path, statPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char <i>*path</i> (in)</dt> 
<dd>Native name of the file to check the attributes of.</dd> 
<dt>int <i>mode</i> (in)</dt> 
<dd>Mask consisting of one or more of <b>R_OK</b>, <b>W_OK</b>, <b>X_OK</b> and <b>F_OK</b>. <b>R_OK</b>, <b>W_OK</b> and <b>X_OK</b> request checking whether the file exists and has read, write and execute permissions, respectively. <b>F_OK</b> just requests a check for the existence of the file.</dd> 
<dt>struct stat <i>*statPtr</i> (out)</dt> 
<dd>The structure that contains the result. <pre>    </pre> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>As of Tcl 8.4, the object-based APIs <b>Tcl_FSAccess</b> and <b>Tcl_FSStat</b> should be used in preference to <b>Tcl_Access</b> and <b>Tcl_Stat</b>, wherever possible. Those functions also support Tcl's virtual filesystem layer, which these do not.</p> <h3>OBSOLETE FUNCTIONS</h3>
<p>There are two reasons for calling <b>Tcl_Access</b> and <b>Tcl_Stat</b> rather than calling system level functions <b>access</b> and <b>stat</b> directly. First, the Windows implementation of both functions fixes some bugs in the system level calls. Second, both <b>Tcl_Access</b> and <b>Tcl_Stat</b> (as well as <b>Tcl_OpenFileChannelProc</b>) hook into a linked list of functions. This allows the possibility to reroute file access to alternative media or access methods.</p>
<p><b>Tcl_Access</b> checks whether the process would be allowed to read, write or test for existence of the file (or other file system object) whose name is <i>path</i>. If <i>path</i> is a symbolic link on Unix, then permissions of the file referred by this symbolic link are tested.</p>
<p>On success (all requested permissions granted), zero is returned. On error (at least one bit in mode asked for a permission that is denied, or some other error occurred), -1 is returned.</p>
<p><b>Tcl_Stat</b> fills the stat structure <i>statPtr</i> with information about the specified file. You do not need any access rights to the file to get this information but you need search rights to all directories named in the path leading to the file. The stat structure includes info regarding device, inode (always 0 on Windows), privilege mode, nlink (always 1 on Windows), user id (always 0 on Windows), group id (always 0 on Windows), rdev (same as device on Windows), size, last access time, last modification time, and creation time.</p>
<p>If <i>path</i> exists, <b>Tcl_Stat</b> returns 0 and the stat structure is filled with data. Otherwise, -1 is returned, and no stat info is given.</p> <h2>KEYWORDS</h2>
<p>stat, access</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-tcl_fsaccess/">Tcl_FSAccess</a>(3tcl), <a href="/docs/linux/man/3-tcl_fsstat/">Tcl_FSStat</a>(3tcl)</p>
