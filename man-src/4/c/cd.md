---
title: "cd(4)"
name: "cd"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cd/"
description: "cd – SCSI CD-ROM driver"
---

<p><code>cd</code> – SCSI CD-ROM driver</p> <h2>SYNOPSIS</h2>
<pre><code>device cd</code></pre><h2>DESCRIPTION</h2>
<p>The <code>cd</code> driver provides support for a SCSI CD-ROM (Compact Disc-Read Only Memory) drive. In an attempt to look like a regular disk, the <code>cd</code> driver synthesizes a partition table, with one partition covering the entire CD-ROM. It is possible to modify this partition table using disklabel(8), but it will only last until the CD-ROM is unmounted. In general the interfaces are similar to those described by ada(4) and da(4).</p>
<p>As the SCSI adapter is probed during boot, the SCSI bus is scanned for devices. Any devices found which answer as CDROM (type 5) or WORM (type 4) type devices will be `attached' to the <code>cd</code> driver. Prior to FreeBSD 2.1, the first device found will be attached as <code>cd0</code> the next, <code>cd1</code>, etc. Beginning in FreeBSD 2.1 it is possible to specify what cd unit a device should come on line as; refer to scsi(4) for details on kernel configuration.</p>
<p>The system utility disklabel(8) may be used to read the synthesized disk label structure, which will contain correct figures for the size of the CD-ROM should that information be required.</p> <h2>KERNEL CONFIGURATION</h2>
<p>Any number of CD-ROM devices may be attached to the system regardless of system configuration as all resources are dynamically allocated.</p> <h2>IOCTLS</h2>
<p>The following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls which apply to SCSI CD-ROM drives are defined in the header files <code>&lt;sys/cdio.h&gt;</code> and <code>&lt;sys/disklabel.h&gt;</code>.</p>
<dl> 
<dt><code>CDIOCPLAYTRACKS</code></dt> 
<dd>(<code>struct ioc_play_track</code>) Start audio playback given a track address and length. The structure is defined as follows: <pre>struct ioc_play_track
{
	u_char	start_track;
	u_char	start_index;
	u_char	end_track;
	u_char	end_index;
};</pre> </dd> 
<dt><code>CDIOCPLAYBLOCKS</code></dt> 
<dd>(<code>struct ioc_play_blocks</code>) Start audio playback given a block address and length. The structure is defined as follows: <pre>struct ioc_play_blocks
{
	int	blk;
	int	len;
};</pre> </dd> 
<dt><code>CDIOCPLAYMSF</code></dt> 
<dd>(<code>struct ioc_play_msf</code>) Start audio playback given a `minutes-seconds-frames' address and length. The structure is defined as follows: <pre>struct ioc_play_msf
{
	u_char	start_m;
	u_char	start_s;
	u_char	start_f;
	u_char	end_m;
	u_char	end_s;
	u_char	end_f;
};</pre> </dd> 
<dt><code>CDIOCREADSUBCHANNEL</code></dt> 
<dd>(<code>struct ioc_read_subchannel</code>) Read information from the subchannel at the location specified by this structure: <pre>struct ioc_read_subchannel {
	u_char address_format;
#define CD_LBA_FORMAT	1
#define CD_MSF_FORMAT	2
	u_char data_format;
#define CD_SUBQ_DATA		0
#define CD_CURRENT_POSITION	1
#define CD_MEDIA_CATALOG	2
#define CD_TRACK_INFO		3
	u_char track;
	int	data_len;
	struct  cd_sub_channel_info *data;
};</pre> </dd> 
<dt><code>CDIOREADTOCHEADER</code></dt> 
<dd>(<code>struct ioc_toc_header</code>) Return summary information about the table of contents for the mounted CD-ROM. The information is returned into the following structure: <pre>struct ioc_toc_header {
	u_short len;
	u_char  starting_track;
	u_char  ending_track;
};</pre> </dd> 
<dt><code>CDIOREADTOCENTRYS</code></dt> 
<dd>(<code>struct ioc_read_toc_entry</code>) Return information from the table of contents entries mentioned. (Yes, this command name is misspelled.) The argument structure is defined as follows: <pre>struct ioc_read_toc_entry {
	u_char	address_format;
	u_char	starting_track;
	u_short	data_len;
	struct  cd_toc_entry *data;
};</pre> The requested data is written into an area of size <code>data_len</code> and pointed to by <code>data</code>.</dd> 
<dt><code>CDIOCSETPATCH</code></dt> 
<dd>(<code>struct ioc_patch</code>) Attach various audio channels to various output channels. The argument structure is defined thusly: <pre>struct ioc_patch {
	u_char	patch[4];
	/* one for each channel */
};</pre> </dd> 
<dt><code>CDIOCGETVOL</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>CDIOCSETVOL</code></dt> 
<dd>(<code>struct ioc_vol</code>) Get (set) information about the volume settings of the output channels. The argument structure is as follows: <pre>struct	ioc_vol
{
	u_char	vol[4];
	/* one for each channel */
};</pre> </dd> 
<dt><code>CDIOCSETMONO</code></dt> 
<dd>Patch all output channels to all source channels.</dd> 
<dt><code>CDIOCSETSTEREO</code></dt> 
<dd>Patch left source channel to the left output channel and the right source channel to the right output channel.</dd> 
<dt><code>CDIOCSETMUTE</code></dt> 
<dd>Mute output without changing the volume settings.</dd> 
<dt><code>CDIOCSETLEFT</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>CDIOCSETRIGHT</code></dt> 
<dd>Attach both output channels to the left (right) source channel.</dd> 
<dt><code>CDIOCSETDEBUG</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>CDIOCCLRDEBUG</code></dt> 
<dd>Turn on (off) debugging for the appropriate device.</dd> 
<dt><code>CDIOCPAUSE</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>CDIOCRESUME</code></dt> 
<dd>Pause (resume) audio play, without resetting the location of the read-head.</dd> 
<dt><code>CDIOCRESET</code></dt> 
<dd>Reset the drive.</dd> 
<dt><code>CDIOCSTART</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>CDIOCSTOP</code></dt> 
<dd>Tell the drive to spin-up (-down) the CD-ROM.</dd> 
<dt><code>CDIOCALLOW</code></dt> <dd style="width: auto;"> </dd> 
<dt><code>CDIOCPREVENT</code></dt> 
<dd>Tell the drive to allow (prevent) manual ejection of the CD-ROM disc. Not all drives support this feature.</dd> 
<dt><code>CDIOCEJECT</code></dt> 
<dd>Eject the CD-ROM.</dd> 
<dt><code>CDIOCCLOSE</code></dt> 
<dd>Tell the drive to close its door and load the media. Not all drives support this feature.</dd>
</dl> <h2>NOTES</h2>
<p>When a CD-ROM is changed in a drive controlled by the <code>cd</code> driver, then the act of changing the media will invalidate the disklabel and information held within the kernel. To stop corruption, all accesses to the device will be discarded until there are no more open file descriptors referencing the device. During this period, all new open attempts will be rejected. When no more open file descriptors reference the device, the first next open will load a new set of parameters (including disklabel) for the drive.</p>
<p>The audio code in the <code>cd</code> driver only support SCSI-2 standard audio commands. As many CD-ROM manufacturers have not followed the standard, there are many CD-ROM drives for which audio will not work. Some work is planned to support some of the more common `broken' CD-ROM drives; however, this is not yet under way.</p> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt>kern.cam.cd.retry_count</dt> 
<dd> <p>This variable determines how many times the <code>cd</code> driver will retry a READ or WRITE command. This does not affect the number of retries used during probe time or for the <code>cd</code> driver dump routine. This value currently defaults to 4.</p> </dd> 
<dt>kern.cam.cd.%d.minimum_cmd_size</dt> 
<dd> <p>The <code>cd</code> driver attempts to automatically determine whether the drive it is talking to supports 6 byte or 10 byte MODE SENSE/MODE SELECT operations. Many SCSI drives only support 6 byte commands, and ATAPI drives only support 10 byte commands. The <code>cd</code> driver first attempts to determine whether the protocol in use typically supports 6 byte commands by issuing a CAM Path Inquiry CCB. It will then default to 6 byte or 10 byte commands as appropriate. After that, the <code>cd</code> driver defaults to using 6 byte commands (assuming the protocol the drive speaks claims to support 6 byte commands), until one fails with a SCSI ILLEGAL REQUEST error. Then it tries the 10 byte version of the command to see if that works instead. Users can change the default via per-drive sysctl variables and loader tunables. Where “%d” is the unit number of the drive in question. Valid minimum command sizes are 6 and 10. Any value above 6 will be rounded to 10, and any value below 6 will be rounded to 6.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/dev/cd[0-9][a-h]</dt> 
<dd>raw mode CD-ROM devices</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>cam(4), da(4), disklabel(8), cd(9)</p> <h2>HISTORY</h2>
<p>This <code>cd</code> driver is based upon the <code>cd</code> driver written by Julian Elischer, which appeared in 386BSD-0.1. The CAM version of the <code>cd</code> driver was written by Kenneth Merry and first appeared in FreeBSD 3.0.</p> <h2>BUGS</h2>
<p>The names of the structures used for the third argument to <code>ioctl</code>() were poorly chosen, and a number of spelling errors have survived in the names of the <code>ioctl</code>() commands.</p>
