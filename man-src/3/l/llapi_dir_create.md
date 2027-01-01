---
title: "llapi_dir_create(3)"
name: "llapi_dir_create"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_dir_create/"
description: "llapi_dir_create – create a directory with specified striping"
---

<p>llapi_dir_create – create a directory with specified striping</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_dir_create(const char *name, mode_t mode,
                     const struct llapi_stripe_param *param)</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_dir_create</b>() creates a new directory with the specified <i>name</i> and stripe parameters on a Lustre filesystem. This allows explicit control over which MDTs (Metadata Targets) the directory is striped across, enabling parallel metadata operations for directories with large numbers of entries.</p>
<p>The arguments are as follows:</p>
<dl> 
<dt><i>name</i></dt> 
<dd>The pathname of the directory to create. The parent directory must already exist and be on a Lustre filesystem.</dd> 
<dt><i>mode</i></dt> 
<dd>The permission bits for the new directory, as described in <b><a href="/docs/linux/man/2-open/">open</a></b>(2).</dd> 
<dt><i>param</i></dt> 
<dd>A pointer to a <b>struct llapi_stripe_param</b> containing the striping configuration. The relevant fields for directories are:</dd>
</dl> <dl> 
<dt><i>lsp_stripe_count</i></dt> 
<dd>The number of MDTs to stripe the directory across. This is typically set to '1' unless hundreds of thousands of files will be created directly in this directory.</dd> 
<dt><i>lsp_stripe_offset</i></dt> 
<dd>The MDT index where the directory should start, or -1 to allow the system to choose based on available space.</dd> 
<dt><i>lsp_stripe_pattern</i></dt> 
<dd>The hash algorithm used to distribute directory entries across MDTs. Valid values include <b>LMV_HASH_TYPE_FNV_1A_64</b> (default, good distribution), <b>LMV_HASH_TYPE_CRUSH</b> (optimized for migration), and <b>LMV_HASH_TYPE_ALL_CHARS</b> (weak, for testing only).</dd> 
<dt><i>lsp_pool</i></dt> 
<dd>Currently ignored, should be set as NULL.</dd> 
<dt><i>lsp_is_specific</i></dt> 
<dd>If true, use the <i>lsp_tgts</i> array for specific MDT indices.</dd> 
<dt><i>lsp_max_inherit</i></dt> 
<dd>Maximum depth for subdirectories to inherit this default layout.</dd> 
<dt><i>lsp_max_inherit_rr</i></dt> 
<dd>Maximum depth for subdirectories to use round-robin MDT selection.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>llapi_dir_create</b>() returns 0 on success, or a negative errno value on failure.</p> <h2>ERRORS</h2>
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
<p><b>llapi_dir_create ()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.10.0.</p> <h2>SEE ALSO</h2>
<p><b>llapi_dir_create_foreign</b>(3), <b>llapi_dir_create_pool</b>(3), <b>lustreapi</b>(7)</p>
