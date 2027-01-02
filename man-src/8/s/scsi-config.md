---
title: "scsi-config(8)"
name: "scsi-config"
section: "8"
letter: "s"
url: "/docs/linux/man/8-scsi-config/"
description: "scsi-config – query information from a scsi device with a nice user interface"
---

<p>scsi-config – query information from a scsi device with a nice user interface</p> <h2>SYNOPSIS</h2>
<pre><code>scsi-config [device]</code></pre><h2>DESCRIPTION</h2>
<p><b>scsi-config</b> queries information from an scsi target with a nice Tcl/Tk user interface. If you do not specify a device to query, <b>scsi-config</b> calculates a list of available devices and prompts it to you.</p>
<p>By the nature of a graphical user interface, most things will explain them self. Basically, <b>scsi-config</b> shows a list of buttons for certain mode pages which you may press. Those buttons which you can press and the text windows with white backgrounds can be modified by you and the modifications send back to the device.</p>
<p>In the main window there is a button to instruct the device to save the data in some non volatile memory (if it supports it). Note that this will instruct the device to save the <b>Read-Write Error Recovery Page , </b> <b>Disconnect-Reconnect Page , </b> <b>Format Device Page , </b> <b>Caching Page , and </b> <b>Control Mode Page in its NVRAM. Usually saving even a single of those should write</b> them all to the NVRAM, but you never know.</p>
<p>You can query the current, the factory default and the values in the NVRAM (which may not be the current parameters) from the device.</p>
<p>Not all combinations of button toggles or all values are valid. In general, try to set them and see which values the drive accepts. <b>scsi-config</b> rereads the device configuration immediately, s.t. you see which values where accepted.</p>
<p>Also note that some disk drives are notched, and that those have an active notch (shown in the main window) to which all your settings apply (at least those of notched pages, which are also marked in slate gray). You can select the active notch to which your settings apply (and to which the values refer) in the <b>Notch Page</b>.</p>
<p>For those devices which do not feature an NVRAM (generally removable media devices) and as a kind of backup, you can save the current settings to a file. Actually the file will be a <i>/bin/sh</i> script making the necessary <b>scsiinfo</b>(8) calls to set the saved parameters when executed.</p>
<p>There is also a nice Overview button which will query many details about the disk geometry and draw them in a nice picture. This looks esp. nice for drives with many notches, that is different regions on the disk with different tracks per sector settings. It is also very useful for notched drives as you can immediately select the mode pages for each notch.</p>
 <h2>SOME USAGE GUIDELINES</h2>
<dl> 
<dt><b>1. General Warning</b></dt> 
<dd>Generally, do not modify settings you don't understand. It is useful to know the SCSI-II specs mentioned below. Some setting may render the device unusable or even damage it. Usually a power cycle resets the state (if you do not save the weird settings in the NVRAM). Some settings affecting the assignment of logical sectors will render the disk unusable until the next low level format.</dd> 
<dt><b>2. On Write Caching</b></dt> 
<dd>As an old warning, this does also mean you should not generally switch the write cache on. At least on those drives where you have a choice at all. Reasons are twofold:</dd>
</dl> <dl> 
<dt><b>a)</b></dt> 
<dd>It is a priori unclear when the drive will actually perform the writes. This is a bad thing when considering shutdown of your machine. On the other hand, it seems sensible to assume that the drive will immediately write it's cache to disk when it is idle (after all file systems are unmounted) and due to the size of the on disk cache this will usually only need a few seconds after the shutdown (but the drive lamp will usually not glow, as it is mostly connected to the host adapter (if you have a lamp at all) and it is not participating). <p>There is a SCSI command to flush the caches. Linux could call it prior to shutting down, spinning a disk down. Due to my knowledge this is not yet done though.</p> </dd> 
<dt><b>b)</b></dt> 
<dd>As the writes are performed asynchronously, errors are reported asynchronously. The disk might return an error at some simple read instruction related to a write which was acknowledged OK several transactions ago. This generally confuses things and makes interpreting errors very difficult. Some devices are known/said to not report write errors in this mode of operation at all. <p>Just imagine that at the point where a file system is unmounted, or a new removable media is detected it could tell: Oops, BTW, there was some write error ago although I told you it was OK already.</p> </dd>
<dd>Thus, when you run a disk in write cache mode, keep it in mind when weird error messages occur and give the disk time to flush it's buffers at shutdown. Generally it would be good if you knew more vendor specific details on how the disk operates in the write cache mode.  </dd></dl>
<dl> 
<dt><b>3. Reassigning Bad Blocks Automatically</b></dt> 
<dd>One of the nice features of SCSI disk is that they allow to remap bad blocks automatically as they are detected without any user intervention. However, you actually have to enable this feature! It turned out that you can not generally assume a disk in this mode. To enable this mode or check the settings, proceed as follows:</dd>
</dl> <dl> 
<dt><b>a)</b></dt> 
<dd>Go to the <b>Read-Write Error Recovery Page</b>. <b>AWRE</b> (Automatic Write Reallocation Enable) and <b>ARRE</b> (Automatic Read Reallocation Enable) buttons enable the automatic reallocation. <p>In the same window, you can select the maximal retries performed. EER allows the disk to do some Early Error Recovery which is fast (but might misdetect or miscorrect data). A selected DCR button (Disable CoRrection Codes) disallows the disk to use any error correction codes at all (thus the drive will have to retry until it performs an error free read).</p> <p>Usually a sector will be reallocated after even a single read retry or the given number of failed write retries. When the sector cannot be recovered, it is reallocated but the data is lost and an error is signalled.</p> <p>The other buttons there apply to error reporting as well. TB Transmits the bad Block together with the error, RC Reads Continuous, that is, does not pause a read operation while retrying or using error code calculations to recover a bad block (thus may return bad data). PER lets the disk report even recovered errors (Post ERror), DTE (Disable Transfer on Error) even breaks a running data transmission when an error is detected.</p>  </dd> 
<dt><b>b)</b></dt> 
<dd>Even when the reallocation is enabled, the disk must actually have some reserved areas where to remap the bad blocks. The <b>Format Page</b> controls this. Either a given number of Alternate Sectors Per LUN is set aside for the whole disk or a given number of tracks is defined to be a <i>zone</i> and for each zone a number of sectors or tracks is put aside. These alternate data areas are where bad sectors are remapped. <p>Note that this page is very likely to apply only to the current notch on a notched disk device.</p> <p>If there are no, or not many alternate sectors reserved on your disk, you must change these settings.</p> <p>I found that those disks which allow to modify these settings are very often set to no reserved sectors at all by the vendors, as this increases the disks capacity. For the sake of stability, you should really modify these settings.</p> <p>If you decide to modify the number of alternate sectors, you must</p> </dd>
</dl> <dl> 
<dt><b>i)</b></dt> 
<dd>Save the parameters to the NVRAM of the disk.</dd> 
<dt><b>ii)</b></dt> 
<dd>Low-level format the disk drive (and not erase the NVRAM during this operation).</dd>
<dd>to make the changes be effective.  </dd></dl>
<dl> 
<dt><b>c)</b></dt> 
<dd>Esp. when you set the disk to not report recovered errors (or when it is in a write cache mode or something), and just as a general guideline, keep an eye on the grown defects list where the disk will report all the remappings which took place as your disk ages. <p>The old adventurers guide line applies: Save (Backup) Early, Save (Backup) Often. Find the right time to replace your disk avoiding too much work recovering your data.</p> </dd>
</dl>  <h2>BUGS</h2>
<p><b>scsi-config</b> could be enhanced by making better use of Tcl/Tk. I learned much about it during my work on <b>tk_scsiformat</b>(8) and their would be much room for fixes and enhances. On other hand, it fulfils it's purpose as it is quite nicely already.</p>
<p>As <b>scsi-config</b> makes heavy use of <b>scsiinfo</b>(8) all it's bugs (esp. on defect reading) apply.</p>
 <h2>FILES</h2>
<p><i>/usr/lib/scsi/cache</i>, <i>/usr/lib/scsi/control</i>, <i>/usr/lib/scsi/disconnect</i>, <i>/usr/lib/scsi/error</i>, <i>/usr/lib/scsi/format</i>, <i>/usr/lib/scsi/generic</i>, <i>/usr/lib/scsi/inquiry</i>, <i>/usr/lib/scsi/notch</i>, <i>/usr/lib/scsi/overview</i>, <i>/usr/lib/scsi/peripheral</i>, <i>/usr/lib/scsi/rigid</i>, <i>/usr/lib/scsi/save-changes</i>, <i>/usr/lib/scsi/save-file</i>, <i>/usr/lib/scsi/tworands</i>, <i>/usr/lib/scsi/verify</i> (Tcl/Tk subroutines used by scsi-config). <br/> <i>/dev/sd*</i> <br/> <i>/dev/sg*</i> <br/> <i>/dev/scd*</i> <br/> <i>/dev/st*</i> <br/> <i>/dev/nst*</i> <br/> <i>/dev/rmt*</i> <br/> <i>/dev/nrmt*</i></p>
 <h2>SEE ALSO</h2>
<p><b>scsiinfo</b>(8), <b>scsiformat</b>(8), <b>tk_scsiformat</b>(8), <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8), <b><a href="/docs/linux/man/4-sd/">sd</a></b>(4),</p>
<p><b>Draft proposed</b> <br/> <b>American National Standard</b> <br/> <b>for information systems</b></p>
<p><b>SMALL COMPUTER SYSTEM INTERFACE - 2</b> <br/> <b>(SCSI-2)</b></p>
<p><b>MARCH 9, 1990</b></p>
 <h2>AUTHORS</h2>
<p>Eric Youngdale. <br/> Michael Weller &lt;eowmob@exp-math.uni-essen.de&gt;, Versions 1.5 &amp; 1.7</p>
