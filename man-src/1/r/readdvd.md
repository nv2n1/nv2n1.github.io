---
title: "readdvd(1)"
name: "readdvd"
section: "1"
letter: "r"
url: "/docs/linux/man/1-readdvd/"
description: "readdvd – is creating an image of your source dvd media or medias even if it has / they have corrupted blocks"
---

<p>readdvd – is creating an image of your source dvd media or medias even if it has / they have corrupted blocks</p> <h2>SYNOPSIS</h2>
<pre><code>readdvd [-l] [-h]
readdvd -d DEVICE1 [-d DEVICE2] [-d ...] -o file.iso [-s #] [-v] [-vv]</code></pre><h2>DESCRIPTION</h2>
<p>readdvd reads even a corrupted dvd and writes the the result into a new image file on your harddisk.</p> <h2>DEVICE</h2>
<p>can be an IDE, SCSI, SATA, USB or FireWire connected optical drive. Not all SATA controller support all Plextor features.</p>
<p><b>Linux:</b> <br/> <i>/dev/hdX:</i> IDE device <br/> <i>/dev/scdX:</i> Linux 2.4: SATA, SCSI, USB device, or IDE device via ide-scsi emulation <br/> <i>/dev/srX:</i> Linux 2.6: IDE device via new ATA layer, SCSI or USB device</p>
<p><b>OpenBSD/NetBSD:</b> <br/> <i>/dev/rcdX</i></p>
<p><b>FreeBSD:</b> <br/> <i>/dev/cd:</i> SCSI device <br/> <i>/dev/acd:</i> ATA device</p>
<p><b>MacOS X:</b> <br/> <i>/dev/disk:</i></p>
<p><b>win32:</b> <br/> <i>C:,D:,E:, ... X:,Y:,Z:</i></p>
 <h2>OPTIONS</h2>
<p><b>-l</b> 	scan busses for all available CD and DVD devices</p>
<p><b>-h</b> 	help shows available options.</p>
<p><b>-o file.iso</b> <br/> write data to imagefile named file.iso</p>
<p><b>-s </b>#		read source media with selected speed</p>
<p><b>-v</b>		use verbose mode</p>
<p><b>-vv</b>		use extended verbose mode</p>
 <h2>INTERACTIVE MODUS</h2>
<p><b>q</b> 	stop reading media and exit</p>
<p><b>w</b> 	save sector map which is currently read and continue with the next one</p>
 <h2>EXAMPLES</h2>
<p><b>readdvd -d /dev/sr0 -o filename.iso -s 8 -v</b> <br/> create an image filename.bin of inserted media in device /dev/sr0 with read speed 8 in verbose mode. <b></b> <b></b> <b></b> <b></b> <b></b> <b></b>please report man page improvements to T.Maguin@web.de<b></b></p>
