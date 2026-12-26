---
title: "selinux_restorecon(3)"
name: "selinux_restorecon"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_restorecon/"
description: "selinux_restorecon – restore file(s) default SELinux security contexts"
---

<p>selinux_restorecon – restore file(s) default SELinux security contexts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/restorecon.h&gt;
int selinux_restorecon(const char *pathname,
  
  
  unsigned int restorecon_flags);
  
int selinux_restorecon_parallel(const char
    *pathname,
  
  
  unsigned int restorecon_flags,
  
  size_t nthreads);
  </code></pre><h2>DESCRIPTION</h2>
<p><b>selinux_restorecon</b>() restores file default security contexts on filesystems that support extended attributes (see <b><a href="/docs/linux/man/7-xattr/">xattr</a></b>(7)), based on:</p>

<p><i>pathname</i> containing a directory or file to be relabeled.
<br/>
If this is a directory and the <i>restorecon_flags</i> <b>SELINUX_RESTORECON_RECURSE</b> has been set (for descending through directories), then <b>selinux_restorecon</b>() will write an SHA1 digest of specfile entries calculated by <b><a href="/docs/linux/man/3-selabel_get_digests_all_partial_matches/">selabel_get_digests_all_partial_matches</a></b>(3) to an extended attribute of <i>security.sehash</i> once the relabeling has been completed successfully (see the <b>NOTES</b> section for details).
<br/>
These digests will be checked should <b>selinux_restorecon</b>() be rerun with the <i>restorecon_flags</i> <b>SELINUX_RESTORECON_RECURSE</b> flag set. If any of the specfile entries had been updated, the digest will also be updated. However if the digest is the same, no relabeling checks will take place.
<br/>
The <i>restorecon_flags</i> that can be used to manage the usage of the SHA1 digest are:</p><p><b>SELINUX_RESTORECON_SKIP_DIGEST</b>
<br/>
<b>SELINUX_RESTORECON_IGNORE_DIGEST</b></p>
<p><i>restorecon_flags</i> contains the labeling option/rules as follows:</p>
 <p><b>SELINUX_RESTORECON_SKIP_DIGEST</b> Do not check or update any extended attribute <i>security.sehash</i> entries.</p>
<p><b>SELINUX_RESTORECON_IGNORE_DIGEST</b> force the checking of labels even if the stored SHA1 digest matches the specfile entries SHA1 digest. The specfile entries digest will be written to the <i>security.sehash</i> extended attribute once relabeling has been completed successfully provided the <b>SELINUX_RESTORECON_NOCHANGE</b> flag has not been set, and no errors have been skipped during the file tree walk due to the <b>SELINUX_RESTORECON_COUNT_ERRORS</b> flag.</p>
<p><b>SELINUX_RESTORECON_NOCHANGE</b> don't change any file labels (passive check) or update the digest in the <i>security.sehash</i> extended attribute.</p>
<p><b>SELINUX_RESTORECON_SET_SPECFILE_CTX</b> If set, reset the files label to match the default specfile context. If not set only reset the files &quot;type&quot; component of the context to match the default specfile context.</p>
<p><b>SELINUX_RESTORECON_RECURSE</b> change file and directory labels recursively (descend directories) and if successful write an SHA1 digest of the specfile entries to an extended attribute as described in the <b>NOTES</b> section.</p>
<p><b>SELINUX_RESTORECON_VERBOSE</b> log file label changes.</p>
<p>Note that if <b>SELINUX_RESTORECON_VERBOSE</b> and <b>SELINUX_RESTORECON_PROGRESS</b> flags are set, then <b>SELINUX_RESTORECON_PROGRESS</b> will take precedence.</p>
<p><b>SELINUX_RESTORECON_PROGRESS</b> show progress by outputting the number of files in 1k blocks processed to stdout. If the <b>SELINUX_RESTORECON_MASS_RELABEL</b> flag is also set then the approximate percentage complete will be shown.</p>
<p><b>SELINUX_RESTORECON_MASS_RELABEL</b> generally set when relabeling the entire OS, that will then show the approximate percentage complete. The <b>SELINUX_RESTORECON_PROGRESS</b> flag must also be set.</p>
<p><b>SELINUX_RESTORECON_REALPATH</b> convert passed-in <i>pathname</i> to the canonical pathname using <b><a href="/docs/linux/man/3-realpath/">realpath</a></b>(3).</p>
<p><b>SELINUX_RESTORECON_XDEV</b> prevent descending into directories that have a different device number than the <i>pathname</i> entry from which the descent began.</p>
<p><b>SELINUX_RESTORECON_ADD_ASSOC</b> attempt to add an association between an inode and a specification. If there is already an association for the inode and it conflicts with the specification, then use the last matching specification.</p>
<p><b>SELINUX_RESTORECON_ABORT_ON_ERROR</b> abort on errors during the file tree walk.</p>
<p><b>SELINUX_RESTORECON_SYSLOG_CHANGES</b> log any label changes to <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3).</p>
<p><b>SELINUX_RESTORECON_LOG_MATCHES</b> log what specfile context matched each file.</p>
<p><b>SELINUX_RESTORECON_IGNORE_NOENTRY</b> ignore files that do not exist.</p>
<p><b>SELINUX_RESTORECON_IGNORE_MOUNTS</b> do not read <b>/proc/mounts</b> to obtain a list of non-seclabel mounts to be excluded from relabeling checks. <br/> Setting <b>SELINUX_RESTORECON_IGNORE_MOUNTS</b> is useful where there is a non-seclabel fs mounted with a seclabel fs mounted on a directory below this.</p>
<p><b>SELINUX_RESTORECON_CONFLICT_ERROR</b> to treat conflicting specifications, such as where two hardlinks for the same inode have different contexts, as errors.</p>
<p><b>SELINUX_RESTORECON_COUNT_ERRORS</b> Count, but otherwise ignore, errors during the file tree walk. Only makes a difference if the <b>SELINUX_RESTORECON_ABORT_ON_ERROR</b> flag is clear. Call <b>selinux_restorecon_get_skipped_errors</b>(3) for fetching the ignored (skipped) error count after <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3) or <b>selinux_restorecon_parallel</b>(3) completes with success. In case any errors were skipped during the file tree walk, the specfile entries SHA1 digest will not have been written to the <i>security.sehash</i> extended attribute.</p>
<p><b>SELINUX_RESTORECON_SET_USER_ROLE</b> Set the user and role component of the security context too.</p>
<p><b>SELINUX_RESTORECON_COUNT_RELABELED</b> Count the number of relabeled files or the number that would be relabeled if <b>SELINUX_RESTORECON_NOCHANGE</b> was not set.</p>
<p><b>SELINUX_RESTORECON_SKIP_MULTILINK</b> Skip any non-directory files that have more than one hard link. Use this option when relabeling untrusted directories that might contain hard links to files owned by others.</p> <p>The behavior regarding the checking and updating of the SHA1 digest described above is the default behavior. It is possible to change this by first calling <b><a href="/docs/linux/man/3-selabel_open/">selabel_open</a></b>(3) and not enabling the <b>SELABEL_OPT_DIGEST</b> option, then calling <b><a href="/docs/linux/man/3-selinux_restorecon_set_sehandle/">selinux_restorecon_set_sehandle</a></b>(3) to set the handle to be used by <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3).</p>
<p>If the <i>pathname</i> is a directory path, then it is possible to set directories to be excluded from the path by calling <b><a href="/docs/linux/man/3-selinux_restorecon_set_exclude_list/">selinux_restorecon_set_exclude_list</a></b>(3) with a <b>NULL</b> terminated list before calling <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3).</p>
<p>By default <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3) reads <b>/proc/mounts</b> to obtain a list of non-seclabel mounts to be excluded from relabeling checks unless the <b>SELINUX_RESTORECON_IGNORE_MOUNTS</b> flag has been set.</p> <p><b>selinux_restorecon_parallel()</b> is similar to <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3), but accepts another parameter that allows to run relabeling over multiple threads:</p>

<p><i>nthreads</i> specifies the number of threads to use during relabeling. When set to 1, the behavior is the same as calling <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3). When set to 0, the function will try to use as many threads as there are online CPU cores. When set to any other number, the function will try to use the given number of threads.</p><p>Note that to use the parallel relabeling capability, the calling process must be linked with the <b>libpthread</b> library (either at compile time or dynamically at run time). Otherwise the function will print a warning and fall back to the single threaded mode.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned and <i>errno</i> is set appropriately.</p> <h2>NOTES</h2>
<dl> 
<dt>1.</dt> 
<dd>To improve performance when relabeling file systems recursively (e.g. the <i>restorecon_flags</i> <b>SELINUX_RESTORECON_RECURSE</b> flag is set) <b>selinux_restorecon</b>() will write a calculated SHA1 digest of the specfile entries returned by <b><a href="/docs/linux/man/3-selabel_get_digests_all_partial_matches/">selabel_get_digests_all_partial_matches</a></b>(3) to an extended attribute named <i>security.sehash</i> for each directory in the <i>pathname</i> path.</dd> 
<dt>2.</dt> 
<dd>To check the extended attribute entry use <b><a href="/docs/linux/man/1-getfattr/">getfattr</a></b>(1)<b>,</b> for example:  </dd>
</dl> <p>getfattr -e hex -n security.sehash /</p> <dl> 
<dt>3.</dt> 
<dd>Should any of the specfile entries have changed, then when <b>selinux_restorecon</b>() is run again with the <b>SELINUX_RESTORECON_RECURSE</b> flag set, new SHA1 digests will be calculated and all files automatically relabeled depending on the settings of the <b>SELINUX_RESTORECON_SET_SPECFILE_CTX</b> flag (provided <b>SELINUX_RESTORECON_NOCHANGE</b> is not set).</dd> 
<dt>4.</dt> 
<dd><b>/sys</b> and in-memory filesystems do not support the <i>security.sehash</i> extended attribute and are automatically excluded from any relabeling checks.</dd> 
<dt>5.</dt> 
<dd>By default <b>stderr</b> is used to log output messages and errors. This may be changed by calling <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3) with the <b>SELINUX_CB_LOG</b> <i>type</i> option.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-selabel_get_digests_all_partial_matches/">selabel_get_digests_all_partial_matches</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_set_sehandle/">selinux_restorecon_set_sehandle</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_default_handle/">selinux_restorecon_default_handle</a></b>(3), <br/> <b>selinux_restorecon_get_skipped_errors</b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_set_exclude_list/">selinux_restorecon_set_exclude_list</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_set_alt_rootpath/">selinux_restorecon_set_alt_rootpath</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_xattr/">selinux_restorecon_xattr</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3)</p>
