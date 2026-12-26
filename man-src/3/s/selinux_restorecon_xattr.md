---
title: "selinux_restorecon_xattr(3)"
name: "selinux_restorecon_xattr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-selinux_restorecon_xattr/"
description: "selinux_restorecon_xattr – manage default security.sehash extended attribute entries added by selinux_restorecon(3), setfiles(8) or restorecon(8)."
---

<p>selinux_restorecon_xattr – manage default <i>security.sehash</i> extended attribute entries added by <b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3), <b><a href="/docs/linux/man/8-setfiles/">setfiles</a></b>(8) or <b><a href="/docs/linux/man/8-restorecon/">restorecon</a></b>(8).</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/restorecon.h&gt;
int selinux_restorecon_xattr(const char
    *pathname,
  
  
  unsigned int xattr_flags,
  
  struct dir_xattr ***xattr_list);
  </code></pre><h2>DESCRIPTION</h2>
<p><b>selinux_restorecon_xattr</b>() returns a linked list of <b>dir_xattr</b> structures containing information described below based on:</p>

<p><i>pathname</i> containing a directory tree to be searched for <i>security.sehash</i> extended attribute entries.</p><p><i>xattr_flags</i> contains options as follows:</p>
 <p><b>SELINUX_RESTORECON_XATTR_RECURSE</b> recursively descend directories.</p>
<p><b>SELINUX_RESTORECON_XATTR_DELETE_NONMATCH_DIGESTS</b> delete non-matching digests from each directory in <i>pathname</i>.</p>
<p><b>SELINUX_RESTORECON_XATTR_DELETE_ALL_DIGESTS</b> delete all digests from each directory in <i>pathname</i>.</p>
<p><b>SELINUX_RESTORECON_XATTR_IGNORE_MOUNTS</b> do not read <b>/proc/mounts</b> to obtain a list of non-seclabel mounts to be excluded from the search. <br/> Setting <b>SELINUX_RESTORECON_XATTR_IGNORE_MOUNTS</b> is useful where there is a non-seclabel fs mounted with a seclabel fs mounted on a directory below this.</p> <p><i>xattr_list</i> is the returned pointer to a linked list of <b>dir_xattr</b> structures, each containing the following information:</p>
 <pre>struct dir_xattr {
	char *directory;
	char *digest;    /* Printable hex encoded string */
	enum digest_result result;
	struct dir_xattr *next;
};</pre> <p>The <b>result</b> entry is enumerated as follows:</p> <pre>enum digest_result {
	MATCH = 0,
	NOMATCH,
	DELETED_MATCH,
	DELETED_NOMATCH,
	ERROR
};</pre> <p><i>xattr_list</i> must be set to <b>NULL</b> before calling <b><a href="/docs/linux/man/3-selinux_restorecon_xattr/">selinux_restorecon_xattr</a></b>(3). The caller is responsible for freeing the returned <i>xattr_list</i> entries in the linked list.</p> <p>See the <b>NOTES</b> section for more information.</p>
 <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned and <i>errno</i> is set appropriately.</p>
 <h2>NOTES</h2>
<dl> 
<dt>1.</dt> 
<dd>By default <b><a href="/docs/linux/man/3-selinux_restorecon_xattr/">selinux_restorecon_xattr</a></b>(3) will use the default set of specfiles described in <b>files_contexts</b>(5) to calculate the SHA1 digests to be used for comparison. To change this default behavior <b><a href="/docs/linux/man/3-selabel_open/">selabel_open</a></b>(3) must be called specifying the required <b>SELABEL_OPT_PATH</b> and setting the <b>SELABEL_OPT_DIGEST</b> option to a non-NULL value. <b><a href="/docs/linux/man/3-selinux_restorecon_set_sehandle/">selinux_restorecon_set_sehandle</a></b>(3) is then called to set the handle to be used by <b><a href="/docs/linux/man/3-selinux_restorecon_xattr/">selinux_restorecon_xattr</a></b>(3).</dd> 
<dt>2.</dt> 
<dd>By default <b><a href="/docs/linux/man/3-selinux_restorecon_xattr/">selinux_restorecon_xattr</a></b>(3) reads <b>/proc/mounts</b> to obtain a list of non-seclabel mounts to be excluded from searches unless the <b>SELINUX_RESTORECON_XATTR_IGNORE_MOUNTS</b> flag has been set.</dd> 
<dt>3.</dt> 
<dd><b>RAMFS</b> and <b>TMPFS</b> filesystems do not support the <i>security.sehash</i> extended attribute and are automatically excluded from searches.</dd> 
<dt>4.</dt> 
<dd>By default <b>stderr</b> is used to log output messages and errors. This may be changed by calling <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3) with the <b>SELINUX_CB_LOG</b> <i>type</i> option.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-selinux_restorecon/">selinux_restorecon</a></b>(3) <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_set_sehandle/">selinux_restorecon_set_sehandle</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_default_handle/">selinux_restorecon_default_handle</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_set_exclude_list/">selinux_restorecon_set_exclude_list</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_restorecon_set_alt_rootpath/">selinux_restorecon_set_alt_rootpath</a></b>(3), <br/> <b><a href="/docs/linux/man/3-selinux_set_callback/">selinux_set_callback</a></b>(3)</p>
