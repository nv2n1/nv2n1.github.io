---
title: "perlcdio(3)"
name: "perlcdio"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perlcdio/"
description: "perlcdio – lower-level wrapper to libcdio, the CD Input and Control library"
---

<p>perlcdio – lower-level wrapper to libcdio, the CD Input and Control library</p> <h2>SYNOPSIS</h2>
<p>This is fairly straight-forward wrapper around the C library libcdio. Although this is perfectly usable on its own, it is expected that the Object-Oriented interface Device::Cdio is what most people will want to use.</p><p>There are various constants that are defined here.</p><h2>DESCRIPTION</h2>
<p>Encapsulation is done in two parts. The lower-level Perl interface is called perlcdio (this file) and is generated via SWIG.</p> <h2>CONSTANTS</h2> <h3>Driver ID's</h3>
<dl> 
<dt>DRIVER_UNKNOWN</dt> 
<dd>Use when you don't know what kind of driver and you don't care if it is an CD image driver or a real CD-ROM driver. See also DRIVER_DEVICE which doesn't include image drivers.</dd> 
<dt>DRIVER_AIX</dt> 
<dd>Driver for IBM's AIX.</dd> 
<dt>DRIVER_BSDI</dt> 
<dd>Driver for BSDI.</dd> 
<dt>DRIVER_FREEBSD</dt> 
<dd>Driver for Free BSD</dd> 
<dt>DRIVER_LINUX</dt> 
<dd>Driver for GNU/LINUX</dd> 
<dt>DRIVER_SOLARIS</dt> 
<dd>Driver for Solaris</dd> 
<dt>DRIVER_OSX</dt> 
<dd>Driver for Apple's OS X.</dd> 
<dt>DRIVER_WIN32</dt> 
<dd>Driver for Microsoft Windows</dd> 
<dt>DRIVER_CDRDAO</dt> 
<dd>Image Driver for cdrdao</dd> 
<dt>DRIVER_BINCUE</dt> 
<dd>Image driver for CDRWin BIN/CUE</dd> 
<dt>DRIVER_NRG</dt> 
<dd>Image driver for Nero NRG</dd> 
<dt>DRIVER_DEVICE</dt> 
<dd>Use when you don't know what kind of driver but the driver must be a real CD-ROM driver. See also DRIVER_UNKNOWN which includes image drivers.</dd>
</dl> <h3>Driver Return codes</h3>
<p>May driver operations return a status code.</p>
<dl> 
<dt>DRIVER_OP_SUCCESS</dt> 
<dd>Driver operation was successful</dd> 
<dt>DRIVER_OP_ERROR</dt> 
<dd>Driver operation had an error of some sort</dd> 
<dt>DRIVER_OP_UNSUPPORTED</dt> 
<dd>Operation is not supported for this driver. For example ejecting a CD from an image driver.</dd> 
<dt>DRIVER_OP_UNINIT</dt> 
<dd>Source is not initialized for this operation.</dd> 
<dt>DRIVER_OP_NOT_PERMITTED</dt> 
<dd>Operation is not permitted</dd> 
<dt>DRIVER_OP_BAD_PARAMETER</dt> 
<dd>An invalid parameter was passed to the routine</dd> 
<dt>DRIVER_OP_BAD_POINTER</dt> 
<dd>A pointer somehow got corrupted.</dd> 
<dt>DRIVER_OP_NO_DRIVER</dt> 
<dd>No driver has been set.</dd>
</dl> <h3>Device Capabilities</h3>
<p><i>Miscellaneous</i></p>
<dl> 
<dt>DRIVE_CAP_ERROR</dt> 
 
<dt>DRIVE_CAP_UNKNOWN</dt> 
 
<dt>DRIVE_CAP_MISC_CLOSE_TRAY</dt> 
 
<dt>DRIVE_CAP_MISC_EJECT</dt> 
 
<dt>DRIVE_CAP_MISC_LOCK</dt> 
 
<dt>DRIVE_CAP_MISC_SELECT_SPEED</dt> 
 
<dt>DRIVE_CAP_MISC_SELECT_DISC</dt> 
 
<dt>DRIVE_CAP_MISC_MULTI_SESSION</dt> 
 
<dt>DRIVE_CAP_MISC_MEDIA_CHANGED</dt> 
 
<dt>DRIVE_CAP_MISC_RESET</dt> 
 
<dt>DRIVE_CAP_MISC_FILE</dt> 

</dl>
<p><i>Read Capabilities</i></p>
<dl> 
<dt>DRIVE_CAP_READ_AUDIO</dt> 
 
<dt>DRIVE_CAP_READ_CD_DA</dt> 
 
<dt>DRIVE_CAP_READ_CD_G</dt> 
 
<dt>DRIVE_CAP_READ_CD_R</dt> 
 
<dt>DRIVE_CAP_READ_CD_RW</dt> 
 
<dt>DRIVE_CAP_READ_DVD_R</dt> 
 
<dt>DRIVE_CAP_READ_DVD_PR</dt> 
 
<dt>DRIVE_CAP_READ_DVD_RAM</dt> 
 
<dt>DRIVE_CAP_READ_DVD_ROM</dt> 
 
<dt>DRIVE_CAP_READ_DVD_RW</dt> 
 
<dt>DRIVE_CAP_READ_DVD_RPW</dt> 
 
<dt>DRIVE_CAP_READ_C2_ERRS</dt> 
 
<dt>DRIVE_CAP_READ_MODE2_FORM1</dt> 
 
<dt>DRIVE_CAP_READ_MODE2_FORM2</dt> 
 
<dt>DRIVE_CAP_READ_MCN</dt> 
 
<dt>DRIVE_CAP_READ_ISRC</dt> 

</dl> <h3>Writing masks</h3>
<dl> 
<dt>DRIVE_CAP_WRITE_CD_R</dt> 
 
<dt>DRIVE_CAP_WRITE_CD_RW</dt> 
 
<dt>DRIVE_CAP_WRITE_DVD_R</dt> 
 
<dt>DRIVE_CAP_WRITE_DVD_PR</dt> 
 
<dt>DRIVE_CAP_WRITE_DVD_RAM</dt> 
 
<dt>DRIVE_CAP_WRITE_DVD_RW</dt> 
 
<dt>DRIVE_CAP_WRITE_DVD_RPW</dt> 
 
<dt>DRIVE_CAP_WRITE_MT_RAINIER</dt> 
 
<dt>DRIVE_CAP_WRITE_BURN_PROOF</dt> 

</dl>
<p><i>Derived Capabilities</i></p>
<dl> 
<dt>DRIVE_CAP_WRITE_CD</dt> 
<dd>Has some sort of CD writer ability</dd> 
<dt>DRIVE_CAP_WRITE_DVD</dt> 
<dd>Has some sort of DVD writer ability</dd> 
<dt>DRIVE_CAP_WRITE</dt> 
<dd>Has some sort of writer ability</dd>
</dl> <h3>Filesystem type constants</h3>
<p>These constants are used in getting drive capabilities:</p>
<dl> 
<dt>FS_AUDIO</dt> 
<dd>audio only - not really a filesystem</dd> 
<dt>FS_HIGH_SIERRA</dt> 
<dd>High-Sierra Filesystem</dd> 
<dt>FS_ISO_9660</dt> 
<dd>ISO-9660 filesystem</dd> 
<dt>FS_INTERACTIVE</dt> 
 
<dt>FS_HFS</dt> 
<dd>file system used on the Macintosh system in MacOS 6 through MacOS 9 and deprecated in OSX</dd> 
<dt>FS_UFS</dt> 
<dd>Generic Unix file system derived from the Berkeley fast file system.</dd> 
<dt>FS_EXT2</dt> 
<dd>EXT2 was the GNU/Linux native filesystem for early kernels. Newer GNU/Linux OS's may use EXT3 which EXT2 with a journal.</dd> 
<dt>FS_ISO_HFS</dt> 
<dd>both HFS &amp; ISO-9660 filesystem</dd> 
<dt>FS_ISO_9660_INTERACTIVE</dt> 
<dd>both CD-RTOS and ISO filesystem</dd> 
<dt>FS_3DO</dt> 
<dd>The 3DO is, technically, a set of specifications created by the 3DO company. These specs are for making a 3DO Interactive Multiplayer which uses a CD-player. Panasonic in the early 90's was the first company to manufacture and market a 3DO player.</dd> 
<dt>FS_XISO</dt> 
<dd>Microsoft X-BOX CD</dd> 
<dt>FS_UDFX</dt> 
 
<dt>FS_UDF</dt> 
 
<dt>FS_ISO_UDF</dt> 
 
<dt>FS_ANAL_XA</dt> 
<dd>eXtended Architecture format</dd> 
<dt>FS_ANAL_MULTISESSION</dt> 
<dd>CD has multisesion</dd> 
<dt>FS_ANAL_PHOTO_CD</dt> 
<dd>Is a Kodak Photo CD</dd> 
<dt>FS_ANAL_HIDDEN_TRACK</dt> 
<dd>Hidden track at the beginning the CD</dd> 
<dt>FS_ANAL_CDTV</dt> 
 
<dt>FS_ANAL_BOOTABLE</dt> 
<dd>CD is bootable</dd> 
<dt>FS_ANAL_VIDEOCD</dt> 
<dd>VCD 1.1</dd> 
<dt>FS_ANAL_ROCKRIDGE</dt> 
<dd>Has Rock Ridge Extensions to ISO 9660</dd> 
<dt>FS_ANAL_JOLIET</dt> 
<dd>Microsoft Joliet extensions to ISO 9660</dd> 
<dt>FS_ANAL_SVCD</dt> 
<dd>Super VCD or Choiji Video CD</dd> 
<dt>FS_ANAL_CVD</dt> 
<dd>Choiji Video CD</dd> 
<dt>FS_ANAL_XISO</dt> 
<dd>XBOX CD determined by some analysis</dd> 
<dt>FS_MATCH_ALL</dt> 
<dd>bitmask which can be used to specify matching any sort of CD</dd>
</dl> <h3>Sector size constants</h3>
<dl> 
<dt>CD_FRAMESIZE</dt> 
 
<dt>CD_FRAMESIZE_RAW</dt> 
<dd>Size of a Philip Red book CD-DA block. It is also the maximum CD sector size possible: 2352 bytes.</dd> 
<dt>ISO_BLOCKSIZE</dt> 
<dd>Size of an ISO 9660 block. Also the size of the data portion in CD data reads: 2048 bytes.</dd> 
<dt>M2F2_SECTOR_SIZE</dt> 
<dd>Mode 2 Form 2 Data size: 2328 bytes.</dd> 
<dt>M2RAW_SECTOR_SIZE</dt> 
<dd>Mod1 Form 1 Data size: 2336 bytes.</dd>
</dl> <h3>Reading Modes</h3>
<dl> 
<dt>READ_MODE_AUDIO</dt> 
<dd>audio mode (CD-DA) read. Blocksize is a multiple of $perlcdio::CD_FRAMESIZE_RAW (2352) bytes.</dd> 
<dt>READ_MODE_M1F1</dt> 
<dd>Mode 1 Form 1 read. Blocksize is a multiple of $perlcdio::CD_FRAMESIZE (2048) bytes.</dd> 
<dt>READ_MODE_M1F2</dt> 
<dd>Mode 1 Form 2 read. Blocksize is a multiple of $perlcdio::M2RAW_SECTIOR_SIZE (2336) bytes.</dd> 
<dt>READ_MODE_M2F1</dt> 
<dd>Mode 2 Form 1 read. Blocksize is a multiple of $perlcdio::CD_FRAMESIZE (2048) bytes.</dd> 
<dt>READ_MODE_M2F2</dt> 
<dd>Mode 2 Form 1 read. Blocksize is a multiple of (2328) bytes.</dd>
</dl> <h3>Miscellaneous</h3>
<dl> 
<dt>VERSION_NUM</dt> 
<dd>libcdio version that is getting used</dd> 
<dt>INVALID_LBA</dt> 
<dd>Canonical value used for an invalid LBA.</dd> 
<dt>INVALID_LSN</dt> 
<dd>Canonical value used for an invalid LSN.</dd> 
<dt>INVALID_TRACK</dt> 
<dd>Canonical value used for an invalid track number. (Valid range is 0 to 99.)</dd> 
<dt>LEADOUT_TRACK</dt> 
<dd>Canonical value for the &quot;leadout&quot; or track just after the last track. So again this value is outside the range 0 to 99. The leadout track is often used to get the last LSN or LBA. The libcdio routines also allow the last actual track plus one as a synonym for the leadout track.</dd>
</dl> <h2>METHODS</h2> <h3>cdio_version</h3>
<pre>    perlcdio::cdio_version
</pre>
<p>Returns the libcdio version string Device::Cdio is currently linked with.</p> <h3>this</h3>
<p>This seems to be an artifact of SWIG.</p> <h2>SEE ALSO</h2>
<p>&lt;http://www.gnu.org/software/libcdio&gt; has documentation on libcdio including the a manual and the API via doxygen.</p> <h2>AUTHORS</h2>
<p>Rocky Bernstein &quot;&lt;rocky at cpan.org&gt;&quot;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006, 2008, 2011 Rocky Bernstein &lt;rocky@cpan.org&gt;</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
