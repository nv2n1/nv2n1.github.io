---
title: "lfs-project(1)"
name: "lfs-project"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-project/"
description: "lfs-project – Change or list project attribute for specified file or directory."
---

<p>lfs-project – Change or list project attribute for specified file or directory.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs project</code></td> <td>[<b>-p</b>|<b>--proj-inherit</b>|<b>--inherit</b> <i>ID</i>] [<b>-d</b>|<b>--directory</b>] [<b>-r</b>|<b>--recursive</b>] [<b>-s</b>|<b>--set-inherit</b>] <i>FILE</i>|<i>DIRECTORY</i>...</td> </tr>
</table><table> <tr> <td><code>lfs project</code></td> <td><b>-c</b>|<b>--check</b> [<b>-0</b>|<b>--print0</b>]] [<b>-d</b>|<b>--directory</b>] [<b>-p</b>|<b>--proj-inherit</b>|<b>--inherit</b> <i>ID</i>] [<b>-r</b>|<b>--recursive</b>] <i>FILE</i>|<i>DIRECTORY</i>...</td> </tr>
</table><table> <tr> <td><code>lfs project</code></td> <td><b>-C</b>|<b>--clear</b> [<b>-d</b>|<b>--directory</b>] [<b>-k</b>|<b>--keep</b>] [<b>-r</b>|<b>--recursive</b>] <i>FILE</i>|<i>DIRECTORY</i>...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>lfs project</b> can list or change the numeric project ID and flags stored on individual <i>FILE</i>(s) or <i>DIRECTORIES</i>. Only one numeric project ID can be stored on each file, similar to the numeric User ID (UID) or Group ID (GID), but the ProjID does not affect Unix file access permissions as they do. The Project ID interface is compatible with existing tools like <b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1) and <b><a href="/docs/linux/man/1-lsattr/">lsattr</a></b>(1) from <b>e2fsprogs</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-0</b>, <b>--print0</b></dt> 
<dd>Print pathnames returned by -c with a trailing NUL, suitable for use by <b>'xargs -0 lfs project -p'.</b></dd> 
<dt><b>-c</b>, <b>--check</b></dt> 
<dd>Check project ID and inherit flag on specified <i>FILE</i>(s) or <i>DIRECTORY</i>. If <b>-p</b>|<b>--proj-inherit</b>|<b>--inherit</b> is not given, then use the project ID on the top-level directory, otherwise use the specified <i>ID</i>. If checking a directory and/or recursively, print only files that do not match <i>ID</i>.</dd> 
<dt><b>-C</b>, <b>--clear</b></dt> 
<dd>Clear inherit attribute and reset project <i>ID</i> to 0 for <i>FILE</i> or <i>DIRECTORY</i>. If the <b>-d</b>|<b>--directory</b> option is set, then clear only the directory itself.</dd> 
<dt><b>-d</b>, <b>--directory</b></dt> 
<dd>Show the directory's own project ID and flags, override <b>-r</b>|<b>--recursive</b> option.</dd> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>Keep the project ID unchanged. Can only be specified with <b>-C</b>|<b>--clear</b>.</dd> 
<dt><b>-p</b>, <b>--proj-inherit</b>|<b>--inherit</b></dt> 
<dd>Set project ID and inherit flag on the <i>FILE</i>(s) or <i>DIRECTORIES.</i> Set project ID with given value for the specified <i>FILE</i> or <i>DIRECTORY</i>.</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>Recursively apply lfs project on all descendants of the <i>DIRECTORY</i>.</dd> 
<dt><b>-p</b>, <b>--proj-inherit</b><i>&quot;</i><b><i>ID&quot;</i></b></dt> 
<dd>Set project <i>ID</i> with given value for the specified file or directory. The project ID is a 32-bit integer (excluding 4294967295) or a project name as listed in the <b>/etc/projid</b>(5) file. A username or group name can be used in place of a project name by specifying <b>u:</b><i>USERNAME</i> or <b>user:</b><i>USERNAME</i> or <b>g:</b><i>GROUPNAME</i> or <b>group:</b><i>GROUPNAME</i> respectively, though this name will not be shown in place of the numeric ID.</dd> 
<dt><b>-s</b>, <b>--set-inherit</b></dt> 
<dd>Set the <b>PROJID_INHERIT</b> attribute on directories, so that new files and subdirectories created therein will inherit the project ID and attribute from the parent.</dd>
</dl> <h2>EXAMPLES</h2>
<p>set directory quota on <b>/mnt/lustre/dir1,</b> all descendants' project ID and inherit attribute are set:</p> <pre><b>$ lfs project -srp 1000 /mnt/lustre/dir1</b></pre> 
<p>Check directory <b>/mnt/lustre/dir1,</b> whether all files and directories ID are 1000, inherit attribute is properly set for all directories, print mismatch if any are found:</p> <pre><b>$ lfs project -cr -p 1000 /mnt/lustre/dir1</b></pre>  <h2>AVAILABILITY</h2>
<p><b>lfs project</b> is part of the <b>lustre</b>(7) filesystem package since release 2.11.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chattr/">chattr</a></b>(1), <b>lfs</b>(1), <b>lfs-quota</b>(1), <b><a href="/docs/linux/man/1-lsattr/">lsattr</a></b>(1), <b><a href="/docs/linux/man/1-xargs/">xargs</a></b>(1), <b>mdt.enable_chprojid_gid</b>(4), <b><a href="/docs/linux/man/5-projid/">projid</a></b>(5)</p>
