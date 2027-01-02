---
title: "f1tattoo(1)"
name: "f1tattoo"
section: "1"
letter: "f"
url: "/docs/linux/man/1-f1tattoo/"
description: "f1tattoo – disc T@2 feature for Yamaha F1 CD-RW devices"
---

<p>f1tattoo – disc T@2 feature for Yamaha F1 CD-RW devices</p> <h2>SYNOPSIS</h2>
<pre><code>f1tattoo [-l] [-h]
f1tattoo -d DEVICE [-c] [-s] [--tattoo-test]
f1tattoo -d DEVICE --tattoo-raw &lt;file.raw&gt;
f1tattoo -d DEVICE --tattoo-png &lt;file.png&gt;</code></pre><h2>DESCRIPTION</h2>
<p>f1tattoo is the linux console tool to use the Yamaha disc T@2 feature. You won't get satisfying results on Phtalocyanin dye.</p> <h2>FEATURES</h2>
<p>You can disc T@2 with these drives: <br/> Yamaha F1 CD-RW, Yamaha F1DX</p>
 <h2>DEVICE</h2>
<p>can be an IDE, SCSI, SATA, USB or FireWire connected optical drive. Not all SATA controller support all Plextor features.</p>
<p><b>Linux:</b> <br/> <i>/dev/hdX:</i> IDE device <br/> <i>/dev/scdX:</i> Linux 2.4: SATA, SCSI, USB device, or IDE device via ide-scsi emulation <br/> <i>/dev/srX:</i> Linux 2.6: IDE device via new ATA layer, SCSI or USB device</p>
<p><b>OpenBSD/NetBSD:</b> <br/> <i>/dev/rcdX</i></p>
<p><b>FreeBSD:</b> <br/> <i>/dev/cd:</i> SCSI device <br/> <i>/dev/acd:</i> ATA device</p>
<p><b>MacOS X:</b> <br/> <i>/dev/disk:</i></p>
<p><b>win32:</b> <br/> <i>C:,D:,E:, ... X:,Y:,Z:</i></p>
 <h2>OPTIONS</h2>
<p><b>-l, --scanbus</b> <br/> scan busses for all available CD and DVD devices.</p>
<p><b>-h, --help</b> <br/> help. show available options.</p>
<p><b>-c, --current</b> <br/> show current drive settings of selected device</p>
<p><b>-s, --supported</b> <br/> show supported features of selected device</p>
<p><b>--tattoo-test</b> <br/> write DiscT@2 test image</p>
<p><b>--tattoo-raw tattoo.raw</b> <br/> write DiscT@2 using raw data from tattoo.raw file</p>
<p><b>--tattoo-png tattoo.png</b> <br/> write DiscT@2 using png image from tattoo.png file 		check if f1tattoo compiled with png support using --help option</p>
<p><b>-v, --verbose</b> <br/> give verbose output</p> <h2>EXAMPLES</h2>
<p><b>f1tattoo -l</b> <br/> list all available CD- and DVD-devices</p>
<p><b>f1tattoo -d /dev/hdc --tattoo-raw filename.raw</b> <br/> writes DiscT@2 using filename.raw file on media in device /dev/hdc <b></b> <b></b> <b></b> <b></b> <b></b> <b></b>please report man page improvements to T.Maguin@web.de</p>
