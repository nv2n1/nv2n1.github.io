---
title: "attr_removef(3)"
name: "attr_removef"
section: "3"
letter: "a"
url: "/docs/linux/man/3-attr_removef/"
description: "attr_remove, attr_removef – remove a user attribute of a filesystem object"
---

<p>attr_remove, attr_removef – remove a user attribute of a filesystem object</p> <h2>C SYNOPSIS</h2>
<pre><b>#include &lt;attr/attributes.h&gt;</b>

<b>int attr_remove (const char *<i>path</i><b>, const char *</b><i>attrname</i><b>, int </b><i>flags</i><b>);</b></b></pre>
<pre><b>int attr_removef (int <i>fd</i><b>, const char *</b><i>attrname</i><b>, int </b><i>flags</i><b>);</b></b></pre> <h2>DESCRIPTION</h2>
<p>The <b>attr_remove</b> and <b>attr_removef</b> functions provide a way to remove previously created attributes from filesystem objects.</p>
<p><i>Path</i> points to a path name for a filesystem object, and <i>fd</i> refers to the file descriptor associated with a file. If the attribute <i>attrname</i> exists, the attribute name and value will be removed from the filesystem object. The <i>flags</i> argument can contain the following symbols bitwise OR'ed together:</p>
<dl> 
<dt><small>ATTR_ROOT</small></dt> 
<dd>Look for <i>attrname</i> in the <b>root</b> address space, not in the <b>user</b> address space. (limited to use by super-user only)</dd> 
<dt><small>ATTR_DONTFOLLOW</small></dt> 
<dd>Do not follow symbolic links when resolving a <i>path</i> on an <b>attr_remove</b> function call. The default is to follow symbolic links.</dd>
</dl>
<p><b>attr_remove</b> will fail if one or more of the following are true:</p>
<dl> 
<dt><small>[ENOATTR]</small></dt> 
<dd>The attribute name given is not associated with the indicated filesystem object. If the system libc does not define this error code, then libattr will define it to <b>ENODATA</b> in <b>&lt;attr/attributes.h&gt;</b>.</dd> 
<dt><small>[ENOENT]</small></dt> 
<dd>The named file does not exist.</dd> 
<dt><small>[EPERM]</small></dt> 
<dd>The effective user <small>ID</small> does not match the owner of the file and the effective user <small>ID</small> is not super-user.</dd> 
<dt><small>[ENOTDIR]</small></dt> 
<dd>A component of the path prefix is not a directory.</dd> 
<dt><small>[EACCES]</small></dt> 
<dd>Search permission is denied on a component of the path prefix.</dd> 
<dt><small>[EINVAL]</small></dt> 
<dd>A bit was set in the <i>flag</i> argument that is not defined for this system call.</dd> 
<dt><small>[EFAULT]</small></dt> 
<dd><i>Path</i> points outside the allocated address space of the process.</dd> 
<dt><small>[ELOOP]</small></dt> 
<dd>A path name lookup involved too many symbolic links.</dd> 
<dt><small>[ENAMETOOLONG]</small></dt> 
<dd>The length of <i>path</i> exceeds {<i>MAXPATHLEN</i>}, or a pathname component is longer than {<i>MAXNAMELEN</i>}.</dd>
</dl>
<p><b>attr_removef</b> will fail if:</p>
<dl> 
<dt><small>[ENOATTR]</small></dt> 
<dd>The attribute name given is not associated with the indicated filesystem object.</dd> 
<dt><small>[EINVAL]</small></dt> 
<dd>A bit was set in the <i>flag</i> argument that is not defined for this system call, or <i>fd</i> refers to a socket, not a file.</dd> 
<dt><small>[EFAULT]</small></dt> 
<dd><i>Attrname</i> points outside the allocated address space of the process.</dd> 
<dt><small>[EBADF]</small></dt> 
<dd><i>Fd</i> does not refer to a valid descriptor.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set appropriately.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-attr/">attr</a></b>(1), <b><a href="/docs/linux/man/3-attr_get/">attr_get</a></b>(3), <b><a href="/docs/linux/man/3-attr_list/">attr_list</a></b>(3), <b><a href="/docs/linux/man/3-attr_multi/">attr_multi</a></b>(3), <b><a href="/docs/linux/man/3-attr_set/">attr_set</a></b>(3)</p>
