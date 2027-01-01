---
title: "llapi_pool_is_pinned_file(3)"
name: "llapi_pool_is_pinned_file"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_pool_is_pinned_file/"
description: "llapi_pool_is_pinned_fd, llapi_pool_is_pinned_file, llapi_pool_is_pinned_fid – test whether a Lustre file is pinned to an OST pool"
---

<p>llapi_pool_is_pinned_fd, llapi_pool_is_pinned_file, llapi_pool_is_pinned_fid – test whether a Lustre file is pinned to an OST pool</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_pool_is_pinned_fd(int fd, const char *pool_name);
int llapi_pool_is_pinned_file(const char *path, const char *pool_name);
int llapi_pool_is_pinned_fid(const char *lustre_dir, const struct lu_fid *fid,
                             const char *pool_name);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llapi_pool_is_pinned_*(3)</b> functions test whether a Lustre file currently has a <b>pool</b> entry for <i>pool_name</i> in its <b>lustre.pin</b> extended attribute.</p>
<p>Pool pins are stored as YAML entries of the form</p> <pre>pool: <i>pool_name</i></pre><p>inside the <b>lustre.pin</b> attribute, which may also contain other entries such as <b>hsm</b> pins used by the PCC subsystem. Multiple pool pins and PCC pins can coexist in the same attribute.</p><p>The <b>llapi_pool_is_pinned_fd()</b>, <b>llapi_pool_is_pinned_file()</b> and <b>llapi_pool_is_pinned_fid()</b> functions return <b>1</b> only if a matching <b>pool</b> entry for <i>pool_name</i> is present in the <b>lustre.pin</b> attribute. They return <b>0</b> when no such entry exists, including when the <b>lustre.pin</b> attribute is missing entirely. On error, such as an invalid <i>pool_name</i> argument, failures resolving a FID, or I/O or parse errors while reading the attribute, these functions return a negative error code (<i>-errno</i>), for example <b>-EINVAL</b> or <b>-ENOENT</b>.</p>
<p>The <i>pool_name</i> parameter may optionally be qualified with a filesystem name using the &quot;fsname.pool&quot; notation commonly used by Lustre tools. In this case the &quot;fsname.&quot; prefix is silently discarded before the pool name is stored or compared, and only the unqualified pool name is recorded in the <b>lustre.pin</b> attribute.</p> <h2>RETURN VALUES</h2>
<p>The <b>llapi_pool_is_pinned_*()</b> functions return <b>1</b> if a matching pool pin entry is present, <b>0</b> if not, and a negative error code (<i>-errno</i>) on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENAMETOOLONG</b></dt> 
<dd>The <i>pool_name</i> exceeds the maximum number of characters.</dd> 
<dt><b>ENXIO</b></dt> 
<dd>The <i>pool_name</i> was not specified.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>#include &lt;lustre/lustreapi.h&gt;
int pinned;
pinned = llapi_pool_is_pinned_file(path, pool_name);
if (pinned &lt; 0) {
	/* error: report and abort */
	fprintf(stderr, &quot;llapi_pool_is_pinned_file failed: %s0,
		strerror(-pinned));
	exit(EXIT_FAILURE);
}
if (pinned) {
	/* file is pinned to this pool */
} else {
	/* file is not pinned to this pool */
}
</pre><h2>AVAILABILITY</h2>
<p>The <b>llapi_pool_is_pinned_fd()</b>, <b>llapi_pool_is_pinned_file()</b>, and <b>llapi_pool_is_pinned_fid()</b> functions are part of the <b>lustre</b>(7) user application interface library since release 2.18.0.</p> <h2>SEE ALSO</h2>
<p><b>llapi_pool_name_validate</b>(3), <b>llapi_pool_pin_file</b>(3), <b>llapi_pool_unpin_file</b>(3), <b>lustre</b>(7), <b>lustreapi</b>(7)</p>
