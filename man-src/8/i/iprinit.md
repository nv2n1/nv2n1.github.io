---
title: "iprinit(8)"
name: "iprinit"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iprinit/"
description: "iprinit – IBM Power RAID adapter/device initialization utility"
---

<p>iprinit – IBM Power RAID adapter/device initialization utility</p> <h2>SYNOPSIS</h2>
<p>iprinit</p><p>iprinit --debug --daemon --use-polling --use-uevents</p><h2>DESCRIPTION</h2>
<p><b>iprinit</b> is used to setup IBM Power RAID adapters and devices for optimal performance. It will enable U320 scsi speeds if it is determined the disk enclosure supports it. It will also enable tagged command queuing. Any scsi bus attributes, such as bus width, or disk attributes, such as queue depth, that have been setup by iprconfig will be loaded as well. It is desired that this be called in the boot process, using the init.d script provided.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the version number of <b>iprinit</b></dd> 
<dt><b>--debug</b></dt> 
<dd>Enable additional error logging. Enabling this will result in additional errors logging to /var/log/messages.</dd> 
<dt><b>--daemon</b></dt> 
<dd>Run as a daemon to handle adapters and devices being hotplugged.</dd> 
<dt><b>--use-polling</b></dt> 
<dd>Do not use netlink/uevent notification, but rather poll for adapter and device configuration changes.</dd> 
<dt><b>--use-uevents</b></dt> 
<dd>Use netlink/uevent notification rather than polling for adapter and device configuration changes. If not specified, polling will be used until the first uevent notification appears, then netlink will be used.</dd>
</dl> <h2>AUTHOR</h2>
<p>Brian King (brking@us.ibm.com)</p>
