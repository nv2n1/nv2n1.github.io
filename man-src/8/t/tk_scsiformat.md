---
title: "tk_scsiformat(8)"
name: "tk_scsiformat"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tk_scsiformat/"
description: "tk_scsiformat – low level format an scsi disk device with a nice user interface"
---

<p>tk_scsiformat – low level format an scsi disk device with a nice user interface</p> <h2>SYNOPSIS</h2>
<pre><code>tk_scsiformat [device]</code></pre><h2>DESCRIPTION</h2>
<p>Low level formats the SCSI device identified by the scsi disk or generic scsi device node <i>device</i>. You must be root to perform this operation. When you do not specify a <i>device</i>, <b>tk_scsiformat</b> gives you a list to select a disk device from.</p>
<p><b>tk_scsiformat</b> is a Tcl/Tk user interface to <b>scsiformat</b>(8).</p>
<p>You should read that manual page for the general operation of <b>scsiformat</b>. All common X11 and Tcl/Tk options apply.</p>
<p>By the nature of graphical user interfaces, there should not be much to explain here. All entry fields refer directly to <b>scsiformat</b>(8) options.</p>
<p>In addition to those, you are able to save your selections to be used as defaults for this device next time in a file <i>/usr/lib/scsi/scsiformat.defs.*</i> by pressing the <b>&lt;Save Defaults&gt;</b> button. This is intended and very handy for formatting of removable medias. Note, however, that <b>tk_scsiformat</b> is not as clever as <b>scsiformat</b>(8) (or even tries to be) to find if multiple ways to refer to the same scsi device (disk device, generic device).</p>
<p>Furthermore, you can select (or enter freely) a command to automatically make a file system on the newly formatted disk.</p>
<p>While formatting a nice completion bar is drawn. Alas, I could not really implement querying progress from a target device yet.</p>
<p>The <i>/usr/lib/scsi/tworands</i> binary is used to calculate two random integers which is not supported by plain Tcl/Tk.</p>
 <h2>BUGS</h2>
<p>When not specifying a device to format, <b>tk_scsiformat</b> will prepare a list of disk devices to choose from. Alas, if a blocking format operation is running on one of them, <b>tk_scsiformat</b> will block in a non interruptible disk wait sleep.</p>
<p>Old status files in <i>/tmp</i> will confuse <b>tk_scsiformat.</b> However, they are removed after 48 hours.</p>
<p>Restrictions of the <b>SCSI_IOCTL_SEND_COMMAND</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) call for the <b><a href="/docs/linux/man/4-sd/">sd</a></b>(4) device make it impossible to issue a <b>FORMAT_UNIT</b> command with more than 4096 bytes of arguments. This could be avoided by using the proper generic scsi device <i>/dev/sg*</i> instead, at least where the kernel is compiled to support it. Most of the time this is not needed though and thus I'm myself to lazy to do it.</p> <h2>FILES</h2>
<p><i>/usr/lib/scsi/tworands</i> <br/> <i>/usr/lib/scsi/scsiformat.defs.*</i> <br/> <i>/tmp/scsiformat.xx:xx:xx:xx:xxxxxxxx</i> <br/> <i>/dev/sd*</i> <br/> <i>/dev/sg*</i></p>
 <h2>SEE ALSO</h2>
<p><b>scsiformat</b>(8), <b>scsiinfo</b>(8), <b>scsi-config</b>(8), <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8), <b><a href="/docs/linux/man/4-sd/">sd</a></b>(4).</p>
 <h2>AUTHOR</h2>
<p>Michael Weller &lt;eowmob@exp-math.uni-essen.de&gt;</p>
