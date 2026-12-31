---
title: "iprupdate(8)"
name: "iprupdate"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iprupdate/"
description: "iprupdate – IBM Power RAID adapter/device microcode update utility"
---

<p>iprupdate – IBM Power RAID adapter/device microcode update utility</p> <h2>SYNOPSIS</h2>
<p>iprupdate</p><p>iprupdate --debug --check_only --daemon --use-polling --use-uevents</p><h2>DESCRIPTION</h2>
<p><b>iprupdate</b> is used to update the microcode on IBM storage adapters and the disk units attached to them to a minimum supported level. It can be run at any time while the ipr device driver is loaded. The utility will check the microcode revision level of each storage adapter/disk unit on the system and compare it to the microcode revision level that is installed in /etc/microcode, /usr/lib/microcode, and /lib/firmware. If the microcode level on the adapter/device is below the minimum supported level and the level of the latest image is newer, the microcode will be updated to the latest level available. It is desired that this be called in the boot process.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the version number of <b>iprupdate</b></dd> 
<dt><b>--debug</b></dt> 
<dd>Enable additional error logging. Enabling this will result in additional errors logging to /var/log/messages.</dd> 
<dt><b>--check_only</b></dt> 
<dd>Check if any adapters or disk units are below their minimum supported level.</dd> 
<dt><b>--daemon</b></dt> 
<dd>Run as a daemon to handle adapters and devices being hotplugged.</dd> 
<dt><b>--use-polling</b></dt> 
<dd>Do not use netlink/uevent notification, but rather poll for adapter and device configuration changes.</dd> 
<dt><b>--use-uevents</b></dt> 
<dd>Use netlink/uevent notification rather than polling for adapter and device configuration changes. If not specified, polling will be used until the first uevent notification appears, then netlink will be used.</dd>
</dl> <h2>AUTHOR</h2>
<p>Brian King (brking@us.ibm.com)</p>
