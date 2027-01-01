---
title: "llapi_hsm_state_set(3)"
name: "llapi_hsm_state_set"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_hsm_state_set/"
description: "llapi_hsm_state_set, llapi_hsm_state_set_fd – set HSM flags for a file on Lustre filesystem"
---

<p>llapi_hsm_state_set, llapi_hsm_state_set_fd – set HSM flags for a file on Lustre filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_hsm_state_set(const char *path, __u64 setmask,
                        __u64 clearmask, __u32 archive_id);
int llapi_hsm_state_set_fd(int fd, __u64 setmask,
                           __u64 clearmask, __u32 archive_id);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_hsm_state_set()</b> <b>llapi_hsm_state_set_fd()</b> sets, clears HSM flags and modifies archive ID for file pointed by <i>path</i> or <i>fd</i>.</p>
<dl> 
<dt><i>setmask</i></dt> 
<dd>Mask of flags to be added.</dd> 
<dt><i>clearmask</i></dt> 
<dd>Mask of flags to be removed.</dd> 
<dt><i>archive_id</i></dt> 
<dd>Archive ID (greater than 0) used for this file. Use 0 if you do not want to change it.</dd>
</dl>
<p>See <b>llapi_hsm_state_get</b>(3) for available flags.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_hsm_state_set()</b> and <b>llapi_hsm_state_set_fd()</b> return:</p>
<dl> 
<dt>0</dt> 
<dd>on success</dd> 
<dt>!= 0</dt> 
<dd>on failure, <i>errno</i> is set appropriately.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><b>-ENOMEM</b></dt> 
<dd>failed to allocate memory.</dd> 
<dt><b>-ENAMETOOLONG</b></dt> 
<dd><i>path</i> was too long.</dd> 
<dt><b>-ENOENT</b></dt> 
<dd><i>path</i> does not point to a file or a directory.</dd> 
<dt><b>-ENOTTY</b></dt> 
<dd><i>path</i> does not point to a Lustre filesystem.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>Provided masks resulted in an incompatible set of flags.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &lt;errno.h&gt;
#include &lt;lustre/lustreapi.h&gt;
int main(int argc, char **argv)
{
	int rc;
	if (argc &lt; 2) {
		fprintf(stderr, &quot;usage: prog FILEPATH\n&quot;);
		exit(1);
	}
	rc = llapi_hsm_state_set(argv[1], HS_DIRTY|HS_NORELEASE, 0, 0);
	if (rc != 0) {
		fprintf(stderr, &quot;Can't change hsm flags for %s: %s\n&quot;,
			argv[1], strerror(errno = -rc));
		exit(rc);
	}
	exit(0);
}</pre> <h2>AVAILABILITY</h2>
<p><b>llapi_hsm_state_set</b> and <b>llapi_hsm_state_set_fd</b> are part of the <b>lustre</b>(7) user application interface library since release 2.4.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_hsm_state_get</b>(3), <b>llapi_hsm_state_get_fd</b>(3), <b>lustre</b>(7), <b>lustreapi</b>(7)</p>
