---

title: "scsieject(1)"
name: "scsieject"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scsieject/"
description: "scsieject – control SCSI tape devices"
---

<p>scsieject – control SCSI tape devices</p> <h2>SYNOPSIS</h2>
<pre><code>scsieject [-f &lt;scsi-generic-device&gt;] commands</code></pre><h2>DESCRIPTION</h2>
<p>The <b>scsieject</b> command controls SCSI devices in a platform-independent manner. As long as 'mtx' works on the platform, so does 'scsieject'.</p> <h2>OPTIONS</h2>
<p>The first argument, given following <b>-f</b> , is the SCSI generic device corresponding to your tape drive. Consult your operating system's documentation for more information (for example, under Linux these are generally /dev/sg0 through /dev/sgXX, under FreeBSD these are /dev/pass0 through /dev/passX. Under Solaris this is usually the same as your tape drive (Solaris has a SCSI passthrough ioctl). You can set the STAPE or TAPE environment variable rather than use -f.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>load</b></dt> 
<dd>Load the medium into the drive. When this command is issued to a CD/DVD drive and the tray is extended the tray will be retracted if the drive is capable of it.  </dd> 
<dt><b>unload</b></dt> 
<dd>Unload the medium from the drive (also known as eject). When this command is issued to a CD/DVD drive or a tape drive the media will be ejected if the device supports it.  </dd> 
<dt><b>start</b></dt> 
<dd>Start the device. Some devices require a start command after a media changer has loaded new media into the device.  </dd> 
<dt><b>stop</b></dt> 
<dd>Stop the device. Some devices require a stop command prior to unloading the medium from the device when using a media changer.  </dd> 
<dt><b>lock</b></dt> 
<dd>Lock the device. Locks the device so that the medium cannot be removed manually.  </dd> 
<dt><b>unlock</b></dt> 
<dd>Unlock the device. Unlocks the device so that the medium can be removed manually.  </dd>
</dl> <h2>AUTHORS</h2>
<p>This program was written by Robert Nelson &lt;robertnelson@users.sourceforge.net&gt; based on the scsitape program written by Eric Lee Green &lt;eric@badtux.org&gt;. Major portions of the 'mtxl.c' library used herein were written by Leonard Zubkoff.</p> <h2>HINTS</h2>
<p>Under Linux, <b>lsscsi --generic</b> will tell you what SCSI devices you have and their device names.</p>
<p>Under FreeBSD, <b>camcontrol devlist</b> will tell you what SCSI devices you have, along with which <b>pass</b> device controls them.</p>
<p>Under Solaris 7 and 8, <b>/usr/sbin/devfsadm -C</b> will clean up your /devices directory. Then <b>find /devices -name 'st@*' -print</b> will return a list of all tape drives. /dev on Solaris is apparently only of historical interest.</p>
 <h2>BUGS AND LIMITATIONS</h2>
<p>There are no known bugs or limitations.</p>
 <h2>AVAILABILITY</h2>
<p>This version of <b>scsieject</b> is currently being maintained by Robert Nelson &lt;robertnelson@users.sourceforge.net&gt; as part of the 'mtx' suite of programs. The 'mtx' home page is http://mtx.sourceforge.net and the actual code is currently available there and via SVN from http://sourceforge.net/projects/mtx.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-loaderinfo/">loaderinfo</a></b>(1),<b><a href="/docs/linux/man/1-tapeinfo/">tapeinfo</a></b>(1),<b><a href="/docs/linux/man/1-mtx/">mtx</a></b>(1)</p>
