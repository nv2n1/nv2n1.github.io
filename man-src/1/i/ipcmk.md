---

title: "ipcmk(1)"
name: "ipcmk"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ipcmk/"
description: "ipcmk – make various IPC resources"
---

<p>ipcmk – make various IPC resources</p> <h2>SYNOPSIS</h2>
<pre><code>ipcmk [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>ipcmk</b> allows you to create POSIX and System V inter-process communication (IPC) objects: shared memory segments, message queues, and semaphore (arrays for System V).</p> <h2>OPTIONS</h2>
<p>Resources can be specified with these options:</p>
<p><b>-M</b>, <b>--shmem</b> <i>size</i></p>
<p>Create a shared memory segment of <i>size</i> bytes. The <i>size</i> argument may be followed by the multiplicative suffixes KiB (=1024), MiB (=1024*1024), and so on for GiB, etc. (the &quot;iB&quot; is optional, e.g., &quot;K&quot; has the same meaning as &quot;KiB&quot;) or the suffixes KB (=1000), MB (=1000*1000), and so on for GB, etc.</p>
<p><b>-m</b>, <b>--posix-shmem</b> <i>size</i></p>
<p>Create a POSIX shared memory segment of <i>size</i> bytes. The <i>size</i> argument may be followed by the multiplicative suffixes KiB (=1024), MiB (=1024*1024), and so on for GiB, etc. (the &quot;iB&quot; is optional, e.g., &quot;K&quot; has the same meaning as &quot;KiB&quot;) or the suffixes KB (=1000), MB (=1000*1000), and so on for GB, etc.</p>
<p><b>-Q</b>, <b>--queue</b></p>
<p>Create a message queue.</p>
<p><b>-q</b>, <b>--posix-mqueue</b></p>
<p>Create a POSIX message queue.</p>
<p><b>-S</b>, <b>--semaphore</b> <i>number</i></p>
<p>Create a semaphore array with <i>number</i> of elements.</p>
<p><b>-s</b>, <b>--posix-semaphore</b></p>
<p>Create a POSIX named semaphore.</p>
<p><b>-n</b>, <b>--name</b> <i>name</i></p>
<p>Name of the POSIX IPC object. This option is mandatory for POSIX IPC objects.</p>
<p>Other options are:</p>
<p><b>-p</b>, <b>--mode</b> <i>mode</i></p>
<p>Access permissions for the resource. Default is 0644.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>AUTHORS</h2>
<p><i>Hayden A. James</i> &lt;hayden.james@gmail.com&gt;, <i>Prasanna Paithankar</i> &lt;paithankarprasanna@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ipcrm/">ipcrm</a></b>(1), <b><a href="/docs/linux/man/1-ipcs/">ipcs</a></b>(1), <b><a href="/docs/linux/man/1-lsipc/">lsipc</a></b>(1), <b><a href="/docs/linux/man/7-sysvipc/">sysvipc</a></b>(7)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>ipcmk</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
