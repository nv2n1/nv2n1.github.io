---
title: "llapi_dir_create_foreign(3)"
name: "llapi_dir_create_foreign"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_dir_create_foreign/"
description: "llapi_dir_create_foreign – create a foreign directory entry"
---

<p>llapi_dir_create_foreign – create a foreign directory entry</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_dir_create_foreign(const char *name, mode_t mode,
                             __u32 type, __u32 flags,
                             const char *value)</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_dir_create_foreign</b>() creates a foreign directory entry that stores a reference to external storage or metadata. This allows Lustre to track and manage directories that reside outside the Lustre filesystem.</p>
<p>The arguments are as follows:</p>
<dl> 
<dt><i>name</i></dt> 
<dd>The pathname of the directory entry to create. The parent directory must already exist and be on a Lustre filesystem.</dd> 
<dt><i>mode</i></dt> 
<dd>The permission bits for the new directory, as described in <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</dd> 
<dt><i>type</i></dt> 
<dd>The type of foreign directory. This identifies what kind of external storage or system the foreign reference points to.</dd> 
<dt><i>flags</i></dt> 
<dd>Flags controlling the behavior of the foreign directory entry.</dd> 
<dt><i>value</i></dt> 
<dd>A string value containing the foreign reference information, such as a path or identifier in the external system.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>llapi_dir_create_foreign</b>() returns 0 on success, or a negative errno value on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>-EACCES</b></dt> 
<dd>Permission denied on parent directory.</dd> 
<dt><b>-EALREADY</b></dt> 
<dd>Stripe already set on existing directory.</dd> 
<dt><b>-EEXIST</b></dt> 
<dd>Directory already exists.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd> 
<dt><b>-ENOENT</b></dt> 
<dd>Parent directory does not exist.</dd> 
<dt><b>-ENOMEM</b></dt> 
<dd>Not enough memory to allocate a resource.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_dir_create_foreign ()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.13.0.</p> <h2>SEE ALSO</h2>
<p><b>llapi_dir_create</b>(3), <b>llapi_dir_create_pool</b>(3), <b>lustreapi</b>(7)</p>
