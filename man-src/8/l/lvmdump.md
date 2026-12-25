---
title: "lvmdump(8)"
name: "lvmdump"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lvmdump/"
description: "lvmdump – create lvm2 information dumps for diagnostic purposes"
---

<p>lvmdump – create lvm2 information dumps for diagnostic purposes</p> <h2>SYNOPSIS</h2>
<pre><code>lvmdump [-a] [-c] [-d
    directory] [-h] [-l] [-m] [-p]
    [-s] [-u]</code></pre><h2>DESCRIPTION</h2>
<p>lvmdump is a tool to dump various information concerning LVM2. By default, it creates a tarball suitable for submission along with a problem report.</p>
<p>The content of the tarball is as follows:</p>
<dl> 
<dt>•</dt> 
<dd>dmsetup info</dd> 
<dt>•</dt> 
<dd>table of currently running processes</dd> 
<dt>•</dt> 
<dd>recent entries from <i>/var/log/messages</i> (containing system messages)</dd> 
<dt>•</dt> 
<dd>complete lvm configuration and cache (content of <i>/etc/lvm</i>)</dd> 
<dt>•</dt> 
<dd>list of device nodes present under <i>/dev</i></dd> 
<dt>•</dt> 
<dd>list of files present <i>/sys/block</i></dd> 
<dt>•</dt> 
<dd>list of files present <i>/sys/devices/virtual/block</i></dd> 
<dt>•</dt> 
<dd>if enabled with -m, metadata dump will be also included</dd> 
<dt>•</dt> 
<dd>if enabled with -a, debug output of vgscan, pvscan and list of all available volume groups, physical volumes and logical volumes will be included</dd> 
<dt>•</dt> 
<dd>if enabled with -l, lvmetad state if running</dd> 
<dt>•</dt> 
<dd>if enabled with -p, lvmpolld state if running</dd> 
<dt>•</dt> 
<dd>if enabled with -s, system info and context</dd> 
<dt>•</dt> 
<dd>if enabled with -u, udev info and context</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Advanced collection. <b>WARNING</b>: if lvm is already hung, then this script may hang as well if <b>-a</b> is used.</dd> 
<dt><b>-d <i>directory</i></b></dt> 
<dd>Dump into a directory instead of tarball By default, lvmdump will produce a single compressed tarball containing all the information. Using this option, it can be instructed to only produce the raw dump tree, rooted in <i>directory</i>.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help message</dd> 
<dt><b>-l</b></dt> 
<dd>Include <b><a href="/docs/linux/man/8-lvmetad/">lvmetad</a></b>(8) daemon dump if it is running. The dump contains cached information that is currently stored in lvmetad: VG metadata, PV metadata and various mappings in between these metadata for quick access.</dd> 
<dt><b>-m</b></dt> 
<dd>Gather LVM metadata from the PVs This option generates a 1:1 dump of the metadata area from all PVs visible to the system, which can cause the dump to increase in size considerably. However, the metadata dump may represent a valuable diagnostic resource.</dd> 
<dt><b>-p</b></dt> 
<dd>Include <b><a href="/docs/linux/man/8-lvmpolld/">lvmpolld</a></b>(8) daemon dump if it is running. The dump contains all in-progress operation currently monitored by the daemon and partial history for all yet uncollected results of polling operations already finished including reason.</dd> 
<dt><b>-s</b></dt> 
<dd>Gather system info and context. Currently, this encompasses info gathered by calling lsblk command and various systemd info and context: overall state of systemd units present in the system, more detailed status of units controlling LVM functionality and the content of systemd journal for current boot.</dd> 
<dt><b>-u</b></dt> 
<dd>Gather udev info and context: <i>/etc/udev/udev.conf</i> file, udev daemon version (output of 'udevadm info --version' command), udev rules currently used in the system (content of <i>/lib/udev/rules.d</i> and <i>/etc/udev/rules.d</i> directory), list of files in /lib/udev directory and dump of current udev database content (the output of 'udevadm info --export-db' command).</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>LVM_BINARY</b></dt> 
<dd>The LVM2 binary to use. Defaults to &quot;<b>lvm</b>&quot;. Sometimes you might need to set this to &quot;<i>/usr/bin/lvm.static</i>&quot;, for example.</dd> 
<dt><b>DMSETUP_BINARY</b></dt> 
<dd>The dmsetup binary to use. Defaults to &quot;<b>dmsetup</b>&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/8-lvmpolld/">lvmpolld</a></b>(8),</p>
<p><b>udev</b>(8), <b><a href="/docs/linux/man/8-udevadm/">udevadm</a></b>(8)</p>
