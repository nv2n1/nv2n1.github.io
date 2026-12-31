---

title: "stap-prep(1)"
name: "stap-prep"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stap-prep/"
description: "stap-prep – prepare system for systemtap use"
---

<p>stap-prep – prepare system for systemtap use</p>

 <h2>SYNOPSIS</h2>
<pre><code>stap-prep [ KERNEL_VERSION ]</code></pre><h2>DESCRIPTION</h2>
<p>The stap-prep executable prepares the system for systemtap use by installing kernel headers, debug symbols and build tools that match the currently running kernel or optionally the kernel version given by the user.</p>
<p>If the debuginfod-find tool is installed and is able to fetch debuginfo for a kernel component, it is assumed to remain available later. In this case, no debug symbols will be downloaded during stap-prep.</p>
<p>The exact behavior of stap-prep may be customized by the distribution maintainers. It might for example only give suggestions and not actually install the required packages if that is difficult to automate.</p>
 <h2>EXAMPLES</h2> <pre>$ stap-prep
Please install linux-image-3.2.0-2-amd64-dbg</pre>
 <h2>SEE ALSO</h2>
<p><b>http://sourceware.org/elfutils/Debuginfod.html</b></p>
<pre><i>stap</i>(1)
</pre> <h2>BUGS</h2>
<p>Use the Bugzilla link of the project web page or our mailing list. <b>http://sourceware.org/systemtap/</b>,<b>&lt;systemtap@sourceware.org&gt;</b>.</p>
