---
title: "llapi_hsm_state_get(3)"
name: "llapi_hsm_state_get"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_hsm_state_get/"
description: "llapi_hsm_state_get, llapi_hsm_state_get_fd – get HSM state information for a file on a Lustre filesystem"
---

<p>llapi_hsm_state_get, llapi_hsm_state_get_fd – get HSM state information for a file on a Lustre filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_hsm_state_get(const char *path, struct hsm_user_state *hus);
int llapi_hsm_state_get_fd(int fd, struct hsm_user_state *hus);</code></pre><h2>DESCRIPTION</h2>
<p>These functions return the HSM state flags and HSM archive ID for the file referred to by <i>path</i> or <i>fd</i>. Information is returned in the <i>hus</i> argument which should already be allocated.</p>

<pre>struct hsm_user_state {
	__u32	hus_states;
	__u32	hus_archive_id;
};</pre>
<dl> 
<dt><i>hus_archive_id</i></dt> 
<dd>External HSM archive ID associated with this file.</dd> 
<dt><i>hus_states</i></dt> 
<dd>Flag mask for different HSM states and policy hints.</dd>
</dl>
<p>The value of <i>hus_states</i> is formed by bitwise or'ing the following possible states:</p>
<dl> 
<dt><b>HS_EXISTS</b></dt> 
<dd>The file has been assigned to an archive and provided to the backend for archiving. Partial copies may exist in the HSM archive and will need to be deleted when the file is removed.</dd> 
<dt><b>HS_DIRTY</b></dt> 
<dd>The file content is not in sync with the HSM archive. This flag is set automatically when a file with HS_EXISTS set is changed, and can be set explicitly by a user.</dd> 
<dt><b>HS_RELEASED</b></dt> 
<dd>The file content is not present in Lustre, and must be restored from the HSM archive before the file can be accessed. File must also be HS_ARCHIVED state and not HS_DIRTY.</dd> 
<dt><b>HS_ARCHIVED</b></dt> 
<dd>A complete copy of the file content exists in the HSM archive.</dd> 
<dt><b>HS_NORELEASE</b></dt> 
<dd>This flag indicates the file content should never be released. File content will stay in Lustre even if a copy exists in HSM backend. This can be set by a user.</dd> 
<dt><b>HS_NOARCHIVE</b></dt> 
<dd>The file will not be archived. This might be used for a large temporary file, for example. This can be set by a user.</dd> 
<dt><b>HS_LOST</b></dt> 
<dd>The file content in the archive is not available, and file can not be restored. If this file is also HS_RELEASED, then attempts to access the file will fail. This flag can be set by an administrator.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>llapi_hsm_state_get()</b> and <b>llapi_hsm_state_get_fd()</b> return:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>on success</dd> 
<dt><b>-errno</b></dt> 
<dd>on failure</dd>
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
</dl> <h2>EXAMPLES</h2>
<pre>#include &lt;stdlib.h&gt;
#include &lt;stdio.h&gt;
#include &lt;errno.h&gt;
#include &lt;lustre/lustreapi.h&gt;
int main(int argc, char **argv)
{
	struct hsm_user_state hus;
	int rc;
	if (argc &lt; 2) {
		fprintf(stderr, &quot;usage: prog FILEPATH\n&quot;);
		exit(1);
	}
	rc = llapi_hsm_state_get(argv[1], &amp;hus);
	if (rc) {
		fprintf(stderr, &quot;can't get hsm state for %s: %s\n&quot;,
			argv[1], strerror(-rc));
		exit(rc);
	}
	if (hus.hus_states &amp; HS_RELEASED)
		printf(&quot; released&quot;);
	if (hus.hus_states &amp; HS_EXISTS)
		printf(&quot; exists&quot;);
	if (hus.hus_states &amp; HS_ARCHIVED)
		printf(&quot; archived&quot;);
	/* Display settable flags */
	if (hus.hus_states &amp; HS_NORELEASE)
		printf(&quot; never_release&quot;);
	if (hus.hus_states &amp; HS_NOARCHIVE)
		printf(&quot; never_archive&quot;);
	if (hus.hus_states &amp; HS_DIRTY)
		printf(&quot; dirty&quot;);
	if (hus.hus_states &amp; HS_LOST)
		printf(&quot; lost_from_hsm&quot;);
	if (hus.hus_archive_id != 0)
		printf(&quot;, archive_id:%d&quot;, hus.hus_archive_id);
	printf(&quot;\n&quot;);
	exit(0);
}</pre> <h2>AVAILABILITY</h2>
<p><b>llapi_hsm_state_get()</b> and <b>llapi_hsm_state_get_fd()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.4.0</p> <h2>SEE ALSO</h2>
<p><b>lfs-hsm</b>(1), <b>llapi_hsm_state_set</b>(3), <b>llapi_hsm_state_set_fd</b>(3), <b>lustre</b>(7), <b>lustreapi</b>(7)</p>
