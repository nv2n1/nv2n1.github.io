---
title: "gparted(8)"
name: "gparted"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gparted/"
description: "gparted – GNOME Partition Editor for manipulating disk partitions."
---

<p>gparted – GNOME Partition Editor for manipulating disk partitions.</p> <h2>SYNOPSIS</h2>
<pre><code>gparted [device]...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gparted</b> application is the GNOME partition editor for creating, reorganizing, and deleting disk partitions.</p>
<p>A disk device can be subdivided into one or more partitions. The <b>gparted</b> application enables you to change the partition organization on a disk device while preserving the contents of the partition.</p>
<p>With <b>gparted</b> you can accomplish the following tasks: <br/> - Create a partition table on a disk device. <br/> - Enable and disable partition flags such as boot and hidden. <br/> - Perform actions with partitions such as create, delete, resize, move, check, label, copy, and paste.</p>
<p>More documentation can be found in the application help manual, and online at: <br/> https://gparted.org</p> <h2>EXAMPLES</h2>
<p>You can run <b>gparted</b> from a command line and specify one or more disk devices.</p>
<p>For example, to start gparted with the devices /dev/sda and /dev/sdc you would use the following command:</p>
<p><b>gparted</b> /dev/sda /dev/sdc</p> <h2>NOTES</h2>
<p>Editing partitions has the potential to cause LOSS of DATA.</p>
<p>The <b>gparted</b> application is designed to enable you to edit partitions while reducing the risk of data loss. The application is carefully tested and is used by the GParted project team. However, loss of data might occur due to software bugs, hardware problems, or power failure.</p>
<p>You can help to reduce the risk of data loss by not mounting or unmounting partitions outside of the <b>gparted</b> application while <b>gparted</b> is running.</p>
<p>You are advised to BACKUP your DATA before using the <b>gparted</b> application.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at: <br/> https://gparted.org/bugs.php</p> <h2>AUTHOR</h2>
<p>Manual page written by Curtis Gedak &lt;gedakc@users.sf.net&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-parted/">parted</a></b>(8), <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8), <b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8), <b><a href="/docs/linux/man/8-ntfsprogs/">ntfsprogs</a></b>(8)</p>
