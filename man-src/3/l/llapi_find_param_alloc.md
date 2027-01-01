---
title: "llapi_find_param_alloc(3)"
name: "llapi_find_param_alloc"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_find_param_alloc/"
description: "llapi_find_param_alloc, llapi_find_param_free – allocate and free struct find_param objects."
---

<p>llapi_find_param_alloc, llapi_find_param_free – allocate and free struct find_param objects.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
struct find_param *llapi_find_param_alloc(void);
void llapi_find_param_free(struct find_param *param);</code></pre><h2>DESCRIPTION</h2>
<p><b>llapi_find_param_alloc()</b> returns a pointer to a newly-allocated <b>struct find_param</b>. The <b>struct find_param</b> contains the parameters that select which files match a search and how matching files are displayed. It may be used in subsequent calls to <b>llapi_find</b>(3), <b>llapi_getstripe</b>(3), and the other functions declared in <b>&lt;lustre/lustreapi.h&gt;</b> that take a <b>struct find_param</b> argument.</p>
<p>The returned <b>struct find_param</b> object is zero-filled; the caller sets the fields that describe the desired search before passing it to one of the functions listed above. Applications should obtain a <b>struct find_param</b> from <b>llapi_find_param_alloc()</b> rather than declaring one directly, so that the allocation always matches the size of the <b>struct find_param</b> used by the running library, even if the application was built against an older <b>&lt;lustre/lustreapi.h&gt;</b> header. The pointer should be freed with <b>llapi_find_param_free()</b> when it is no longer needed.</p>
<p><b>llapi_find_param_free()</b> frees the memory associated with <i>param</i>, which must have been returned by an earlier call to <b>llapi_find_param_alloc()</b>. If <i>param</i> is <b>NULL</b>, no action is taken. Memory referenced by fields of the structure is not freed and remains owned by the caller. It should be used in preference to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) so that applications remain compatible with future versions of the library that may perform additional cleanup.</p> <h2>RETURN VALUES</h2>
<p><b>llapi_find_param_alloc()</b> returns a valid pointer on success or <b>NULL</b> on failure with <b>errno</b> set to an appropriate error code.</p>
<p><b>llapi_find_param_free()</b> returns no value.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient storage space is available.</dd>
</dl> <h2>EXAMPLES</h2>
<p>List all regular files below <i>path</i>:</p>

<pre>#include &lt;lustre/lustreapi.h&gt;
int find_regular_files(char *path)
{
	struct find_param *param;
	int rc;
	param = llapi_find_param_alloc();
	if (!param)
		return -errno;
	param-&gt;fp_max_depth = -1;
	param-&gt;fp_type = S_IFREG;
	rc = llapi_find(path, param);
	llapi_find_param_free(param);
	return rc;
}
</pre> <h2>AVAILABILITY</h2>
<p><b>llapi_find_param_alloc()</b> and <b>llapi_find_param_free()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.18.0.</p> <h2>SEE ALSO</h2>
<p><b>lfs-find</b>(1), <b>llapi_find</b>(3), <b>llapi_getstripe</b>(3), <b>lustreapi</b>(7)</p>
