---
title: "btrfs-replace(8)"
name: "btrfs-replace"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btrfs-replace/"
description: "btrfs-replace – replace devices managed by btrfs with other device"
---

<p>btrfs-replace – replace devices managed by btrfs with other device</p> <h2>SYNOPSIS</h2>
<pre><code>btrfs replace &lt;subcommand&gt; &lt;args&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>btrfs replace</b> is used to replace btrfs managed devices with other device.</p> <h2>SUBCOMMAND</h2> <dl> 
<dt><b>cancel &lt;mount_point&gt;</b></dt> 
<dd>Cancel a running device replace operation.</dd> 
<dt><b>start [options] &lt;srcdev&gt;|&lt;devid&gt; &lt;targetdev&gt; &lt;path&gt;</b></dt> 
<dd>Replace device of a btrfs filesystem. <p>On a live filesystem, duplicate the data to the target device which is currently stored on the source device. If the source device is not available anymore, or if the -r option is set, the data is built only using the RAID redundancy mechanisms. After completion of the operation, the source device is removed from the filesystem. If the <i>srcdev</i> is a numerical value, it is assumed to be the device id of the filesystem which is mounted at <i>path</i>, otherwise it is the path to the source device. If the source device is disconnected, from the system, you have to use the devid parameter format. The <i>targetdev</i> needs to be same size or larger than the <i>srcdev</i>.</p> <p><b>Note:</b></p> </dd>
</dl> <p>The filesystem has to be resized to fully take advantage of a larger target device; this can be achieved with <b>btrfs filesystem resize &lt;devid&gt;:max /path</b></p><p><b>Note:</b></p> <p>Device replace can be interrupted by various events after v6.19 kernel, including but not limited to power management suspend/hibernate, filesystem freezing, cgroup freezing (utilized by systemd for slice freezing) and pending signals.</p><p>The running device replace will be cancelled after such interruption, and the end user needs to restart the device replace from the beginning.</p>
<p>Thus it's recommended to inhibit suspend/hibernate before executing the device replace operation.</p>
<p><b>Options</b></p> <dl> 
<dt><b>-r</b></dt> 
<dd>only read from <i>srcdev</i> if no other zero-defect mirror exists. (enable this if your drive has lots of read errors, the access would be very slow)</dd> 
<dt><b>-f</b></dt> 
<dd>force using and overwriting <i>targetdev</i> even if it looks like it contains a valid btrfs filesystem. <p>A valid filesystem is assumed if a btrfs superblock is found which contains a correct checksum. Devices that are currently mounted are never allowed to be used as the <i>targetdev</i>.</p> </dd> 
<dt><b>-B</b></dt> 
<dd>no background replace.</dd> 
<dt><b>--enqueue</b></dt> 
<dd>wait if there's another exclusive operation running, otherwise continue</dd>
</dl>

<dl> 
<dt><b>-K|--nodiscard</b></dt> 
<dd>Do not perform whole device TRIM operation on devices that are capable of that. This does not affect discard/trim operation when the filesystem is mounted. Please see the mount option <i>discard</i> for that in <a href="/docs/linux/man/5-btrfs/">btrfs</a>(5) &lt;&gt;.</dd>
</dl>
<dl> 
<dt><b>status [-1] &lt;mount_point&gt;</b></dt> 
<dd>Print status and progress information of a running device replace operation. <p><b>Options</b></p> </dd>
</dl> <dl> 
<dt><b>-1</b></dt> 
<dd>print once instead of print continuously until the replace operation finishes (or is cancelled)</dd>
</dl>
<h2>EXAMPLES</h2> <h3>Replacing an online drive with a bigger one</h3>
<p>Given the following filesystem mounted at <b>/mnt/my-vault</b></p> 
<pre>Label: 'MyVault'  uuid: ae20903e-b72d-49ba-b944-901fc6d888a1
        Total devices 2 FS bytes used 1TiB
        devid    1 size 1TiB used 500.00GiB path /dev/sda
        devid    2 size 1TiB used 500.00GiB path /dev/sdb
</pre>
<p>In order to replace <b>/dev/sda</b> (<i>devid 1</i>) with a bigger drive located at <b>/dev/sdc</b> you would run the following:</p> 
<pre>btrfs replace start 1 /dev/sdc /mnt/my-vault/
</pre>
<p>You can monitor progress via:</p> 
<pre>btrfs replace status /mnt/my-vault/
</pre>
<p>After the replacement is complete, as per the docs at <a href="/docs/linux/man/8-btrfs-filesystem/">btrfs-filesystem</a>(8) &lt;&gt; in order to use the entire storage space of the new drive you need to run:</p> 
<pre>btrfs filesystem resize 1:max /mnt/my-vault/
</pre>
<h2>EXIT STATUS</h2>
<p><b>btrfs replace</b> returns a zero exit status if it succeeds. Non zero is returned in case of failure.</p> <h2>AVAILABILITY</h2>
<p><b>btrfs</b> is part of btrfs-progs. Please refer to the documentation at &lt;https://btrfs.readthedocs.io&gt;.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-btrfs-device/">btrfs-device</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-btrfs-filesystem/">btrfs-filesystem</a>(8) &lt;&gt;, <a href="/docs/linux/man/8-mkfs-btrfs/">mkfs.btrfs</a>(8) &lt;&gt;</p>
