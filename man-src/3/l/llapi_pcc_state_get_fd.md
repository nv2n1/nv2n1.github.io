---
title: "llapi_pcc_state_get_fd(3)"
name: "llapi_pcc_state_get_fd"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_pcc_state_get_fd/"
description: "llapi_pcc_state_get, llapi_pcc_state_get_fd – get the current PCC state related to a file"
---

<p>llapi_pcc_state_get, llapi_pcc_state_get_fd – get the current PCC state related to a file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_pcc_state_get(const char *path, struct lu_pcc_state *state);
int llapi_pcc_state_get_fd(int fd, struct lu_pcc_state *state);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>llapi_pcc_state_get()</b> and <b>llapi_pcc_state_get_fd()</b> return the PCC state information for the file referenced by <i>path</i> or <i>fd</i>. Information is returned in the <i>state</i> argument which should be already allocated, which is a <b>lu_pcc_state</b> data structure, which contains the following fields:</p>

<pre>struct lu_pcc_state {
	__u32	pccs_type; /* enum lu_pcc_type */
	__u32	pccs_open_count;
	__u32	pccs_flags; /* enum lu_pcc_state_flags */
	__u32	pccs_padding;
	char	pccs_path[PATH_MAX];
};</pre>
<dl> 
<dt><i>pccs_type</i></dt> 
<dd>specifies the PCC mode for the given file, which is actual an <b>lu_pcc_type</b> data structure.</dd> 
<dt><i>pccs_open_count</i></dt> 
<dd>indicates the opener count for the given file on the client.</dd> 
<dt><i>pccs_flags</i></dt> 
<dd>is PCC flags for the given file, not used currently.</dd> 
<dt><i>pccs_path</i></dt> 
<dd>is the full path of the cached file on the PCC backend.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>llapi_pcc_state_get()</b> and <b>llapi_pcc_state_get_fd()</b> return 0 on success or a negative errno value on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>-ENOMEM</b></dt> 
<dd>Insufficient memory to complete operation.</dd> 
<dt><b>-EFAULT</b></dt> 
<dd>Memory region is not properly mapped.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>One or more invalid arguments are given.</dd> 
<dt><b>-EOPNOTSUPP</b></dt> 
<dd>PCC state operation is not supported.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_pcc_state_get()</b> and <b>llapi_pcc_state_get_fd()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b>llapi_pcc_attach</b>(3), <b>lustreapi</b>(7)</p>
