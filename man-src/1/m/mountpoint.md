---

title: "mountpoint(1)"
name: "mountpoint"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mountpoint/"
description: "mountpoint – see if a directory or file is a mountpoint"
---

<p>mountpoint – see if a directory or file is a mountpoint</p> <h2>SYNOPSIS</h2>
<p>mountpoint [-d|-q] directory|file</p><p>mountpoint -x device</p><h2>DESCRIPTION</h2>
<p><b>mountpoint</b> checks whether the given <i>directory</i> or <i>file</i> is a mountpoint. On kernels that support the <b>statmount</b>(2) system call (Linux 6.8 and newer), it uses that interface. On older kernels, it falls back to reading <i>/proc/self/mountinfo</i>.</p> <h2>OPTIONS</h2>
<p><b>-d</b>, <b>--fs-devno</b></p>
<p>Show the major/minor numbers of the device that is mounted on the given directory.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Be quiet - don’t print anything.</p>
<p><b>--nofollow</b></p>
<p>Do not follow symbolic link if it the last element of the <i>directory</i> path.</p>
<p><b>-x</b>, <b>--devno</b></p>
<p>Show the major/minor numbers of the given blockdevice on standard output.</p>
<p><b>--show</b></p>
<p>Print the mountpoint path for the given path. This resolves the given directory or file to its actual mountpoint, which is useful with bind mounts, symlinks, or paths within filesystems. This option requires kernel support for the <b>statmount</b>(2) system call (Linux 6.8 and newer). On older kernels, this option will fail with an error message.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p><b>mountpoint</b> has the following exit status values:</p>
<p><b>0</b></p>
<p>success; the directory is a mountpoint, or device is block device on <b>--devno</b></p>
<p><b>1</b></p>
<p>failure; incorrect invocation, permissions or system error</p>
<p><b>32</b></p>
<p>failure; the directory is not a mountpoint, or device is not a block device on <b>--devno</b></p> <h2>ENVIRONMENT</h2>
<p><b>LIBMOUNT_DEBUG</b>=all</p>
<p>enables libmount debug output.</p> <h2>NOTES</h2>
<p>The util-linux <b>mountpoint</b> implementation was written from scratch for libmount. The original version for sysvinit suite was written by Miquel van Smoorenburg.</p> <h2>AUTHORS</h2>
<p><i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>mountpoint</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
