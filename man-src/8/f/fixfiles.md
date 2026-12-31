---
title: "fixfiles(8)"
name: "fixfiles"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fixfiles/"
description: "fixfiles – fix file SELinux security contexts."
---

<p>fixfiles – fix file SELinux security contexts.</p>
 <h2>SYNOPSIS</h2>
<p>fixfiles [-v] [-F] [-M] [-f] [-T nthreads] relabel</p><p>fixfiles [-v] [-F] [-T nthreads] { check | restore | verify } dir/file ...</p><p>fixfiles [-v] [-F] [-B | -N time ] [-T nthreads] { check | restore | verify }</p><p>fixfiles [-v] [-F] [-T nthreads] -R rpmpackagename[,rpmpackagename...] { check | restore | verify }</p><p>fixfiles [-v] [-F] [-T nthreads] -C PREVIOUS_FILECONTEXT { check | restore | verify }</p><p>fixfiles [-F] [-M] [-B] [-T nthreads] onboot</p><h2>DESCRIPTION</h2>
<p>This manual page describes the <b>fixfiles</b> script.</p>
<p>This script is primarily used to correct the security context database (extended attributes) on filesystems.</p>
<p>It can also be run at any time to relabel when adding support for new policy, or just check whether the file contexts are all as you expect. By default it will relabel all mounted ext2, ext3, ext4, gfs2, xfs, jfs and btrfs file systems as long as they do not have a security context mount option. You can use the -R flag to use rpmpackages as an alternative. The file /etc/selinux/fixfiles_exclude_dirs can contain a list of directories excluded from relabeling.</p>
<p><b>fixfiles onboot</b> will setup the machine to relabel on the next reboot.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-B</b></dt> 
<dd>If specified with onboot, this fixfiles will record the current date in the /.autorelabel file, so that it can be used later to speed up labeling. If used with restore, the restore will only affect files that were modified today.</dd> 
<dt><b>-F</b></dt> 
<dd>Force reset of context to match file_context for customizable files  </dd> 
<dt><b>-f</b></dt> 
<dd>Clear /tmp directory with out prompt for removal.  </dd> 
<dt><b>-R rpmpackagename[,rpmpackagename...]</b></dt> 
<dd>Use the rpm database to discover all files within the specified packages and restore the file contexts.</dd> 
<dt><b>-C PREVIOUS_FILECONTEXT</b></dt> 
<dd>Run a diff on the PREVIOUS_FILECONTEXT file to the currently installed one, and restore the context of all affected files.  </dd> 
<dt><b>-N time</b></dt> 
<dd>Only act on files created after the specified date. Date must be specified in &quot;YYYY-MM-DD HH:MM&quot; format. Date field will be passed to find --newermt command.  </dd> 
<dt><b>-M</b></dt> 
<dd>Bind mount filesystems before relabeling them, this allows fixing the context of files or directories that have been mounted over.  </dd> 
<dt><b>-v</b></dt> 
<dd>Modify verbosity from progress to verbose. (Run restorecon with -v instead of -p)  </dd> 
<dt><b>-T nthreads</b></dt> 
<dd>Use parallel relabeling, see <b><a href="/docs/linux/man/8-setfiles/">setfiles</a>(8)</b>  </dd>
</dl> <h2>ARGUMENTS</h2>
<p>One of:</p>
<dl> 
<dt><b>check | verify</b></dt> 
<dd>print any incorrect file context labels, showing old and new context, but do not change them.</dd> 
<dt><b>restore</b></dt> 
<dd>change any incorrect file context labels.</dd> 
<dt><b>relabel</b></dt> 
<dd>Prompt for removal of contents of /tmp directory and then change any incorrect file context labels to match the install file_contexts file.</dd> 
<dt><b>[[dir/file] ... ]</b></dt> 
<dd>List of files or directories trees that you wish to check file context on.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>Relabel the whole filesystem, except paths listed in /etc/selinux/fixfiles_exclude_dirs
# fixfiles relabel
Schedule the machine to relabel on the next boot and force relabeling of customizable types
# fixfiles -F onboot
Check labeling of all files from the samba package (while not changing any labels)
# fixfiles -R samba check
</pre> <h2>AUTHOR</h2>
<p>This man page was written by Richard Hally &lt;rhally@mindspring.com&gt;. The script was written by Dan Walsh &lt;dwalsh@redhat.com&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-setfiles/">setfiles</a></b>(8), <b><a href="/docs/linux/man/8-restorecon/">restorecon</a></b>(8)</p>
