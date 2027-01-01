---
title: "llapi_heat_get(3)"
name: "llapi_heat_get"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_heat_get/"
description: "llapi_heat_get, llapi_heat_set – get and clear heat for a file"
---

<p>llapi_heat_get, llapi_heat_set – get and clear heat for a file</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_heat_get(int fd, struct lu_heat *heat);
int llapi_heat_set(int fd, __u64 flags);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>llapi_heat_get()</b> returns file access frequency information on the file descriptor <b>fd</b>. Information is returned in the <i>heat</i> argument which should already be allocated, which is a <b>lu_heat</b> data structure, which contains the following fields:</p>
<pre>struct lu_heat {
	__u32 lh_heat_count;
	__u32 lh_padding1;
	__u64 lh_heat[];
};</pre><p>The function <b>llapi_heat_set()</b> mainly clears the heat information on the file descriptor <i>fd</i> according to the parameter <i>flags</i> which gives options for file heat, currently one of:</p><dl> 
<dt>LU_HEAT_FLAG_CLEAR</dt> 
<dd>Clear the heat information for a given file.</dd> 
<dt>LU_HEAT_FLAG_OFF</dt> 
<dd>Turn off the file heat support for a given file.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>llapi_heat_get()</b> and <b>llapi_heat_set()</b> return 0 on success or a negative errno value on failure.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>-ENOMEM</b></dt> 
<dd>Insufficient memory to complete operation.</dd> 
<dt><b>-EFAULT</b></dt> 
<dd>Memory region is not properly mapped.</dd> 
<dt><b>-EINVAL</b></dt> 
<dd>One or more invalid arguments are given.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>File heat operation is not supported.</dd>
</dl> <h2>AVAILABILITY</h2>
<p><b>llapi_heat_get()</b> and <b>llapi_heat_set()</b> are part of the <b>lustre</b>(7) user application interface library since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b>lustreapi</b>(7)</p>
