---
title: "cdvdcontrol(1)"
name: "cdvdcontrol"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdvdcontrol/"
description: "cdvdcontrol – Tool to get full control on your Plextor optical device"
---

<p>cdvdcontrol – Tool to get full control on your Plextor optical device</p> <h2>SYNOPSIS</h2>
<pre><code>cdvdcontrol -l
cdvdcontrol [-d DEVICE] [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>pxcontrol gives you access on all features that are supported by your Plextor drive. This tool is what you want, when you use optical devices which were manufactured by Plextor.</p>
<p><b>-l</b>	scan busses for all available optical devices</p> <h2>FEATURES</h2>
<p>cdvdcontrol supports the following features: <b>AutoStrategy, BitSetting, DiagnoseMode, GigaRec, Hide-CDR,</b> <b>MediaLock, PlexEraser, PoweRec, SecuRec, SilentMode, SingleSession, Simulation, SpeedRead and VariRec</b>.</p>
<p>The available features depend on your drive. Take a look at http://www.plextor.com or simply read the glossar on: <br/> http://qpxtool.sourceforge.net/glossar.html to see supported features.</p>
 <h2>DEVICE</h2>
<p>can be an IDE, SCSI, SATA, USB or FireWire connected optical drive. Not all SATA controller support all Plextor features.</p>
<p><b>Linux:</b> <br/> <i>/dev/hdX:</i> IDE device <br/> <i>/dev/scdX:</i> Linux 2.4: SATA, SCSI, USB device, or IDE device via ide-scsi emulation <br/> <i>/dev/srX:</i> Linux 2.6: IDE device via new ATA layer, SCSI or USB device</p>
<p><b>OpenBSD/NetBSD:</b> <br/> <i>/dev/rcdX</i></p>
<p><b>FreeBSD:</b> <br/> <i>/dev/cd:</i> SCSI device <br/> <i>/dev/acd:</i> ATA device</p>
<p><b>MacOS X:</b> <br/> <i>/dev/disk:</i></p>
<p><b>win32:</b> <br/> <i>C:,D:,E:, ... X:,Y:,Z:</i></p>
 <h2>AutoStrategy</h2>
<p>AutoStrategy (AS) is a Feature to determine a writing strategy for an inserted empty DVD media. Writing strategies are saved in the AutoStrategy DataBase (ASDB). This command needs a specified <b>DEVICE</b>.</p>
<p><b>--as-mode</b> <i>mode</i> <br/> select the AutoStrategy mode</p>
<p><b>	auto</b> 	drive selects the strategy from the ASDB or from <br/> the firmware. If there is no entry available, a <br/> new one is created. <br/> <b>	forced</b>	creates a new ASDB entry, even if there is already <br/> one available in the ASDB. <br/> <b>	on</b>		an existing AS from the DB is used. If there is no <br/> entry, the strategy from the firmware is used. <br/> <b>	off</b>		only strategy from the firmware is used. If there <br/> is no entry available, the default strategy is used.</p>
<p><b>--as-list</b> 		view complete ASDB list.</p>
<p><b>--as-on</b> <i>#</i> <br/> activate ASDB entry number X (value between 1-10).</p>
<p><b>--as-off</b> <i>#</i> <br/> deactivate ASDB entry number X (value between 1-10).</p>
<p><b>--as-del</b> <i>#</i> <br/> delete ASDB entry number X (value between 1-10).</p>
<p><b>--as-clear</b> <br/> remove all ASDB entries form the ASDB.</p>
<p><b>--as-create</b> <i>mode</i> <br/> creates an AS database entry. <br/> Mode should be combination if [q|f] and [a|r]</p>
<p><b>		 q</b>		quick AS creating. <br/> <b>		 f</b>		full AS creating. Media is written. <br/> <b>		 a</b>		AS is appended to the list in the ASDB. <br/> <b>		 r</b>		AS entry replaces relying ASDB entry.</p>

<p><b>--as-load</b> <i>#</i> <br/> load an ASDB from a file. <br/> <i>		Experimental</i></p>
<p><b>--as-save</b> <i>#</i> <br/> save ASDB into file. For PX-755/PX-760 only! <br/> PX-755 export maybe buggy. <br/> <i>		Experimental</i></p>

 <h2>BitSetting</h2>
<p>due to some compatibility problems of some DVD readers, it could make sense to use BitSetting, which sets the Booktype of media to DVD-ROM. This <b>OPTION</b> requiers a specified <b>DEVIVE</b>.</p>
<p><b>--bitset+r</b> <i>mode</i> <br/> enable / disable Bitsetting for DVD+R. <br/> <b>		on</b>	defines DVD+R as DVD-ROM media. <br/> <b>		off</b>	keeps DVD+R media as what it is.</p>
<p><b>--bitset+rdl</b> <i>mode</i> <br/> enable / disable Bitsetting for DVD+R DL.</p>
<p><b>		on</b>	define DVD+R DL media as DVD-ROM media. <br/> <b>		off</b>	keeps DVD+R DL media as what it is. 	</p> <h2>DiagnoseMode</h2>
<p>are <b>OPTIONS</b> to detect the drive itself, the current settings and the available features.</p>
<p><b>-c, --current</b>		show current status of selected <b>DEVICE</b>.</p>
<p><b>-h, --help</b>		show help.</p>
<p><b>-l, --scan</b>		search all busses and list detected drives.</p>
<p><b>-s, --supported</b>	show features supported by selected <b>DEVICE</b>.</p>
<p><b>-v</b>				show output in verbose mode. 		</p> <h2>GigaRec</h2>
<p>Increase (higher value) or Decrease (lower value) the regular capacity, which can be written on CD media. Ejecting the disc results in flushing the GigaRec settings. Buffer UnderrunProof is disabled while GigaRec is active. The recording speed is limited to 4x or 8x DAO. Use cdrdao or cdrskin for writing media with GigaRec function. Otherwise if you use cdrecord your values are flushed. GigaRec settings need a specified <b>DEVICE</b>.</p>
<p><b>--gigarec</b> <i>#</i> <br/> set GigaRec to &lt;state&gt;, which is a value in the <br/> range of 0.6, 0.7, ..., 1.3, 1.4 or off.</p>
 <h2>Hide-CDR</h2>
<p>prevents media from being detected by an application as CD-R to defeat the ATIP protection. Hide-CDR settings need a specified <b>DEVICE</b>.</p>
<p><b>--hcdr</b> <i>[on|off]</i> <br/> enable / disable Hide-CDR. <br/> <b>	 	on</b>	enable Hide-CDR. Defeating ATIP protection. <br/> <b>	 	off</b>	disable Hide-CDR.</p> <h2>MediaLock</h2>
<p>can lock your media to prevent an accidentally opening. It is always a good idea lock the drive. This <b>OPTION</b> needs a specified <b>DEVICE</b>. <br/> <b>--lock</b> <br/> enable lock modus. Media can not be removed. <br/> <b>--unlock</b> <br/> disable lock modus. Media can be removed. 	</p> <h2>PlexEraser</h2>
<p>destroys the data on your CD/DVD and makes it unreadable. <b>DEVICE</b> needs to be specified for this command.</p>
<p><b>--destruct</b> <i>mode</i> <br/> WARNING: command destroys your media.</p>
<p><b>		quick</b>	destroy only the lead in of CD/DVD media. <br/> <b>		full</b>		destroy complete CD/DVD media. 	</p> <h2>PoweRec</h2>
<p><b>P</b>lextor <b>O</b>ptimised <b>W</b>riting <b>E</b>rror <b>Re</b>duction <b>C</b>ontrol (PoweRec) should detect the optimized writing speed for your media-combination. Higher recording speeds than recommended can result in increased writing errors. PoweRec should prevent you from these errors. <b>DEVICE</b> needs to be specified for this command.</p>
<p><b>--powerec</b> <i>[on|off]</i> <br/> enable / disable PoweRec. <br/> <b>		on</b>	enable PoweRec. enabled by default. <br/> <b>		off</b>	disable PoweRec.</p>
 <h2>SecuRec</h2>
<p>Creates a password protected CD-R. To access a password protected CD-R, it is necessary to enter the correct password and to specify the <b>DEVICE</b></p>
<p><b>--nosecurec</b> 	 disable SecuRec.</p>
<p><b>--securec</b> <i>&lt;passwd&gt;</i> <br/> enable SecuRec and use a given password. &lt;passwd&gt; <br/> must have at least four, but not more than ten characters.</p> <h2>SilentMode</h2>
<p>Allows some speed finetuning on your drives. Lower values result in more silence. You can specify read speed and tray loading speed. <b>DEVICE</b> must be specified for this command. All settings will be active after reboot. ;-) pxfw /dev/hdX -r</p>
<p><b>--silent</b> <i>[on|off]</i> <br/> enable / disable SilentMode</p>
<p><b>		on</b>	enables SilentMode. This will give you access to <br/> further speed and read settings. Default is on. <br/> <b>		off</b>	disables SilentMode.</p>
<p><b>--sm-access</b> <i>mode</i> <br/> set access time to slow or fast. This has only an affect in combination with CD/DVD speed setting.</p>
<p><b>		fast</b>	enables fast access mode. Use with speed setting. <br/> <b>		slow</b>	enables slow access mode. Use with speed setting.</p>
<p><b>--sm-cd-rd</b> <i>#</i> <br/> set maximum read speed for CDs. Default is 32x. <br/> Select speed value from 4, 8, 24, 32, 40, 48.</p>
<p><b>--sm-cd-wr</b> <i>#</i> <br/> set maximum write speed for CDs. Default is 32x. <br/> Select speed value from 4, 8, 16, 32, 48.</p>
<p><b>--sm-dvd-rd</b> <i>#</i> <br/> set maximum read speed for DVDs. Default is 12x. <br/> Select speed value from 2, 5, 8, 12, 16.</p>
<p><b>--sm-eject</b> <i>#</i> <br/> set tray eject speed. Default is 0. <br/> Select speed value from 0, 1, ..., 80.</p>
<p><b>--sm-load</b> <i>#</i> <br/> set tray load speed. Default is 63. <br/> Select speed value from 0, 1, ... , 80.</p>
<p><b>--sm-nosave</b> 	 do not save SilentMode settings</p>
 <h2>SingleSession</h2>
<p>shows only the first session of the CD. You have to enable this feature before you insert the media. This is a useful option for copy protected audio discs. <b>DEVICE</b> must be specified for this command.</p>
<p><b>--sss</b> <i>mode</i> <br/> enable / disable SingleSession. Default is off.</p>
<p><b>	 	on</b>	enable SingleSession mode for CD. <br/> <b>	 	off</b>	disable SingleSession mode for CD.</p>
 <h2>Simulation</h2>
<p>allows DVD+R writing simulation. <b>DEVICE</b> must be specified for this command.</p>
<p><b>--dvd-testwrite</b> <i>[on|off]</i> <br/> mode	enable / disable DVD+R writing simulation <b>		on</b>	enable DVD+R writing simulation mode <br/> <b>		off</b>	disable DVD+R writing simulation mode</p> <h2>SpeedRead</h2>
<p>allows increasing the read speed. This deactivates the so called Rip Lock for Video-DVDs. You can also deativate this feature by keeping the open button of your empty DVD drive pressed for three seconds. SpeedRead can increase vibrations and read errors. <b>DEVICE</b> must be specified for this command.</p>
<p><b>--spdread</b> <i>mode</i> <br/> enable / disable SpeedRead</p>
<p><b>		on</b>	enable SpeedRead. Disable Rip Lock. <br/> <b>		off</b>	disable SpeedRead. Set Rip Lock.</p> <h2>VariRec</h2>
<p>allows some laser power calibration in a range from -4 to +4. The recording speed is limited to 4x or 8x on CD-R media and to 2x, 2.4x or 4x on DVD media. The recording strategy can also be changed relying on the used media dye. The writing strategies are determining and documenting your own strategies. You would determine the differences by selecting a stretegy and doimg a writing test. VariRec settings persist after a reboot. <b>DEVICE</b> must be specified for this command. Use cdrdao or cdrskin for writing media with VariRec function. Otherwise if you use cdrecord, your values are flushed.</p>
<p><b>--varirec-cd</b> <i>#</i> <br/> set VariRec power for CD writing or set it to off. <br/> Select value <b>-4, -3, -2, -1, 0, +2, +2, +3, +4</b></p>
<p><b>--varirec-cd-strategy</b> <i>mode</i> <br/> select writing strategy for CDs depending <br/> on the used dye (Azo, Cyanine, PhtaloCyanine): <br/> select: <b>default, azo, cya, pha, phb, phc, phd</b></p>
<p><b>--varirec-dvd</b> <i>#</i> <br/> set VariRec power value for DVD writing or set it to off. <br/> Select value <b>-4, -3, -2, -1, 0, +2, +2, +3, +4</b></p>
<p><b>--varirec-dvd-strategy</b> <i>#</i> <br/> select a predefined DVD writing strategy. <br/> select value <b>0, 1, 2, 3, 4, 5, 6, 7</b></p> <h2>PioQuiet</h2>
<p>Pioneer QuietMode feature. <br/> <b>--pio-limit</b> <i>[on|off]</i> <br/> turns on/off read speed limit by 24X for CD and 8X for DVD</p>
<p><b>--pio-quiet</b> <i>mode</i> <br/> sets Pioneer performance profile <br/> available values: quiet, perf, std <br/> <b>quiet</b> turn drive into silent mode <br/> <b>perf</b> turn drive into performance ptomized mode <br/> <b>std</b> reset drive to standard mode</p>
<p><b>--pio-nosave</b> <br/> don't make Pioquiet setting permanent</p>
 <h2>EXAMPLES</h2>
<p><b>cdvdcontrol -l</b> <br/> list all available optical devices.</p>
<p><b>cdvdcontrol -d /dev/hdc --supported</b> <br/> show features that are supported by drive hdc.</p>
<p><b>cdvdcontrol -d /dev/hda --as-create q a</b> <br/> create a new ASDB entry for device hda and the <br/> inserted DVD media. Strategy is created quickly <br/> and appended to the already existing ASDB list.</p>
<p><b>cdvdcontrol -d /dev/sr2 --gigarec 0.9</b> <br/> prepare CD for GigaRec 0.9 recording. Use cdrskin <br/> or cdrdao/k3b for writing process. <b></b> <b></b> <b></b> <b></b> <b></b> <b></b>please report man page improvements to T.Maguin@web.de</p>
