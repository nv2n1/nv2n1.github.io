---
title: "setfiles(8)"
name: "setfiles"
section: "8"
letter: "s"
url: "/docs/linux/man/8-setfiles/"
description: "setfiles – set SELinux file security contexts."
---

<p>setfiles – set SELinux file security contexts.</p>
 <h2>SYNOPSIS</h2>
<pre><code>setfiles [-c policy] [-C] [-d] [-l] [-m] [-n] [-e directory] [-E] [-p] [-s] [-v] [-W] [-F] [-U] [-I|-D] [-T nthreads] [-A] spec_file pathname ...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page describes the <b>setfiles</b> program.</p>
<p>This program is primarily used to initialize the security context fields (extended attributes) on one or more filesystems (or parts of them). Usually it is initially run as part of the SELinux installation process (a step commonly known as labeling).</p>
<p>It can also be run at any other time to correct inconsistent labels, to add support for newly-installed policy or, by using the <b>-n</b> option, to passively check whether the file contexts are all set as specified by the active policy (default behavior) or by some other policy (see the <b>-c</b> option).</p>
<p>If a file object does not have a context, <b>setfiles</b> will write the default context to the file object's extended attributes. If a file object has a context, <b>setfiles</b> will only modify the type portion of the security context. The <b>-U</b> option will also modify the user and role portions of the security context. The <b>-F</b> option will force a replacement of the entire context, including the range portion of the security context and modify customizable files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>check the validity of the contexts against the specified binary policy.</dd> 
<dt><b>-C</b></dt> 
<dd>If only relabeling errors are encountered during the file tree walks, exit with status <b>1</b> rather than <b>255</b>.</dd> 
<dt><b>-d</b></dt> 
<dd>show what specification matched each file.</dd> 
<dt><b>-e</b><i> directory</i></dt> 
<dd>directory to exclude (repeat option for more than one directory).</dd> 
<dt><b>-E</b></dt> 
<dd>treat conflicting specifications as errors, such as where two hardlinks for the same inode have different contexts.</dd> 
<dt><b>-f</b><i> infilename</i></dt> 
<dd><i>infilename</i> contains a list of files to be processed. Use “<b>-</b>” for <b>stdin</b>.</dd> 
<dt><b>-F</b></dt> 
<dd>Force reset of context to match file_context for customizable files, and the default file context, changing the user, role, range portion as well as the type.</dd> 
<dt><b>-U</b></dt> 
<dd>In addition to the type portion also change the user and role portions, but not the range portion.</dd> 
<dt><b>-h, -?</b></dt> 
<dd>display usage information and exit.</dd> 
<dt><b>-i</b></dt> 
<dd>ignore files that do not exist.</dd> 
<dt><b>-I</b></dt> 
<dd>ignore digest to force checking of labels even if the stored SHA1 digest matches the specfiles SHA1 digest. The digest will then be updated provided there are no errors. See the <b>NOTES</b> section for further details.</dd> 
<dt><b>-D</b></dt> 
<dd>Set or update any directory SHA1 digests. Use this option to enable usage of the <i>security.sehash</i> extended attribute.</dd> 
<dt><b>-l</b></dt> 
<dd>log changes in file labels to syslog.</dd> 
<dt><b>-m</b></dt> 
<dd>do not read <b>/proc/mounts</b> to obtain a list of non-seclabel mounts to be excluded from relabeling checks. Setting this option is useful where there is a non-seclabel fs mounted with a seclabel fs mounted on a directory below this.</dd> 
<dt><b>-n</b></dt> 
<dd>don't change any file labels (passive check).</dd> 
<dt><b>-o</b><i> outfilename</i></dt> 
<dd>Deprecated - This option is no longer supported.</dd> 
<dt><b>-p</b></dt> 
<dd>show progress by printing the number of files in 1k blocks unless relabeling the entire OS, that will then show the approximate percentage complete. Note that the <b>-p</b> and <b>-v</b> options are mutually exclusive.</dd> 
<dt><b>-q</b></dt> 
<dd>Deprecated and replaced by <b>-v</b>. Has no effect on other options or on program behavior.</dd> 
<dt><b>-r</b><i> rootpath</i></dt> 
<dd>use an alternate root path. Used in meta-selinux for OpenEmbedded/Yocto builds to label files under <i>rootpath</i> as if they were at <b>/</b></dd> 
<dt><b>-s</b></dt> 
<dd>take a list of files from standard input instead of using a pathname from the command line (equivalent to “<b>-f -</b>” ).</dd> 
<dt><b>-v</b></dt> 
<dd>show changes in file labels and output any inode association parameters. Note that the <b>-v</b> and <b>-p</b> options are mutually exclusive.</dd> 
<dt><b>-W</b></dt> 
<dd>display warnings about entries that had no matching files by outputting the <b><a href="/docs/linux/man/3-selabel_stats/">selabel_stats</a></b>(3) results.</dd> 
<dt><b>-0</b></dt> 
<dd>the separator for the input items is assumed to be the null character (instead of the white space). The quotes and the backslash characters are also treated as normal characters that can form valid input. This option finally also disables the end of file string, which is treated like any other argument. Useful when input items might contain white space, quote marks or backslashes. The <b>-print0</b> option of GNU <b>find</b> produces input suitable for this mode.</dd> 
<dt><b>-T</b><i> nthreads</i></dt> 
<dd>use up to <i>nthreads</i> threads. Specify 0 to create as many threads as there are available CPU cores; 1 to use only a single thread (default); or any positive number to use the given number of threads (if possible).</dd> 
<dt><b>-A</b></dt> 
<dd>do not track inodes with multiple hard links or bind mounts that would match different contexts (saves memory)  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>spec_file</i></dt> 
<dd>The specification file which contains lines of the following form:  </dd>
</dl>
<p><i>regexp</i> [<i>type</i>] <i>context</i> | <b>&lt;&lt;none&gt;&gt;</b></p><p>The regular expression is anchored at both ends. The optional <i>type</i> field specifies the file type as shown in the mode field by the <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1) program, e.g. <b>--</b> to match only regular files or <b>-d</b> to match only directories. The <i>context</i> can be an ordinary security context or the string <b>&lt;&lt;none&gt;&gt;</b> to specify that the file is not to have its context changed.
<br/>
The last matching specification is used. If there are multiple hard links to a file that match different specifications and those specifications indicate different security contexts, then a warning is displayed but the file is still labeled based on the last matching specification other than <b>&lt;&lt;none&gt;&gt;</b>.</p> <dl> 
<dt><i>pathname</i> ...</dt> 
<dd>The pathname for the root directory of each file system to be relabeled or a specific directory within a filesystem that should be recursively descended and relabeled or the pathname of a file that should be relabeled. Not used if the <b>-f</b> or the <b>-s</b> option is used.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>setfiles</b> exits with status <b>0</b> if it encounters no errors. Fatal errors result in status <b>255</b>. Labeling errors encountered during file tree walk(s) result in status <b>1</b> if the <b>-C</b> option is specified and no other kind of error is encountered, and in status <b>255</b> otherwise.</p>
 <h2>NOTES</h2>
<dl> 
<dt>1.</dt> 
<dd><b>setfiles</b> operates recursively on directories. Paths leading up the final component of the file(s) are not canonicalized before labeling.</dd> 
<dt>2.</dt> 
<dd>If the <i>pathname</i> specifies the root directory and the <b>-v</b> option is set and the audit system is running, then an audit event is automatically logged stating that a &quot;mass relabel&quot; took place using the message label <b>FS_RELABEL</b>.</dd> 
<dt>3.</dt> 
<dd>To improve performance when relabeling file systems recursively the <b>-D</b> option to <b>setfiles</b> will cause it to store a SHA1 digest of the <b>spec_file</b> set in an extended attribute named <i>security.sehash</i> on each directory specified in <i>pathname</i> ... once the relabeling has been completed successfully. These digests will be checked should <b>setfiles</b> <b>-D</b> be rerun with the same <i>spec_file</i> and <i>pathname</i> parameters. See <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3) for further details. <p>The <b>-I</b> option will ignore the SHA1 digest from each directory specified in <i>pathname</i> ... and provided the <b>-n</b> option is NOT set, files will be relabeled as required with the digests then being updated provided there are no errors.</p>  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>Fix labeling of /var/www/ including all sub-directories, using targeted policy file context definitions and list all context changes
# setfiles -v /etc/selinux/targeted/contexts/files/file_contexts /var/www/
List mislabeled files in user home directory and what the label should be based on targeted policy file context definitions
# setfiles -nv /etc/selinux/targeted/contexts/files/file_contexts ~
Fix labeling of files listed in file_list file, ignoring any that do not exist
# setfiles -vif file_list /etc/selinux/targeted/contexts/files/file_contexts
</pre> <h2>AUTHOR</h2>
<p>This man page was written by Russell Coker &lt;russell@coker.com.au&gt;. The program was written by Stephen Smalley &lt;stephen.smalley.work@gmail.com&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-restorecon/">restorecon</a></b>(8), <b><a href="/docs/linux/man/8-load_policy/">load_policy</a></b>(8), <b><a href="/docs/linux/man/8-checkpolicy/">checkpolicy</a></b>(8)</p>
