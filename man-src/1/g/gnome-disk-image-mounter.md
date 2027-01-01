---

title: "gnome-disk-image-mounter(1)"
name: "gnome-disk-image-mounter"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnome-disk-image-mounter/"
description: "gnome-disk-image-mounter – Attach and mount disk images"
---

<p>gnome-disk-image-mounter – Attach and mount disk images</p> <h2>SYNOPSIS</h2>
<pre><code>gnome-disk-image-mounter [--writable] [URI...]</code></pre><h2>DESCRIPTION</h2>
<p><b>gnome-disk-image-mounter</b> can be used to set up disk images. Both regular files and <i>GVfs</i> URIs (such as smb://filer/media/file.iso) can be used in the <i>URI</i> parameter. If no <i>URI</i>s are given and a window server is running, a graphical file chooser will be presented.</p>
<p>Note that <b>gnome-disk-image-mounter</b> will not mount filesystems or unlock encrypted volumes in the disk image - this responsibility is left to the automounter in GNOME Shell to ensure that the same interactions happen as if the disk image was a regular physical device or disc.</p>
<p>By default the disk images are attached read-only, use the option <b>--writable</b> to change this.</p> <h2>RETURN VALUE</h2>
<p><b>gnome-disk-image-mounter</b> returns 0 on success and non-zero on failure.</p> <h2>AUTHOR</h2>
<p>Written by David Zeuthen &lt;zeuthen@gmail.com&gt; with a lot of help from many others.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution bug tracker or the upstream bug tracker at <b>https://gitlab.gnome.org/GNOME/gnome-disk-utility/-/issues/</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gnome-shell/">gnome-shell</a></b>(1), <b><a href="/docs/linux/man/1-gnome-disks/">gnome-disks</a></b>(1), <b><a href="/docs/linux/man/8-udisks/">udisks</a></b>(8), <b><a href="/docs/linux/man/8-losetup/">losetup</a></b>(8)</p>
