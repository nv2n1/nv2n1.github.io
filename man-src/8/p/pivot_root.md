---
title: "pivot_root(8)"
name: "pivot_root"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pivot_root/"
description: "pivot_root – change the root filesystem"
---

<p>pivot_root – change the root filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>pivot_root new_root put_old</code></pre><h2>DESCRIPTION</h2>
<p><b>pivot_root</b> moves the root file system of the current process to the directory <i>put_old</i> and makes <i>new_root</i> the new root file system. Since <b><a href="/docs/linux/man/8-pivot_root/">pivot_root</a></b>(8) simply calls <b><a href="/docs/linux/man/2-pivot_root/">pivot_root</a></b>(2), we refer to the man page of the latter for further details.</p>
<p>Note that, depending on the implementation of <b>pivot_root</b>, root and current working directory of the caller may or may not change. The following is a sequence for invoking <b>pivot_root</b> that works in either case, assuming that <b>pivot_root</b> and <b>chroot</b> are in the current <b>PATH</b>:</p>
 <pre>cd new_root
pivot_root . put_old
exec chroot . command</pre> <p>Note that <b>chroot</b> must be available under the old root and under the new root, because <b>pivot_root</b> may or may not have implicitly changed the root directory of the shell.</p>
<p>Note that <b>exec chroot</b> changes the running executable, which is necessary if the old root directory should be unmounted afterwards. Also note that standard input, output, and error may still point to a device on the old root file system, keeping it busy. They can easily be changed when invoking <b>chroot</b> (see below; note the absence of leading slashes to make it work whether <b>pivot_root</b> has changed the shell’s root or not).</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXAMPLE</h2>
<p>Change the root file system to <i>/dev/hda1</i> from an interactive shell:</p>
 <pre>mount /dev/hda1 /new-root
cd /new-root
pivot_root . old-root
exec chroot . sh &lt;dev/console &gt;dev/console 2&gt;&amp;1
umount /old-root</pre> <p>Mount the new root file system over NFS from 10.0.0.1:/my_root and run <b>init</b>:</p>
 <pre>ifconfig lo 127.0.0.1 up   # for portmap
# configure Ethernet or such
portmap   # for lockd (implicitly started by mount)
mount -o ro 10.0.0.1:/my_root /mnt
killall portmap   # portmap keeps old root busy
cd /mnt
pivot_root . old_root
exec chroot . sh -c 'umount /old_root; exec /sbin/init' \
  &lt;dev/console &gt;dev/console 2&gt;&amp;1</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chroot/">chroot</a></b>(1), <b><a href="/docs/linux/man/2-pivot_root/">pivot_root</a></b>(2), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8), <b><a href="/docs/linux/man/8-switch_root/">switch_root</a></b>(8), <b><a href="/docs/linux/man/8-umount/">umount</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>pivot_root</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
