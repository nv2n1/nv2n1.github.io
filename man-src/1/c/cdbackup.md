---
title: "cdbackup(1)"
name: "cdbackup"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cdbackup/"
description: "cdbackup – Streaming backup to CD-R(W)/DVR-R(W)"
---

<p>cdbackup – Streaming backup to CD-R(W)/DVR-R(W)</p> <h2>SYNOPSIS</h2>
<pre><code>cdbackup [-mvwCDRVX] [-d device] [-r scsi-dev] [-s speed]
[-i image] [-p num] [-l size] [-a label]
[-c command] [-E cdrecord] [-- cdrecord-options]</code></pre><h2>DESCRIPTION</h2>
<p>cdbackup is a utility to make streaming backups to CD-R(W)/DVD-R(W) disks. It's designed to work with any backup tool which writes the backup to stdout (like tar/cpio/afio).</p>
<p><i>NOTE:</i> this program REQUIRES that a recent version of <b><a href="/docs/linux/man/1-cdrecord/">cdrecord</a></b>(1) (or cdrecord-ProDVD for DVD support) is present in the PATH.</p>
<p>While you can perfectly append several sessions on CD-R(W) media, I didn't manage to make this work on DVD-R(W) media. To allow multiple, separate backups on these media, the concept of virtual images has been introduced. <br/> A virtual image is a plain file on your harddisk. You can append several backups to an image and after completing your backup session, the image is dumped to CDR/DVD media in one burning session. You can dump the same image multiple times too, if you want redundancy on the CDR/DVD media. <br/> Virtual image files are never deleted by cdbackup. After dumping an image, you have to delete it by your self.</p>
<p><i>WARNING!</i> When using this program under Linux, be sure not to use dump on a mounted filesystem. This has a high potential for creating corrupted backups. As of kernel version 2.4.19, this has not been fixed and it may not be fixed at all. You can read Linus statement about this at &lt;http://search.alphanet.ch/cgi-bin/search.cgi?max_results=10&amp;type=long&amp;msgid=Pine.LNX.4.21.0104270953280.2067-100000@penguin.transmeta.com&amp;domain=ml-linux-kernel&gt;</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>device</i></dt> 
<dd>The device name which is used for reading things like the TOC from a (partly written) media. <br/> (default: /dev/burner)  </dd> 
<dt><b>-r</b> <i>scsi-device</i></dt> 
<dd>The scsi device which is passed to <b><a href="/docs/linux/man/1-cdrecord/">cdrecord</a></b>(1) (via dev=<i>scsi-device</i>). Must be given as three, comma separated numbers: <i>scsibus</i>,<i>target</i>,<i>lun</i>. <br/> (default: none or the contents of the environment variable CDR_DEVICE)  </dd> 
<dt><b>-s</b> <i>speed</i></dt> 
<dd>The writing speed which is passed to <b><a href="/docs/linux/man/1-cdrecord/">cdrecord</a></b>(1) (via speed=<i>speed</i>). <br/> (default: 4 or the contents of the environment variable CDR_SPEED)  </dd> 
<dt><b>-p</b> <i>num</i></dt> 
<dd>The number of sectors (of 2048 byte) to use for padding (see <b><a href="/docs/linux/man/1-cdrecord/">cdrecord</a></b>(1) padsize). <br/> (default: 15)  </dd> 
<dt><b>-X</b></dt> 
<dd>Enables the use of CDROM XA2 mode in <b><a href="/docs/linux/man/1-cdrecord/">cdrecord</a></b>(1). By default CDROM mode 1 is used. The default is possibly causing problems during restore on certain kernel version/CDROM hardware combinations at the end of the last session on a media. Sony drives doesn't support CDROM XA 2 mode (see <b><a href="/docs/linux/man/1-cdrecord/">cdrecord</a></b>(1) -multi).  </dd> 
<dt><b>-R</b></dt> 
<dd>Enables DVD writing mode. Make sure that your <b><a href="/docs/linux/man/1-cdrecord/">cdrecord</a></b>(1) version is able to burn DVD media. <br/> Remember that you cannot write multiple sessions to DVD media. Either you stick with one backup per media or you have to use virtual images. <br/> In DVD mode the options -p and -X have no effect.  </dd> 
<dt><b>-E</b> <i>cdrecord</i></dt> 
<dd>Set an alternate cdrecord executeable. <br/> (default: &quot;cdrecord&quot;)  </dd> 
<dt><b>-i</b> <i>image</i></dt> 
<dd>Enables virtual image mode. The backup stream is written to the given image file. The file is created if it doesn't exist. It's mandatory to give an explicit media size with -l. Take care that the created virtual image isn't larger that the media size you want to dump it to later. You can add up to 96 backups to an virtual image. <br/> If the backup extends the specified media size and you have enabled multi-disk mode, additional image files are created (the filenames are derived from the initial image name by adding a dot and a decimal number). <br/> (default: none)  </dd> 
<dt><b>-w</b></dt> 
<dd>Dump the virtual image specified with -i to real media. Image dumps are written as single sessions always. If you have enabled multi-disk mode and additional images are found, you're prompted for media change, so that you can dump all images in turn. <br/> Virtual images (even when dumped to media) are not compatible with older cdbackup versions.  </dd> 
<dt><b>-l</b> <i>size</i></dt> 
<dd>For normal operation the media size is auto-detected from the cdrecord ATIP information. If this fails or for virtual image mode use this option to set the media size. This is used to calculate how much data can be stored on the media. <br/> By default the given value is taken as megabytes. You can append a single letter to the number to select: (k)ilobytes, (m)egabytes, (g)igabytes or (s)ectors (e.g. 170k, 4488m, 350000s). <br/> (default: auto-detect)  </dd> 
<dt><b>-C</b></dt> 
<dd>Disables creation of the datablock CRC checksum. There is no real reason to use this option, unless you can't efford the extra 0,2% media space that is used to store the checksum. <br/> Although the on-disk layout of checksummed backups is different, they are fully backwards compatible with older version of cdbackup, but obviously older versions can't check the backup integrity.  </dd> 
<dt><b>-a</b> <i>label</i></dt> 
<dd>A text label to identify the backup set. The first 32 characters of this string are save with the backup. <br/> (default: &quot;CDBackup Track&quot;)  </dd> 
<dt><b>-c</b> <i>command</i></dt> 
<dd>The command which is executed whenever cdbackup needs to request a new media in multi-disk mode. This command (or script) should prompt the user and return after the recording device is ready again. The command receives one argument, which is the device name passed with <b>-d</b>. This can be used to issue commands to the device like ejecting the media. <br/> (default: use internal diskchange prompt)  </dd> 
<dt><b>-m</b></dt> 
<dd>Enables multi-disk mode. When the current media is filled, a new media is requested (see option <b>-c</b>) and the backup is continued. Backups can only be continued to empty media, this means you cannot insert a partly filled media for continuation.  </dd> 
<dt><b>-v</b></dt> 
<dd>Enables verbose mode.  </dd> 
<dt><b>-D</b></dt> 
<dd>Enables DEBUG output (probably not useful for normal use).  </dd> 
<dt><b>-V</b></dt> 
<dd>Prints out version information and exits.  </dd> 
<dt><b>--</b> <i>cdrecord-options</i></dt> 
<dd>Pass following options to <b><a href="/docs/linux/man/1-cdrecord/">cdrecord</a></b>(1).</dd>
</dl> <h2>EXAMPLES</h2>
<p>To create a tar archive of /home and output it to a 700 MB CD-R(W) on /dev/scd0 (scsi device 2,0):</p>
<dl> 
 
<dd>tar cvf - /home | cdbackup -d /dev/scd0 -r 2,0 -l 700 -a &quot;Test Backup&quot;  </dd>
</dl>
<p>To create a tar archive of /usr and output it to a series (multi-disk mode) of 650 MB CD-R(W) on /dev/sr1 (scsi device 1,4,0) with writing speed 12 and verbose output:</p>
<dl> 
 
<dd>tar cf - /usr | cdbackup -d /dev/sr1 -r 1,4,0 -s 12 -m -v  </dd>
</dl>
<p>To create a backup on a virtual image:</p>
<dl> 
 
<dd>tar cf - /usr | cdbackup -i /tmp/vimage -l 4488m  </dd>
</dl>
<p>Add another backup to the same virtual image (with multi-disk mode):</p>
<dl> 
 
<dd>tar cf - /home | cdbackup -i /tmp/vimage -l 4488m  </dd>
</dl>
<p>Dump the virtual image to one (or several) DVD media on /dev/cdrom (scsi-ide device 0,0,0), enabling BURNFREE:</p>
<dl> 
 
<dd>cdbackup -i /tmp/vimage -w -R -d /dev/cdrom -r 0,0,0 -s 4 -m -- driveropts=burnfree</dd>
</dl> <h2>KNOWN PROBLEMS</h2>
<p>Certain combinations of CDROM drivers and kernel versions are causing a problem when restoring data. The restore process aborts with an read error close to the end of the session, while the data on the media is perfectly good.</p>
<p>All CDR sessions written in track-at-once mode (which is unavoidable for multisessions) end in at least two unreadable runout sectors (for additional information refer to the file README.copy from the cdrecord package). As the kernel does some readahead on the device, it stumbles over these unreadable sectors before reaching the actual end of data.</p>
<p>Some drivers are reporting to syslog but doesn't pass the error to the application, while others make the application fail. From user feedback, it seems that pure SCSI setups are mostly working fine, while ide-scsi setups are likely to fail.</p>
<p>The author isn't able to provide a full solution, but some hints which may help:</p>
<dl> 
<dt>1.</dt> 
<dd>Update to a recent kernel.</dd> 
<dt>2.</dt> 
<dd>Disable kernel readahead with option -R when restoring.</dd> 
<dt>3.</dt> 
<dd>Increase the padsize with option -p. Use values &gt;= 128.</dd> 
<dt>4.</dt> 
<dd>Use option -X if your writer supports this (Sony drives doesn't supports this mode).</dd>
</dl>
<p>Please contact the author if you can contribute additional information about the problem.</p> <h2>AUTHORS</h2>
<p>Stefan Huelswitt &lt;s.huelswitt@gmx.de&gt;</p> <h2>SEE ALSO</h2>
<p><b>cdrestore</b>(1), <b><a href="/docs/linux/man/1-cdrecord/">cdrecord</a></b>(1)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2000-2012 Craig Condit, Stefan Huelswitt.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>

<dl> 
<dt>1.</dt> 
<dd>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</dd> 
<dt>2.</dt> 
<dd>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.  </dd>
</dl>
<p>THIS SOFTWARE IS PROVIDED BY THE AUTHOR ``AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE REGENTS OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
