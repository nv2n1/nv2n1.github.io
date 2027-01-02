---
title: "rtapi_open_as_root(3)"
name: "rtapi_open_as_root"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_open_as_root/"
description: "rtapi_open_as_root – Open a file with \"root\" privilege"
---

<p>rtapi_open_as_root – Open a file with &quot;root&quot; privilege</p>
 <h2>SYNTAX</h2>
<pre><b>#include &lt;rtapi.h&gt;</b></pre>
<pre><b>int rtapi_open_as_root(const char </b><i>*filename</i><b>, int </b><i>flags)</i></pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>filename</i></dt> 
<dd>The filename to open, as in <b><a href="/docs/linux/man/2-open/">open</a>(2)</b>. Note that rtapi has no well-defined &quot;current directory&quot;, so this should be an absolute path, but this is not enforced.</dd> 
<dt><i>flags</i></dt> 
<dd>The open flags, as in <b><a href="/docs/linux/man/2-open/">open</a>(2)</b>. Should never include bits that open or create files (e.g., O_CREAT, O_APPEND, etc) as this API is not intended for creating or writing files, but this is not enforced.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>In &quot;uspace&quot; realtime, root privileges are dropped whenever possible. This API temporarily switches on root privileges to open a file, and switches them off before returning. This can be useful for example when accessing device nodes or memory-mapped I/O.</p>
<p>In the case of PCI devices on x86 and x86-64 systems, prefer the linux-style PCI interfaces provided in <b>&lt;rtapi_pci.h&gt;</b>.</p>
 <h2>RETURN VALUE</h2>
<p>In case of success, the nonnegative file descriptor opened. If the caller does not close it, it remains open until rtapi_app exits.</p>
<p>In case of failure, a negative errno value.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>Call only from realtime initcode in &quot;uspace&quot; realtime.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-open/">open</a>(2)</b>, <b>rtapi_pci(3)</b></p>
