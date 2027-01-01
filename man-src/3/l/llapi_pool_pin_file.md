---
title: "llapi_pool_pin_file(3)"
name: "llapi_pool_pin_file"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_pool_pin_file/"
description: "llapi_pool_pin_fd, llapi_pool_pin_file, llapi_pool_pin_fid – pin a Lustre file to an OST pool"
---

<p>llapi_pool_pin_fd, llapi_pool_pin_file, llapi_pool_pin_fid – pin a Lustre file to an OST pool</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_pool_pin_fd(int fd, const char *pool_name);
int llapi_pool_pin_file(const char *path, const char *pool_name);
int llapi_pool_pin_fid(const char *lustre_dir, const struct lu_fid *fid,
                       const char *pool_name);
</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llapi_pool_pin_*(3)</b> functions manipulate the Lustre <b>lustre.pin</b> extended attribute of a file in order to record whether the file is pinned to a particular OST pool.</p>
<p>Pool pins are stored as YAML entries of the form</p> <pre>pool: <i>pool_name</i></pre><p>inside the <b>lustre.pin</b> attribute, which may also contain other entries such as <b>hsm</b> pins used by the PCC subsystem. Multiple pool pins and PCC pins can coexist in the same attribute.</p><p>The <b>llapi_pool_pin_fd()</b>, <b>llapi_pool_pin_file()</b> and <b>llapi_pool_pin_fid()</b> functions add a <b>pool</b> entry for the specified <i>pool_name</i> to the <b>lustre.pin</b> extended attribute of the referenced file if it is not already present, leaving the attribute unchanged when the entry already exists.</p>
<p>The <b>llapi_pool_unpin_fd()</b>, <b>llapi_pool_unpin_file()</b> and <b>llapi_pool_unpin_fid()</b> functions are documented in <b>llapi_pool_unpin_file</b>(3).</p>
<p>The <b>llapi_pool_is_pinned_fd()</b>, <b>llapi_pool_is_pinned_file()</b> and <b>llapi_pool_is_pinned_fid()</b> functions are documented in <b>llapi_pool_is_pinned_file</b>(3).</p>
<p>The <i>pool_name</i> parameter may optionally be qualified with a filesystem name using the &quot;fsname.pool&quot; notation commonly used by Lustre tools. In this case the &quot;fsname.&quot; prefix is silently discarded before the pool name is stored or compared, and only the unqualified pool name is recorded in the <b>lustre.pin</b> attribute.</p> <h2>RETURN VALUES</h2>
<p>The <b>llapi_pool_pin_*()</b> functions return 0 on success. On failure they return a negative errno value and set <b>errno</b> to the corresponding error code.</p> <h2>ERRORS</h2>
<p>Errors from <i>llapi_pool_name_validate</i>(3) will be returned on malformed pool names.</p>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>An invalid argument was specified.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>#include &lt;lustre/lustreapi.h&gt;
if (llapi_pool_pin_file(path, pool_name) &lt; 0) {
	perror(&quot;llapi_pool_pin_file&quot;);
	/* handle error based on errno */
}
</pre><h2>AVAILABILITY</h2>
<p>The <b>llapi_pool_pin_fd()</b>, <b>llapi_pool_pin_file()</b>, <b>llapi_pool_pin_fid()</b> functions are part of the <b>lustre</b>(7) user application interface library since release 2.18.0.</p> <h2>SEE ALSO</h2>
<p><b>llapi_pool_is_pinned_file</b>(3), <b>llapi_pool_name_validate</b>(3), <b>llapi_pool_unpin_file</b>(3), <b>lustre</b>(7), <b>lustreapi</b>(7)</p>
