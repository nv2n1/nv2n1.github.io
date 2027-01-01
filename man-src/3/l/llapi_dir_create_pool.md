---
title: "llapi_dir_create_pool(3)"
name: "llapi_dir_create_pool"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_dir_create_pool/"
description: "llapi_dir_create_pool – create a striped directory with individual parameters"
---

<p>llapi_dir_create_pool – create a striped directory with individual parameters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_dir_create_pool(const char *name, int mode,
                          int stripe_offset, int stripe_count,
                          int stripe_pattern,
                          const char *pool_name)</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_dir_create_pool</b>() is a convenience function that creates a new directory with the specified <i>name</i> and striping parameters on a Lustre filesystem. It constructs a <b>struct llapi_stripe_param</b> from the individual arguments and calls <b>llapi_dir_create</b>(3).</p>
<p>This function provides a simpler interface when only basic striping parameters are needed, without requiring the caller to populate the full stripe parameter structure.</p>
<p>The arguments are as follows:</p>
<dl> 
<dt><i>name</i></dt> 
<dd>The pathname of the directory to create. The parent directory must already exist and be on a Lustre filesystem.</dd> 
<dt><i>mode</i></dt> 
<dd>The permission bits for the new directory, as described in <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</dd> 
<dt><i>stripe_offset</i></dt> 
<dd>The MDT index where the directory should start, or -1 for round-robin selection across available MDTs.</dd> 
<dt><i>stripe_count</i></dt> 
<dd>The number of MDTs to stripe the directory across. A value of 0 uses the filesystem default.</dd> 
<dt><i>stripe_pattern</i></dt> 
<dd>The hash algorithm for distributing directory entries across MDTs. Valid values include <b>LMV_HASH_TYPE_FNV_1A_64</b> (default, good distribution), <b>LMV_HASH_TYPE_CRUSH</b> (optimized for migration), and <b>LMV_HASH_TYPE_ALL_CHARS</b> (weak, for testing only).</dd> 
<dt><i>pool_name</i></dt> 
<dd>Currently ignored, should be set as NULL.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>llapi_dir_create_pool</b>() returns 0 on success, or a negative errno value on failure.</p> <h2>ERRORS</h2>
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
<p><b>llapi_dir_create_pool ()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.4.0.</p> <h2>SEE ALSO</h2>
<p><b>llapi_dir_create</b>(3), <b>llapi_dir_create_foreign</b>(3), <b>lustreapi</b>(7)</p>
