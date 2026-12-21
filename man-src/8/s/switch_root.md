---
title: "switch_root(8)"
name: "switch_root"
section: "8"
letter: "s"
url: "/docs/linux/man/8-switch_root/"
description: "switch_root – switch to another filesystem as the root of the mount tree"
---

<p>switch_root – switch to another filesystem as the root of the mount tree</p> <h2>SYNOPSIS</h2>
<p>switch_root [-hV]</p><p>switch_root newroot init [arg...]</p><h2>DESCRIPTION</h2>
<p><b>switch_root</b> moves already mounted <i>/proc</i>, <i>/dev</i>, <i>/sys</i> and <i>/run</i> to <i>newroot</i> and makes <i>newroot</i> the new root filesystem and starts <i>init</i> process.</p>
<p><b>WARNING: switch_root removes recursively all files and directories on the current root filesystem.</b></p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXIT STATUS</h2>
<p><b>switch_root</b> returns 1 on failure, it never returns on success.</p> <h2>NOTES</h2>
<p><b>switch_root</b> will fail to function if <i>newroot</i> is not the root of a mount. If you want to switch root into a directory that does not meet this requirement then you can first use a bind-mounting trick to turn any directory into a mount point:</p>
 <pre>mount --bind $DIR $DIR</pre> <h2>AUTHORS</h2>
<p><i>Peter Jones</i> &lt;pjones@redhat.com&gt;, <i>Jeremy Katz</i> &lt;katzj@redhat.com&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2), <b><a href="/docs/linux/man/8-init/">init</a></b>(8), <b><a href="/docs/linux/man/8-mkinitrd/">mkinitrd</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>switch_root</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
