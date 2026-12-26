---
title: "sg_prevent(8)"
name: "sg_prevent"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_prevent/"
description: "sg_prevent – send SCSI PREVENT ALLOW MEDIUM REMOVAL command"
---

<p>sg_prevent – send SCSI PREVENT ALLOW MEDIUM REMOVAL command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_prevent [--allow] [--help]
    [--prevent=PC] [--verbose] [--version]
  DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SCSI PREVENT ALLOW MEDIUM REMOVAL command to <i>DEVICE</i>. The default action of this utility is to prevent the removing or ejecting of the medium from a drive. This is done by ignoring the SCSI START STOP UNIT command (see sg_start) and ignoring the eject button on the drive when the user presses it. Drives that hold removable disks, tape cartridges or cd/dvd media typically implement this command. The definition of the &quot;prevent&quot; codes for this command differ between disks and tapes (covered by SBC-3 and SSC-3) and cd/dvd drives (covered by MMC-5). The &quot;prevent codes&quot; described here are from MMC-5.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-a</b>, <b>--allow</b></dt> 
<dd>allow medium removal. This is equivalent to setting to '--prevent=2'. Cannot be used with <i>--prevent=PC</i> option (i.e. either use no options (hence prevent removal), this option or <i>--prevent=PC</i>).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-p</b>, <b>--prevent</b>=<i>PC</i></dt> 
<dd>where <i>PC</i> is a prevent code value. Defined values are: 0 allows removal, 1 prevents removal (default), 2 allows persistent removal while 3 prevents persistent removal. &quot;Persistent&quot; in this context means that the initiator (port) that successfully uses code 3 blocks other initiators (ports) from allowing removal. A &quot;persistent prevent&quot; state can be cleared by the owner allowing persistent removal (code 2) or a power cycle (or anything that resets the device (LU)) or some special commands (e.g. various service actions of Persistent Reserve Out, see SPC-3).</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status of sg_prevent is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2012 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_start(sg3_utils), sg_persist(sg3_utils)</b></p>
