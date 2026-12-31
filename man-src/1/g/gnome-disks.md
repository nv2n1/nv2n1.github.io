---

title: "gnome-disks(1)"
name: "gnome-disks"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnome-disks/"
description: "gnome-disks – the GNOME Disks application"
---

<p>gnome-disks – the GNOME Disks application</p> <h2>SYNOPSIS</h2>
<pre><code>gnome-disks [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>gnome-disks</b> is the command to launch the GNOME Disks application. Disks provides a way to inspect, format, partition and configure disks and block devices.</p>
<p>The Disks application is <i>single-instance</i>. What this means is that if the application is not already running when the <b>gnome-disks</b> command is invoked, it will get launched and the command invocation will block until the application exits. Otherwise the existing application instance will be used and the <b>gnome-disks</b> command will exit immediately.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--block-device </b><b></b><i>DEVICE</i></p>
<p>Switches to the Disks application and selects the block device given by <i>DEVICE</i> (for example, /dev/sda).</p>
<p><b>--block-device </b><b></b><i>DEVICE</i> <b>--format-device</b> [<b>--xid </b><b></b><i>WINDOW-ID</i>]</p>
<p>Shows the “Format Volume” dialog for the block device given by <i>DEVICE</i> (for example, /dev/sdb1). If <i>WINDOW-ID</i> is given, makes the dialog transient to the given XID.</p>
<p><b>--restore-disk-image </b><b></b><i>FILE</i></p>
<p>Shows the “Restore Disk Image” dialog for the file given by <i>FILE</i> (for example, /home/user/Downloads/SuperOS.iso) and prompts the user to choose a disk to restore the image unto.</p>
<p><b>-h, --help</b></p>
<p>Prints a short help text and exits.</p> <h2>AUTHOR</h2>
<p>Written by David Zeuthen &lt;zeuthen@gmail.com&gt; with a lot of help from many others.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution bug tracker or the upstream bug tracker at <b>https://gitlab.gnome.org/GNOME/gnome-disk-utility/-/issues/</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gnome-disk-image-mounter/">gnome-disk-image-mounter</a></b>(1), <b><a href="/docs/linux/man/8-udisks/">udisks</a></b>(8)</p>
