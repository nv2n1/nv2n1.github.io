---
title: "scsiinfo(8)"
name: "scsiinfo"
section: "8"
letter: "s"
url: "/docs/linux/man/8-scsiinfo/"
description: "scsiinfo – query information from a scsi device"
---

<p>scsiinfo – query information from a scsi device</p> <h2>SYNOPSIS</h2>
<pre><code>scsiinfo [-options...] [device]</code></pre><h2>DESCRIPTION</h2>
<p><b>scsiinfo</b> queries information from an scsi target. This means generally using the <b>INQUIRY</b> scsi command or reading out SCSI-II mode pages (the number of the mode pages and corresponding sections of the SCSI-II sections is given below). It allows also to modify some of these settings on the scsi device (if it supports it).</p>
<p>Except for the <b>-v</b> and <b>-l</b> options you must specify exactly one scsi device to work on. You may specify any linux scsi device disk, tape, cdrom, generic scsi.</p>
<p>Some scsi devices (typically non removable disks) will allow to store your modifications in some non volatile memory. Some of these settings (for example those dealing with the layout of logical blocks and sectors set aside as replacements for erroneous blocks) might render the disk unusable until a low level format.</p>
 <h2>OPTIONS</h2> <h3>Information available from most SCSI devices (includes SCSI-I)</h3>
<dl> 
<dt><b>-i</b></dt> 
<dd>display all information from the <b>INQUIRY</b> scsi command.</dd> 
<dt><b>-s</b></dt> 
<dd>displays the unit serial number using the <b>INQUIRY</b> scsi command.</dd> 
<dt><b>-d</b></dt> 
<dd>display factory and grown defect lists (typically for disks only). <p>It is currently only possible to return defect information up to 4096 bytes. Longer defect lists are truncated. See the <b>BUGS</b> section.</p> </dd> 
<dt><b>-f</b><i> arg</i></dt> 
<dd>specify the format in which to return the defect information. The target may decide to fail reporting defect information in unsupported formats or decide to return data in a different format. <b>scsiinfo</b> supports all SCSI-II specified defect formats:</dd>
</dl> <dl> 
<dt><b>-Flogical</b></dt> 
<dd>logical blocks. Use of this format is discouraged as the assignment of logical blocks varies according to format parameters and status of the defect list, hence is no unique specification of defects.</dd> 
<dt><b>-Fphysical</b></dt> 
<dd>physical blocks. Return defect as cylinder, head, physical sector triples.</dd> 
<dt><b>-Findex</b></dt> 
<dd>defect bytes from index. Return defect as cylinder, head, byte offset from index. The SCSI-II standard is not very clear on this to me. It is unclear to me if there is a single bad byte, this offset away from the index hole on the disk (this is only figuratively, there won't be a hole as used to be on 5 1/4&quot; floppy disks), or if all bytes from the index to this position are considered to be bad.</dd>
</dl>  <h3>SCSI-II mode pages</h3>
<dl> 
<dt><b>-C</b></dt> 
<dd>displays information from Control Mode Page. (Page <b>0Ah</b>, section <b>7.3.3.1</b>)</dd> 
<dt><b>-D</b></dt> 
<dd>displays information from Disconnect-Reconnect Page. (Page <b>02h</b>, section <b>7.3.3.2</b>)</dd> 
<dt><b>-p</b></dt> 
<dd>displays information from Peripheral Device Page. (Page <b>09h</b>, section <b>7.3.3.3</b>)</dd> 
<dt><b>-c</b></dt> 
<dd>displays information from Caching Page. (Page <b>08h</b>, section <b>8.3.3.1</b>)</dd> 
<dt><b>-f</b></dt> 
<dd>displays information from Format Device Page. (Page <b>03h</b>, section <b>8.3.3.3</b>)</dd> 
<dt><b>-n</b></dt> 
<dd>displays information from Notch and Partition Page. (Page <b>0Ch</b>, section <b>8.3.3.5</b>) <p>A huge scsi disk might be divided into several notches. These are regions of logical blocks or cylinders on the disk. Each such notch might have different values for the other mode pages.</p> <p>Typically a modern disk will have several notches and have more sectors per track on the inner tracks/notches on the disk and more sectors per track on the outer (longer) tracks for optimal capacity. Also different amounts of reserved backup sectors may be available in the notches depending on their capacity.</p> </dd> 
<dt><b>-e</b></dt> 
<dd>displays information from Error Recovery page. (Page <b>01h</b>, section <b>8.3.3.6</b>)</dd> 
<dt><b>-g</b></dt> 
<dd>displays information from Rigid Disk Drive Geometry Page. (Page <b>04h</b>, section <b>8.3.3.7</b>)</dd> 
<dt><b>-V</b></dt> 
<dd>displays information from Verify Error Recovery Page. (Page <b>07h</b>, section <b>8.3.3.8</b>)  </dd>
</dl> <h3>Select mode page set</h3>
<p>By default the current settings are queried from the devices. You can however specify one of these:</p>

<dl> 
<dt><b>-M</b></dt> 
<dd>displays manufacturer defaults instead of current values.</dd> 
<dt><b>-S</b></dt> 
<dd>displays defaults saved in NVRAM instead of current values.</dd> 
<dt><b>-m</b></dt> 
<dd>displays modifiable fields instead of current values (All bits set in modifiable fields).  </dd>
</dl> <h3>Miscellaneous</h3>
<dl> 
<dt><b>-v</b></dt> 
<dd>Show <b>scsiinfo</b> version.</dd> 
<dt><b>-vv</b></dt> 
<dd>Dump sense buffer in case of error.</dd> 
<dt><b>-a</b></dt> 
<dd>All of the above (expect listing defects).</dd> 
<dt><b>-l</b></dt> 
<dd>List scsi devices known to the system.</dd> 
<dt><b>-L</b></dt> 
<dd>List mode pages pages supported by this <b>scsiinfo</b> version and target (notched pages and active notch are also returned).</dd> 
<dt><b>-X</b></dt> 
<dd>displays output suitable for the X-based interface. Instead of nice explanations, just the bare values are written to stdout.</dd> 
<dt><b>-R</b></dt> 
<dd>Replace parameters. Use with <b>-X</b> and specify the values to set on the command line in the order and format as <b>-X</b> uses to report them. (Expert use only, definitely use the Tcl/Tk interface <b>scsi-config</b>(8)<b>to</b>modify<b>settings.)</b> <p>Use this in conjunction with <b>-S</b> to modify the NVRAM settings.</p>  </dd>
</dl>
<p><b>-X</b> and <b>-R</b> can be used only with one of the display page options.</p>
<p><b>-m</b> and <b>-M</b> cannot be used with <b>-R</b>.</p>
<p>You may use <b>-M</b>, <b>-S</b> with <b>-L</b> though it will make no difference. As a special goodie when using <b>-LXR</b> then a <i>/bin/sh</i> script is written to stdout that will restore the current settings of the target when executed. You can use one of <b>-M</b>, <b>-S</b> with <b>-LXR</b> to save the corresponding values.</p> <h2>BUGS</h2>
<p>Restrictions of the <b>SCSI_IOCTL_SEND_COMMAND</b> <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) call make it impossible to send or receive more than 4096 bytes of arguments. This could be avoided by using the proper generic scsi device <i>/dev/sg*</i> instead, at least where the kernel is compiled to support it. Most of the time this is not needed though and thus I'm myself to lazy to do it. It will basically just truncate the vendor specified primary defect lists. Thus I'm too lazy to fix it.</p>
 <h2>FILES</h2>
<p><i>/dev/sd*</i> <br/> <i>/dev/sg*</i> <br/> <i>/dev/scd*</i> <br/> <i>/dev/st*</i> <br/> <i>/dev/nst*</i> <br/> <i>/dev/rmt*</i> <br/> <i>/dev/nrmt*</i></p>
 <h2>SEE ALSO</h2>
<p><b>scsi-config</b>(8), <b>scsiformat</b>(8), <b>tk_scsiformat</b>(8), <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8), <b><a href="/docs/linux/man/4-sd/">sd</a></b>(4),</p>
<p><b>Draft proposed</b> <br/> <b>American National Standard</b> <br/> <b>for information systems</b></p>
<p><b>SMALL COMPUTER SYSTEM INTERFACE - 2</b> <br/> <b>(SCSI-2)</b></p>
<p><b>MARCH 9, 1990</b></p>
 <h2>AUTHORS</h2>
<p>Eric Youngdale. <br/> Michael Weller &lt;eowmob@exp-math.uni-essen.de&gt;, Versions 1.5 &amp; 1.7</p>
