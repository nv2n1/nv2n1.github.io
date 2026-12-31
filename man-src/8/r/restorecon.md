---
title: "restorecon(8)"
name: "restorecon"
section: "8"
letter: "r"
url: "/docs/linux/man/8-restorecon/"
description: "restorecon – restore file(s) default SELinux security contexts."
---

<p>restorecon – restore file(s) default SELinux security contexts.</p>
 <h2>SYNOPSIS</h2>
<p>restorecon [-r|-R] [-m] [-n] [-p] [-v] [-i] [-F] [-U] [-W] [-I|-D] [-x] [-e directory] pathname ...</p><p>restorecon [-f infilename] [-e directory] [-r|-R] [-m] [-n] [-p] [-v] [-i] [-F] [-U] [-W] [-I|-D] [-x] [-T nthreads]</p><h2>DESCRIPTION</h2>
<p>This manual page describes the <b>restorecon</b> program.</p>
<p>This program is primarily used to set the security context (extended attributes) on one or more files.</p>
<p>It can also be run at any other time to correct inconsistent labels, to add support for newly-installed policy or, by using the <b>-n</b> option, to passively check whether the file contexts are all set as specified by the active policy (default behavior).</p>
<p>If a file object does not have a context, <b>restorecon</b> will write the default context to the file object's extended attributes. If a file object has a context, <b>restorecon</b> will only modify the type portion of the security context. The <b>-F</b> and <b>-U</b> options will force a replacement of the entire context.</p>
<p>If a file is labeled with <b>customizable</b> SELinux type (for list of customizable types see /etc/selinux/{SELINUXTYPE}/contexts/customizable_types), restorecon won't reset the label unless the -F option is used.</p>
<p>It is the same executable as <b>setfiles</b> but operates in a slightly different manner depending on its argv[0].</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-e</b><i> directory</i></dt> 
<dd>exclude a directory (repeat the option to exclude more than one directory, Requires full path).</dd> 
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
<dt><b>-m</b></dt> 
<dd>do not read <b>/proc/mounts</b> to obtain a list of non-seclabel mounts to be excluded from relabeling checks. Setting this option is useful where there is a non-seclabel fs mounted with a seclabel fs mounted on a directory below this.</dd> 
<dt><b>-n</b></dt> 
<dd>don't change any file labels (passive check). To display the files whose labels would be changed, add <b>-v</b>.</dd> 
<dt><b>-o</b><i> outfilename</i></dt> 
<dd>Deprecated - This option is no longer supported.</dd> 
<dt><b>-p</b></dt> 
<dd>show progress by printing the number of files in 1k blocks unless relabeling the entire OS, that will then show the approximate percentage complete. Note that the <b>-p</b> and <b>-v</b> options are mutually exclusive.</dd> 
<dt><b>-R, -r</b></dt> 
<dd>change files and directories file labels recursively (descend directories).</dd> 
<dt><b>-v</b></dt> 
<dd>show changes in file labels. Multiple -v options increase the verbosity. Note that the <b>-v</b> and <b>-p</b> options are mutually exclusive.</dd> 
<dt><b>-W</b></dt> 
<dd>display warnings about entries that had no matching files by outputting the <b><a href="/docs/linux/man/3-selabel_stats/">selabel_stats</a></b>(3) results.</dd> 
<dt><b>-c</b></dt> 
<dd>count and display the number of (would be) relabeled files. The exit code will be set to 0 only if at least one file is relabeled.</dd> 
<dt><b>-0</b></dt> 
<dd>the separator for the input items is assumed to be the null character (instead of the white space). The quotes and the backslash characters are also treated as normal characters that can form valid input. This option finally also disables the end of file string, which is treated like any other argument. Useful when input items might contain white space, quote marks or backslashes. The <b>-print0</b> option of GNU <b>find</b> produces input suitable for this mode.</dd> 
<dt><b>-x</b></dt> 
<dd>prevent <b>restorecon</b> from crossing file system boundaries.</dd> 
<dt><b>-T</b><i> nthreads</i></dt> 
<dd>use up to <i>nthreads</i> threads. Specify 0 to create as many threads as there are available CPU cores; 1 to use only a single thread (default); or any positive number to use the given number of threads (if possible).</dd>
</dl> <h2>ARGUMENTS</h2>
<p><i>pathname</i> ... The pathname for the file(s) to be relabeled.</p> <h2>NOTES</h2>
<dl> 
<dt>1.</dt> 
<dd><b>restorecon</b> by default does not operate recursively on directories. Paths leading up the final component of the file(s) are canonicalized using <b><a href="/docs/linux/man/3-realpath/">realpath</a></b>(3) before labeling.</dd> 
<dt>2.</dt> 
<dd>If the <i>pathname</i> specifies the root directory and the <b>-vR</b> or <b>-vr</b> options are set and the audit system is running, then an audit event is automatically logged stating that a &quot;mass relabel&quot; took place using the message label <b>FS_RELABEL</b>.</dd> 
<dt>3.</dt> 
<dd>To improve performance when relabeling file systems recursively (i.e. the <b>-R</b> or <b>-r</b> option is set), the <b>-D</b> option to <b>restorecon</b> will cause it to store a SHA1 digest of the default specfiles set in an extended attribute named <i>security.sehash</i> on each directory specified in <i>pathname</i> ... once the relabeling has been completed successfully. These digests will be checked should <b>restorecon</b> <b>-D</b> be rerun with the same <i>pathname</i> parameters. See <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3) for further details. <p>The <b>-I</b> option will ignore the SHA1 digest from each directory specified in <i>pathname</i> ... and provided the <b>-n</b> option is NOT set and recursive mode is set, files will be relabeled as required with the digests then being updated provided there are no errors.</p>  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>Fix labeling of /var/www/ including all sub-directories and list all context changes
# restorecon -rv /var/www/
List mislabeled files in user home directory and what the correct label should be
# restorecon -nvr ~
Fix labeling of files listed in file_list file, ignoring any that do not exist
# restorecon -vif file_list
</pre> <h2>AUTHOR</h2>
<p>This man page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;. Some of the content of this man page was taken from the setfiles man page written by Russell Coker &lt;russell@coker.com.au&gt;. The program was written by Dan Walsh &lt;dwalsh@redhat.com&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-setfiles/">setfiles</a></b>(8), <b><a href="/docs/linux/man/8-fixfiles/">fixfiles</a></b>(8), <b><a href="/docs/linux/man/8-load_policy/">load_policy</a></b>(8), <b><a href="/docs/linux/man/8-checkpolicy/">checkpolicy</a></b>(8), <b><a href="/docs/linux/man/5-customizable_types/">customizable_types</a></b>(5)</p>
