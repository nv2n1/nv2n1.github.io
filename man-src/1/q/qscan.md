---
title: "qscan(1)"
name: "qscan"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qscan/"
description: "qscan – console tool for quality measurement of optical media"
---

<p>qscan – console tool for quality measurement of optical media</p> <h2>SYNOPSIS</h2>
<pre><code>qscan [-l] [-h]
qscan -d DEVICE [-S] [-i] [-m]
qscan -d DEVICE [-p] [-r] [-w] [-v]
qscan -d DEVICE [-f] [-s] [-t] [-v]
qscan -d DEVICE -t wt [-s #] [-W]</code></pre><h2>DESCRIPTION</h2>
<p>qscan is the linux console tool for error correction measuring with optical devices. The related plugin allows one to use vendor specific commands on your optical device. Currently supported vendors are Asus, Benq, Liteon, NEC, Pioneer and Plextor. For detailed information look at http://qpxtool.sourceforge.net/supported.html</p> <h2>DEVICE</h2>
<p>can be an IDE, SCSI, SATA, USB or FireWire connected optical drive. Not all SATA controller support all Plextor features.</p>
<p><b>Linux:</b> <br/> <i>/dev/hdX:</i> IDE device <br/> <i>/dev/scdX:</i> Linux 2.4: SATA, SCSI, USB device, or IDE device via ide-scsi emulation <br/> <i>/dev/srX:</i> Linux 2.6: IDE device via new ATA layer, SCSI or USB device</p>
<p><b>OpenBSD/NetBSD:</b> <br/> <i>/dev/rcdX</i></p>
<p><b>FreeBSD:</b> <br/> <i>/dev/cd:</i> SCSI device <br/> <i>/dev/acd:</i> ATA device</p>
<p><b>MacOS X:</b> <br/> <i>/dev/disk:</i></p>
<p><b>win32:</b> <br/> <i>C:,D:,E:, ... X:,Y:,Z:</i></p>
 <h2>OPTIONS</h2>
<p><b>-l, --scanbus</b> <br/> scan busses for all available optical devices</p>
<p><b>-h, --help</b>	 <br/> show help</p>
<p><b>-S, --speeds</b>	 <br/> detect available read and write speeds for selected -d DEVICE and the relating media</p>
<p><b>-i, --info</b> <br/> show device info of selected -d DEVICE</p>
<p><b>-m, --media</b>	 <br/> show media info of selected -d DEVICE</p>
<p><b>-p, --plugins</b> 	 <br/> list all available plugins</p>
<p><b>-f, --force-plugin PLUGIN [ ASUS | BENQ | BENQ_DVDROM |GENERIC |LITEON |NEC |PIONEER |PLEXTOR ]</b> 	 <br/> force usage of the selected plugin to use the vendor specific commands for the slected device. <br/> Default behaviour auto detection modus.</p>
<p><b>		[ASUS]</b>		use Asus vendor specific commands <br/> <b>		[BENQ]</b>		use Benq optical writer vendor specific commands <br/> <b>		[BENQ_DVDROM]</b>	use Benq optical reader vendor specific commands <br/> <b>		[GENERIC]</b>		use generic mmc commands <br/> <b>		[LITEON]</b>		use Liteon vendor specific commands <br/> <b>		[NEC]</b>		use NEC vendor specific commands <br/> <b>		[PIONEER]</b>		use Pioneer vendor specific commands <br/> <b>		[PLEXTOR]</b>		use Plextor vendor specific commands</p>
<p><b>-r #, --rspeed #</b>	 <br/> set read performance speed to selected value. <br/> Use -S option before, if you are unsure which speeds are supported</p>
<p><b>-s #, --speed #</b>	 <br/> set measurement speed to selected value. <br/> Use -S option before, if you don't know what speeds are supported by your device. <br/> Don't use this with -r or -w option.</p>
<p><b>-t, --test [rt|wt|errc|ft|jb|ta] </b> <br/> select the q-check you want to be proceeded. Not all tests are supported by all devices. <br/> For detailed information about the terms read the project page: <br/> http://qpxtool.sourceforge.net/glossar.html</p>
<p><b>		[rt]</b>			read transfer rate measurement <br/> <b>		[wt]</b>			write transfer rate on blank media <br/> <b>		[errc]</b>		error correction - Cx-scan / PIE, PIF, POE, POF <br/> <b>		[ft]</b> 		focus and tracking error measurement <br/> <b>		[jb]</b>			jitter and beta measurement <br/> <b>		[ta]</b>			time analyzer measurement</p>
<p><b>-w #, --wspeed #</b>	 <br/> set write speed to selected value. <br/> Use -S option before, if you don't know what write speeds are supported by your device.</p>
<p><b>-v, --verbose</b> <br/> gives verbose output and debug information</p>
<p><b>-W, --write</b> <br/> perform real write instead simulation for write transfer rate</p>
 <h2>EXAMPLES</h2>
<p><b>qscan -l</b> <br/> scan all buses for available optical devices</p>
<p><b>qscan -d /dev/sr2 -S</b> <br/> Show available speed steps of device /dev/sr2.</p>
<p><b>qscan -d /dev/sr2 -t errc -s 5</b> <br/> Proceed an error correction scan on device /dev/sr2 with 5x speed.</p>
<p><b>qscan -d /dev/sr0 -t wt -s 12</b> <br/> Proceed a write performance test in simulation mode on device /dev/sr0 (dummy mode) with 12x speed <b></b> <b></b> <b></b> <b></b> <b></b> <b></b>please report man page improvements to T.Maguin@web.de<b>	</b></p>
