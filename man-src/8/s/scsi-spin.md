---
title: "scsi-spin(8)"
name: "scsi-spin"
section: "8"
letter: "s"
url: "/docs/linux/man/8-scsi-spin/"
description: "scsi-spin – spin up and down a SCSI device"
---

<p>scsi-spin – spin up and down a SCSI device</p> <h2>SYNOPSIS</h2>
<pre><code>scsi-spin [-options...] [device]</code></pre><h2>DESCRIPTION</h2>
<p><b>scsi-spin</b> let the user to manually spin up and down a SCSI device.</p>
<p>This command is particularly useful if you've got noisy (or hot) drives in a machine that you rarely need to access. This is <b>not</b> the same as the kernel patch that's floating around that will automatically spin down the drive after some time. <b>scsi-spin</b> is completely manual, and spinning down a drive that's in use, especially the one containing the scsi-spin binary, is probably a <b>really</b> bad idea.</p>
<p>To avoid running in trouble with such cases, <b>scsi-spin</b> verifies that the device to work on is not currently in use by scanning the mounted file system description file for a partition living on it and issue an error if this the case.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --up</b></dt> 
<dd>spin up device.</dd> 
<dt><b>-d, --down</b></dt> 
<dd>spin down device.</dd> 
<dt><b>-e, --loej</b></dt> 
<dd>load or eject medium from drive (use along with <b>-u</b> or <b>-d</b> )</dd> 
<dt><b>-w, --wait=[n]</b></dt> 
<dd>wait up to <b>n</b> seconds for the spin up/down command to complete. Default is to return immediately after the command was sent to the device. Either repeat <b>-w</b> n times or set <b>n</b> to define the time to wait before to report a timeout.</dd> 
<dt><b>-l, --lock</b></dt> 
<dd>prevent removal of medium from device.</dd> 
<dt><b>-L, --unlock</b></dt> 
<dd>allow removal of medium from device.</dd> 
<dt><b>-I, --oldioctl</b></dt> 
<dd>use legacy ioctl interface instead of SG_IO to dialog with device (could not be supported on all platforms). <b>-e</b> and <b>-w</b> are not allowed with this option.</dd> 
<dt><b>-v, --verbose=[n]</b></dt> 
<dd>verbose mode. Either repeat <b>-v</b> or set <b>n</b> accordingly to increase verbosity. 1 is verbose, 2 is debug (dump SCSI commands and Sense buffer).</dd> 
<dt><b>-f, --force</b></dt> 
<dd>force spinning up/down the device even if it is in use.</dd> 
<dt><b>-n, --noact</b></dt> 
<dd>do nothing but check if the device is in use.</dd> 
<dt><b>-p, --proc</b></dt> 
<dd>use /proc/mounts instead of /etc/mtab to determine if the device is in use or not.</dd> 
<dt><b>device</b></dt> 
<dd>the device is any name in the filesystem which points to a SCSI block device (sd, scd) or generic SCSI device (sg). See section below.  </dd>
</dl> <h2>SCSI devices naming convention</h2> <h3>Old kernel naming convention</h3>
<p>It is typically <i>/dev/sd[a-z]</i> , <i>/dev/scd[0-9]*</i> or <i>/dev/sg[0-9]*.</i></p>
 <h3>scsidev naming convention</h3>
<p>It is typically <i>/dev/scsi/s[rdg]h[0-9]*-e????c?i?l?</i> or <i>/dev/scsi/&lt;aliasname&gt;.</i></p>
 <h3>devfs naming convention</h3>
<p>It is typically /dev/scsi/host[0-9]/bus[0-9]/target[0-9]/lun[0-9]/disc (same for cd and generic devices) or short name /dev/sd/c[0-9]b[0-9]t[0-9]u[0-9] when <b>devfsd</b> &quot;new compatibility entries&quot; naming scheme is enabled.</p>
 <h2>SEE ALSO</h2>
<p><b>scsiinfo</b>(8), <b><a href="/docs/linux/man/8-sg_start/">sg_start</a></b>(8), <b><a href="/docs/linux/man/4-sd/">sd</a></b>(4), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5),</p>
 <h2>AUTHORS</h2>
<p>Eric Delaunay &lt;delaunay@debian.org&gt;, 2001 <br/> Rob Browning &lt;rlb@cs.utexas.edu&gt;, 1998</p>
