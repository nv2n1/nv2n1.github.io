---
title: "rsbackup-mount(1)"
name: "rsbackup-mount"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsbackup-mount/"
description: "rsbackup-mount – mount encrypted or unencrypted disks used by rsbackup"
---

<p>rsbackup-mount – mount encrypted or unencrypted disks used by rsbackup</p> <h2>SYNOPSIS</h2>
<pre><code>rsbackup-mount [OPTIONS] [--] [DEVICES]</code></pre><h2>DESCRIPTION</h2>
<p><b>rsbackup-mount</b> mounts and unmounts encrypted or unencrypted partitions used as backup stores by <b>rsbackup</b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--unmount, <b>-u</b></b></dt> 
<dd>Unmount devices. (The default is to mount devices.)</dd> 
<dt><b>--check, <b>-c</b></b></dt> 
<dd>Check for available devices that aren't open.</dd> 
<dt><b>--dry-run, <b>-n</b></b></dt> 
<dd>Do nothing, instead print the commands that would be executed.</dd> 
<dt><b>--key-file <i>PATH</i>, <b>-k </b><i>PATH</i></b></dt> 
<dd>Pass the argument <b>--key-file</b> <i>PATH</i> to <b>cryptsetup</b>.</dd> 
<dt><b>--help, <b>-h</b></b></dt> 
<dd>Display usage message.</dd> 
<dt><b>--version, <b>-V</b></b></dt> 
<dd>Display version string.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Configuration is read from <i>/etc/rsbackup/devices</i>. This is a shell script fragment. It should set <b>devices</b> to a (space-separated) list of device names and for each device name <i>D</i>, define <i>D</i><b>_uuid</b> to its UUID. To specify that a device is unencrypted (i.e. that it just requires mounting or unmounting), define <i>D</i><b>_plain</b> as a non-empty string for that device. (Have a look in <i>/dev/disk/by-uuid</i> to find device UUIDs).</p> <h3>Example</h3><pre># List names of devices here
devices=&quot;backup3 backup4&quot;
# For each device, define DEVICE_uuid
# e.g. devicename_uuid=8f4171f0-007d-4083-a40c-407e5f9c24dd
backup3_uuid=8f4171f0-007d-4083-a40c-407e5f9c24dd
backup4_uuid=80a1ca0d-d07a-4195-9da1-8cbb9fbc11b9
# For any device that isn't encrypted, define DEVICE_plain
# e.g. devicename_plain=1
backup3_plain=1
</pre><h2>SEE ALSO</h2>
<p><b>rsbackup</b>(1), <b>rsbackup.cron</b>(1)</p> <h2>AUTHOR</h2>
<p>Richard Kettlewell &lt;rjk@greenend.org.uk&gt;</p>
