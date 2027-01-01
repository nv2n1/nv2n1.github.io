---
title: "llapi_create_volatile_param(3)"
name: "llapi_create_volatile_param"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_create_volatile_param/"
description: "llapi_create_volatile_param – Lustre API file management"
---

<p>llapi_create_volatile_param – Lustre API file management</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_create_volatile_param(const char *directory, int mdt_indx,
                                int open_flags, mode_t mode,
                                const struct llapi_stripe_param *stripe_param)
int llapi_create_volatile_idx(char *directory, int idx, int open_flags)
int llapi_create_volatile(char *directory, int mode)</code></pre><h2>DESCRIPTION</h2>
<p>These three functions create an anonymous, temporary, volatile file on a Lustre filesystem. The created file is not visible with <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1). Once the file is closed, or the owning process dies, the file is permanently removed from the filesystem.</p>
<p>These functions will also work on a non-Lustre filesystem, where the file is created then unlinked, leaving only the file descriptor to access the file. This is not strictly equivalent because there is a small window during which the file is visible to users (provided they have access to the <i>directory</i>).</p>
<p>The <i>directory</i> parameter indicates where to create the file on the Lustre filesystem.</p>
<p><i>mdt_idx</i> is the MDT index onto which to create the file. To use a default MDT, set mdt_idx to -1.</p>
<p><i>open_flags</i> and <i>mode</i> are the same as <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</p>
<p><i>stripe_param</i> describes the striping information. If it is NULL, then the default for the directory is used.</p> <h2>RETURN VALUE</h2>
<p><b>llapi_create_volatile_param</b>, <b>llapi_create_volatile_idx</b> and <b>llapi_create_volatile</b> return a file descriptor on success. They all return a negative errno on failure.</p> <h2>ERRORS</h2>
<p>The negative errno can be, but is not limited to:</p>
<dl> 
<dt><b>-EINVAL</b></dt> 
<dd>An invalid value was passed.</dd> 
<dt><b>-ENOMEM</b></dt> 
<dd>Not enough memory to allocate a resource.</dd>
</dl> <h2>AUTHORS</h2>
<p>Frank Zago for Cray Inc.</p> <h2>AVAILABILITY</h2>
<p><b>llapi_create_volatile_param()</b>, <b>llapi_create_volatile_idx()</b> and <b>llapi_create_volatile()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.4.0</p> <h2>SEE ALSO</h2>
<p><b>lustreapi</b>(7)</p>
