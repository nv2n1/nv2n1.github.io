---
title: "enosys(1)"
name: "enosys"
section: "1"
letter: "e"
url: "/docs/linux/man/1-enosys/"
description: "enosys – utility to make syscalls fail with ENOSYS"
---

<p>enosys – utility to make syscalls fail with ENOSYS</p> <h2>SYNOPSIS</h2>
<pre><code>enosys [--syscall|-s syscall]
  command</code></pre><h2>DESCRIPTION</h2>
<p><b>enosys</b> is a simple command to execute a child process for which certain syscalls fail with errno ENOSYS.</p>
<p>It can be used to test the behavior of applications in the face of missing syscalls as would happen when running on old kernels.</p> <h2>OPTIONS</h2>
<p><b>-s</b>, <b>--syscall</b></p>
<p>Syscall to block with <b>ENOSYS</b>. Can be specified multiple times. An alternative error number or name can be specified with a colon.</p>
<p><b>-i</b>, <b>--ioctl</b></p>
<p>Ioctl to block with <b>ENOTTY</b>. Can be specified multiple times. An alternative error number or name can be specified with a colon.</p>
<p><b>-l</b>, <b>--list</b></p>
<p>List syscalls known to <b>enosys</b>.</p>
<p><b>-m</b>, <b>--list-ioctl</b></p>
<p>List ioctls known to <b>enosys</b>.</p>
<p><b>-d</b>, <b>--dump</b>[<b>=</b><i>file</i>]</p>
<p>Dump seccomp bytecode filter to standard output.</p><p>The dump can for example be used by <b>setpriv --seccomp-filter</b>.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXAMPLES</h2> <pre># fail syscall &quot;fallocate&quot; with ENOSYS
enosys -s fallocate ...</pre>  <pre># fail syscall &quot;fallocate&quot; with ENOMEM
enosys -s fallocate:ENOMEM ...</pre>  <pre># fail syscall &quot;fallocate&quot; with value 12/ENOMEM
enosys -s fallocate:12 ...</pre>  <pre># fail ioctl FIOCLEX with ENOTTY
enosys -i FIOCLEX ...</pre>  <pre># fail ioctl FIOCLEX with ENOMEM
enosys -i FIOCLEX:ENOMEM ...</pre>  <pre># fail ioctl FIOCLEX with value 12/ENOMEM
enosys -i FIOCLEX:12 ...</pre> <h2>EXIT STATUS</h2>
<p><b>enosys</b> exits with the status code of the executed process. The following values have special meanings:</p>
<p><b>1</b></p>
<p>internal error</p>
<p><b>2</b></p>
<p>system does not provide the necessary functionality</p> <h2>AUTHORS</h2>
<p><i>Thomas Weißschuh</i> &lt;thomas@t-8ch.de&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>enosys</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
