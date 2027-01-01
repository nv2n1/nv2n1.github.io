---
title: "llapi_pool_unpin_file(3)"
name: "llapi_pool_unpin_file"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_pool_unpin_file/"
description: "llapi_pool_unpin_fd, llapi_pool_unpin_file, llapi_pool_unpin_fid – remove pool pinning from a Lustre file"
---

<p>llapi_pool_unpin_fd, llapi_pool_unpin_file, llapi_pool_unpin_fid – remove pool pinning from a Lustre file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_pool_unpin_fd(int fd, const char *pool_name);
int llapi_pool_unpin_file(const char *path, const char *pool_name);
int llapi_pool_unpin_fid(const char *lustre_dir, const struct lu_fid *fid,
                         const char *pool_name);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llapi_pool_unpin_*(3)</b> functions manipulate the Lustre <b>lustre.pin</b> extended attribute of a file in order to remove any pin for a particular OST pool.</p>
<p>Pool pins are stored as YAML entries of the form</p> <pre>pool: <i>pool_name</i></pre><p>inside the <b>lustre.pin</b> attribute, which may also contain other entries such as <b>hsm</b> pins used by the PCC subsystem. Multiple pool pins and PCC pins can coexist in the same attribute.</p><p>The <b>llapi_pool_unpin_fd()</b>, <b>llapi_pool_unpin_file()</b> and <b>llapi_pool_unpin_fid()</b> functions remove the <b>pool</b> entry for <i>pool_name</i> from the <b>lustre.pin</b> attribute of the referenced file. If no matching entry is found, or if the <b>lustre.pin</b> attribute is missing, the call fails with <b>ENOENT</b> and the file is not modified. When the last entry is removed from <b>lustre.pin ,</b> the attribute itself is deleted.</p>
<p>The <i>pool_name</i> parameter may optionally be qualified with a filesystem name using the &quot;fsname.pool&quot; notation commonly used by Lustre tools. In this case the &quot;fsname.&quot; prefix is silently discarded before the pool name is stored or compared, and only the unqualified pool name is recorded in the <b>lustre.pin</b> attribute.</p> <h2>RETURN VALUES</h2>
<p>The <b>llapi_pool_unpin_*()</b> functions return 0 on success. On failure they return a negative errno value and set <b>errno</b> to the corresponding error code.</p> <h2>ERRORS</h2>
<p>Errors from <i>llapi_pool_name_validate</i>(3) will be returned on malformed pool names.</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd> 
<dt><b>ENOENT</b></dt> 
<dd>No pool entry for the specified <i>pool_name</i> was found in the <b>lustre.pin</b> attribute when calling one of the <b>llapi_pool_unpin_*()</b> functions, or the attribute itself was missing.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>#include &lt;lustre/lustreapi.h&gt;
if (llapi_pool_unpin_file(path, pool_name) &lt; 0) {
	if (errno == ENOENT) {
		/* file was not pinned to this pool */
	} else {
		perror(&quot;llapi_pool_unpin_file&quot;);
	}
}
</pre><h2>AVAILABILITY</h2>
<p>The <b>llapi_pool_unpin_fd()</b>, <b>llapi_pool_unpin_file()</b>, and <b>llapi_pool_unpin_fid()</b> functions are part of the <b>lustre</b>(7) user application interface library since release 2.18.0.</p> <h2>SEE ALSO</h2>
<p><b>llapi_pool_is_pinned_file</b>(3), <b>llapi_pool_name_validate</b>(3), <b>llapi_pool_pin_file</b>(3), <b>lustre</b>(7), <b>lustreapi</b>(7)</p>
