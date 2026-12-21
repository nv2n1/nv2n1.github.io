---

title: "gnu_dev_makedev(3)"
name: "gnu_dev_makedev"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnu_dev_makedev/"
description: "makedev, major, minor – manage a device number"
---

<p>makedev, major, minor – manage a device number</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/sysmacros.h&gt;
dev_t makedev(unsigned int maj, unsigned int min);
unsigned int major(dev_t dev);
unsigned int minor(dev_t dev);</code></pre><h2>DESCRIPTION</h2>
<p>A device ID consists of two parts: a major ID, identifying the class of the device, and a minor ID, identifying a specific instance of a device in that class. A device ID is represented using the type <i>dev_t</i>.</p>
<p>Given major and minor device IDs, <b>makedev</b>() combines these to produce a device ID, returned as the function result. This device ID can be given to <b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2), for example.</p>
<p>The <b>major</b>() and <b>minor</b>() functions perform the converse task: given a device ID, they return, respectively, the major and minor components. These macros can be useful to, for example, decompose the device IDs in the structure returned by <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>makedev (), major (), minor ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The BSDs expose the definitions for these macros via <i>&lt;sys/types.h&gt;</i>.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>BSD, HP-UX, Solaris, AIX, Irix.</p>
<p>These interfaces are defined as macros. Since glibc 2.3.3, they have been aliases for three GNU-specific functions: <b>gnu_dev_makedev</b>(), <b>gnu_dev_major</b>(), and <b>gnu_dev_minor</b>(). The latter names are exported, but the traditional names are more portable.</p>
<p>Depending on the version, glibc also exposes definitions for these macros from <i>&lt;sys/types.h&gt;</i> if suitable feature test macros are defined. However, this behavior was deprecated in glibc 2.25, and since glibc 2.28, <i>&lt;sys/types.h&gt;</i> no longer provides these definitions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mknod/">mknod</a></b>(2), <b><a href="/docs/linux/man/2-stat/">stat</a></b>(2)</p>
