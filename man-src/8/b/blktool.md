---
title: "blktool(8)"
name: "blktool"
section: "8"
letter: "b"
url: "/docs/linux/man/8-blktool/"
description: "blktool – Display or change block device settings"
---

<p>blktool – Display or change block device settings</p> <h2>SYNOPSIS</h2>
<p>blktool [options] device [acoustic-mgmt nnn]</p><p>blktool [options] device [block-sz nnn]</p><p>blktool [options] device [bus-id]</p><p>blktool [options] device [bus-state nnn]</p><p>blktool [options] device [class]</p><p>blktool [options] device [cd-speed nnn]</p><p>blktool [options] device [defect-mgmt off|on]</p><p>blktool [options] device [dev-keep-settings off|on]</p><p>blktool [options] device [dev-read-ahead off|on]</p><p>blktool [options] device [dma off|on]</p><p>blktool [options] device [geometry]</p><p>blktool [options] device [i2o-rcache nnn]</p><p>blktool [options] device [i2o-wcache nnn]</p><p>blktool [options] device [id]</p><p>blktool [options] device [keep-settings off|on]</p><p>blktool [options] device [media unlock|lock]</p><p>blktool [options] device [multiple-count nnn]</p><p>blktool [options] device [no-write-err off|on]</p><p>blktool [options] device [pio-data 16-bit|32-bit]</p><p>blktool [options] device [pio-mode nnn]</p><p>blktool [options] device [pm-mode nnn]</p><p>blktool [options] device [queue-depth nnn]</p><p>blktool [options] device [read-ahead nnn]</p><p>blktool [options] device [readonly off|on]</p><p>blktool [options] device [reread-part]</p><p>blktool [options] device [reset]</p><p>blktool [options] device [sector-sz]</p><p>blktool [options] device [sleep]</p><p>blktool [options] device [standby]</p><p>blktool [options] device [unmask-irq off|on]</p><p>blktool [options] device [version]</p><p>blktool [options] [version]</p><p>blktool [options] device [wcache off|on]</p><h2>DESCRIPTION</h2>
<p><b>blktool</b> is used for querying and/or changing settings of a block device.</p>
<p><i>device</i> is the name of the block device to query or modify.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>For a few commands, blktool will flush the buffers of the block device out to disk, before performing the requested command. Specify this option, &quot;force&quot;, disables any flushing blktool would attempt to do.  </dd> 
<dt><b>-t class</b></dt> 
<dd>where class is one of 'ide', 'ata', 'scsi', 'i2o', or 'auto' to override the default auto-detection of device class.  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>acoustic-mgmt</b></dt> 
<dd>Query or set underlying device's acoustic level.  </dd> 
<dt><b>block-sz</b></dt> 
<dd>Query or set device block size.  </dd> 
<dt><b>bus-id</b></dt> 
<dd>Query device bus id.  </dd> 
<dt><b>bus-state</b></dt> 
<dd>Query or set device bus state (0 off, 1 on, 2 tristate)  </dd> 
<dt><b>class</b></dt> 
<dd>Query the detected (or overridden, via -t) device class. Typically this will result in 'ATA' or 'SCSI' for most devices. Detection is based on device major; thus your SATA device may appear as 'SCSI'.  </dd> 
<dt><b>cd-speed</b></dt> 
<dd>Set CD-ROM device speed (in Kbytes/sec).  </dd> 
<dt><b>defect-mgmt</b></dt> 
<dd>Toggle underlying device's defect management (obsolete).  </dd> 
<dt><b>dev-keep-settings</b></dt> 
<dd>Toggle underlying device's revert-to-defaults-on-reset feature.  </dd> 
<dt><b>dev-read-ahead</b></dt> 
<dd>Toggle underlying device's read-ahead feature.  </dd> 
<dt><b>dma</b></dt> 
<dd>Toggle DMA data transfer. Omitting the on/off argument will print the current state.  </dd> 
<dt><b>geometry</b></dt> 
<dd>Query device geometry (cylinders / heads / sectors / etc.).  </dd> 
<dt><b>i2o-rcache</b></dt> 
<dd>Query or set an I2O block device's read cache.  </dd> 
<dt><b>i2o-wcache</b></dt> 
<dd>Query or set an I2O block device's write cache.  </dd> 
<dt><b>id</b></dt> 
<dd>Query IDENTIFY [PACKET] DEVICE data.  </dd> 
<dt><b>keep-settings</b></dt> 
<dd>Keep settings across device resets. Omitting the on/off argument will print the current state.  </dd> 
<dt><b>media</b></dt> 
<dd>Lock in (or unlock) a removable device.  </dd> 
<dt><b>multiple-count</b></dt> 
<dd>Set multiple count for use in READ/WRITE MULTIPLE commands.  </dd> 
<dt><b>no-write-err</b></dt> 
<dd>Toggle ignore-write-errors flag. Omitting the on/off argument will print the current state.  </dd> 
<dt><b>pio-data</b></dt> 
<dd>ATA PIO data transfer via 16-bit or 32-bit I/O. Omitting the on/off argument will print the current state.  </dd> 
<dt><b>pio-mode</b></dt> 
<dd>Set underlying ATA device's PIO data transfer mode.  </dd> 
<dt><b>pm-mode</b></dt> 
<dd>Set underlying device's Advanced Power Management mode.  </dd> 
<dt><b>queued-depth</b></dt> 
<dd>Query or set underlying device's queue depth.  </dd> 
<dt><b>read-ahead</b></dt> 
<dd>Query or set block device read-ahead (in units of sectors).  </dd> 
<dt><b>readonly</b></dt> 
<dd>Toggle block device read-only setting. Omitting the on/off argument will print the current state.  </dd> 
<dt><b>reread-part</b></dt> 
<dd>Re-read partition table.  </dd> 
<dt><b>reset</b></dt> 
<dd>Execute device reset.  </dd> 
<dt><b>sector-sz</b></dt> 
<dd>Query device sector size.  </dd> 
<dt><b>sleep</b></dt> 
<dd>Put device to sleep immediately.  </dd> 
<dt><b>standby</b></dt> 
<dd>Put device in standby mode.  </dd> 
<dt><b>unmask-irq</b></dt> 
<dd>Toggle unmasked irqs. Omitting the on/off argument will print the current state.  </dd> 
<dt><b>version</b></dt> 
<dd>Print version number and exit.  </dd> 
<dt><b>wcache</b></dt> 
<dd>Toggle underlying device's writeback cache.  </dd>
</dl> <h2>BUGS</h2>
<p>Inevitably there are some. Please report any you find.</p>
 <h2>AUTHOR</h2>
<p><b>blktool</b> was written by Jeff Garzik.</p>
 <h2>AVAILABILITY</h2>
<p><b>blktool</b> is available over the Web on the SourceForge site at http://sourceforge.net/projects/gkernel/</p>
