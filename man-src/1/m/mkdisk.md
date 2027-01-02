---
title: "mkdisk(1)"
name: "mkdisk"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkdisk/"
description: "mkdisk – make a blank emulated floppy or hard disk for xtrs, or add/remove an emulated write-protect tab"
---

<p><b> </b></p> <h2>Name</h2>
<p><b>mkdisk</b> - make a blank emulated floppy or hard disk for <i>xtrs</i>, or add/remove an emulated write-protect tab</p> <h2>Synopsis</h2>
<table> <tr> <td><code>mkdisk</code></td> <td><b>-1</b> [<b>-f</b>] <i>filename</i></td> </tr>
</table><table> <tr> <td><code>mkdisk</code></td> <td>[<b>-3</b>] [<b>-f</b>] <i>filename</i></td> </tr>
</table><table> <tr> <td><code>mkdisk</code></td> <td><b>-k</b> [<b>-s</b> <i>sides</i>] [<b>-d</b> <i>density</i>] [<b>-8</b>] [<b>-i</b>] [<b>-f</b>] <i>filename</i></td> </tr>
</table><table> <tr> <td><code>mkdisk</code></td> <td><b>-h</b> [<b>-c</b> <i>cyl</i>] [<b>-s</b> <i>sec</i>] [<b>-g</b> <i>gran</i>] [<b>-d</b> <i>dcyl</i>] [<b>-S</b>] [<b>-f</b>] <i>filename</i></td> </tr>
</table><table> <tr> <td><code>mkdisk</code></td> <td>{<b>-p</b>|<b>-u</b>} {<b>-1</b>|<b>-3</b>|<b>-k</b>|<b>-h</b>} <i>filename</i></td> </tr>
</table><h2>Description</h2>
<p>The <b>mkdisk</b> program is part of the <i>xtrs</i> package. It has two distinct functions:</p>
<ul> <li>It can make a blank (unformatted) emulated floppy or hard drive in a file.</li> <li>With the <b>-p</b> or <b>-u</b> flag, it can turn the write-protect flag on or off for an existing emulated floppy or hard drive file. See <b>xtrs</b>(1) for background information.</li>
</ul>
<p>The conventional file extensions are <i>.dsk</i> for emulated floppies and <i>.hdv</i> for “HDV” emulated hard drives, but <b>mkdisk</b> does not enforce this convention; you can use any filename. Other extensions sometimes used for emulated floppies are <i>.jv1</i>, <i>.jv3</i>, <i>.8in</i>, and <i>.dmk</i>.</p>
<p>By default, when creating disk image files, and if the system's underlying <b><a href="/docs/linux/man/3-fopen/">fopen</a></b>(3) library function supports this ISO C11 feature, <b>mkdisk</b> refuses to overwrite an existing file called <i>filename</i>. The <b>-f</b> (“force”) option overrides this default, “clobbering” <i>filename</i>.</p> <h3>Making Emulated Floppies</h3>
<p>With the <b>-1</b> flag, <b>mkdisk</b> makes an unformatted emulated floppy of type JV1. Besides <b>-f</b>, no additional flags are accepted.</p>
<p>With the <b>-3</b> flag (which is the default and should normally be used), <b>mkdisk</b> makes an unformatted emulated floppy of type JV3. Besides <b>-f</b>, no additional flags are accepted.</p>
<p>With the <b>-k</b> flag, <b>mkdisk</b> makes an unformatted emulated floppy of type DMK. With <b>-k</b>, the optional flags <b>-s</b>, <b>-d</b>, <b>-8</b>, and <b>-i</b> can be used to give the emulated floppy special properties. Specifying <b>-s1</b> limits the floppy to one side; with <b>-s2</b> (the default), the floppy can be formatted as either one- or two-sided. Specifying <b>-d1</b> limits the floppy to single-density; with <b>-d2</b> (the default), the floppy can be formatted in either single- or double-density. Specifying <b>-8</b> allows the floppy to be formatted in an emulated 8&quot; drive; by default it will work properly only in an emulated 5¼&quot; drive. Setting <b>-s1</b> or <b>-d1</b> saves space after the floppy is formatted; setting <b>-8</b> consumes additional space. Specifying <b>-i</b> activates a peculiar feature in some TRS-80 emulators that causes each formatted sector to appear to be both single- and double-density.</p> <h3>Making Emulated Hard Drives</h3>
<p>With the <b>-h</b> flag, <b>mkdisk</b> makes an unformatted emulated hard drive with <i>cyl</i> cylinders, <i>sec</i> sectors, and <i>gran</i> granules (<i>LDOS</i> allocation units) per cylinder. The hard drive will have cylinder number <i>dcyl</i> marked for use as its directory.</p>
<p>You will usually want to use the default values for all these parameters. The default is 202 cylinders, 256 sectors per cylinder (that is, 8 heads and 32 sectors per track), and 8 granules per cylinder. This is the largest hard drive that can be used by all <i>LDOS</i>/<i>LS-DOS</i> operating systems without partitioning the drive or patching the <i>FORMAT</i> command. The details on what nondefault values are possible vary, depending on which of <i>xtrs</i>'s two hard drive emulations you are using and which other emulators you want to be compatible with, and it is probably best not to delve into these complexities, but read on if you really want to.</p>
<p>For <i>cyl</i>, the number of cylinders on the drive, the default value is 202, the minimum is 3, and the maximum that can be represented in the HDV file's header is 256. You can use 203 cylinders with <i>LDOS</i> and <i>LS-DOS</i> if you format the drive with Model 4 <i>LS-DOS</i>; a minor bug in Model I/III <i>FORMAT/CMD</i> prevents more than 202 cylinders from being formatted, but the system can use 203 thereafter. 203 cylinders is the absolute maximum for <i>LDOS</i>/<i>LS-DOS</i> drivers that do not support partitioning, including the emulator-specific drivers supplied with <i>xtrs</i> (<i>XTRSHARD/DCT</i>), with Matthew Reed's emulator (<i>HARD/CMD</i>), and with David Keil's emulator (<i>EHARD/DCT</i>).</p>
<p>In <i>xtrs</i> 4.1 and later, and in David Keil's emulator version 6.0 and later, a true emulation of Radio Shack's WD1010-based hard disk controller is also available, which works with the native drivers for the original hardware, such as <i>RSHARD</i>x<i>/DCT</i> and the hard disk drivers for <i>NEWDOS</i> and <i>CP/M</i>. In <i>xtrs</i>, the WD1010 emulation ignores the maximum number of cylinders specified in the HDV file's header and allows the driver to format up to 65536 cylinders. This may be useful if your drivers support partitioning (but why would anyone want to partition an emulated hard drive instead of just making two smaller ones?), or if your operating system supports more than 203 cylinders per partition. Note that although <i>RSHARD</i>x<i>/DCT</i> allows up to 406 cylinders per partition, if you use more than 203, the maximum number of sectors per cylinder is limited to 128, so you gain nothing; the maximum size of a partition is still the same.</p>
<p>For <i>sec</i>, the number of sectors per cylinder, the default value is 256, the maximum is 256, and the minimum is 4. There are some restrictions on the values that will work. For the greatest portability, choose a value that is divisible by 32. With <i>xtrs</i>'s <i>XTRSHARD/DCT</i> and David Keil's <i>EHARD/DCT</i>, any value is allowed that can be evenly divided into granules; see the next paragraph. With Matthew Reed's <i>HARD/CMD</i>, if <i>sec</i> is greater than 32, it must be divisible by 32. With the emulation of a real WD1010 in newer versions of <i>xtrs</i> (and probably David Keil's emulator too), <i>sec</i> must always be divisible by 32, because we always emulate a drive with 32 sectors per track and from 1 to 8 heads (tracks per cylinder). The <i>RSHARD</i>x<i>/DCT</i> driver assumes that there are always 32 sectors per track.</p>
<p>For <i>gran</i>, the default value is 8, the maximum is 8, and the minimum is 1. In addition, it is necessary that <i>sec</i> be evenly divisible by <i>gran</i>, and that <i>sec</i>÷<i>gran</i> be less than or equal to 32. This value is used only with the emulator-specific drivers listed above; it is ignored when <i>xtrs</i> is using native hardware drivers such as <i>RSHARD</i>x<i>/DCT</i>.</p>
<p>The maximum size of a hard drive image is controlled by <i>cyl</i> and <i>sec</i>: it can be at most <i>cyl</i>×<i>sec</i> 256-byte sectors. The image file starts out small and grows as you write to more cylinders. The allocation efficiency is controlled by the granule size: <i>LDOS</i> allocates file space in granules. Therefore (1) <i>gran</i> should always be set as large as possible and (2) reducing <i>sec</i>, thereby making the granules smaller, reduces space wasted due to fragmentation but limits the maximum size of the drive.</p>
<p>Seeing that the maximum unpartitioned drive size is less than 13 MiB and that the maximum granule size is only 8 kiB, wasted space should not be much of a concern for most <i>xtrs</i> users. Therefore the default parameters have been chosen to give you the largest drive possible without partitioning.</p> <h3>Embedding the file name in a hard disk image</h3>
<p>Matthew Reed's hard drive image file format contains an eight-character field for storing the filename of the hard drive image itself. <b>mkdisk</b> simply uses the given <i>filename</i> as this within-image filename. This works best if <i>filename</i> specifies a short file name in the current working directory. Since modern operating systems permit filenames much longer than eight characters, historically versions of <b>mkdisk</b> would deliberately “spill” the remaining characters of <i>filename</i> into the reserved structure field following the filename (see <b>Technical data</b>, below).</p>
<p>There were two problems with the foregoing approach:</p>
<ul> <li>Modern versions of the standard C library such as <b>glibc</b> will detect the overflow of the destination buffer, emit a lengthy, technical, frightening diagnostic, and abort the program immediately. <b>mkdisk</b> itself offered no explanation.</li> <li><b>mkdisk</b> also did not do any checking to see if the filename string copy might overflow the <i>subsequent</i> buffer, the reserved area.</li>
</ul>
<p>Now, <b>mkdisk</b> by default writes a truncated (if necessary) copy of <i>filename</i> to the hard disk image file header; a warning diagnostic is emitted in that event.</p>
<p>With the <b>-S</b> option, <b>mkdisk</b> simulates the old behavior, up to the end of the reserved area. In this “spill mode”, a warning diagnostic is emitted if spillage occurs, and the program aborts with an error if the filename is too long to fit in the filename and reserved fields combined.</p>
<p>For maximum portability of your hard drive images, use only ASCII-encoded eight-character filenames in the current working directory. Omit control characters in the range \x00-\x1f and \x7f. These are not “8.3” file names; the “.” character, if used, counts toward the eight-character limit.</p> <h3>Write Protection</h3>
<p>With the <b>-p</b> flag, <b>mkdisk</b> turns on write protection for an existing emulated floppy or hard drive. It turns off all Unix write permission bits on the file, and (except for JV1 floppies) also sets a write-protected flag inside the file.</p>
<p>With the <b>-u</b> flag, <b>mkdisk</b> turns off write protection for an existing emulated floppy or hard drive. It turns on Unix write permissions to the file, masked by your current umask and the file's current read permissions. It also clears a write-protected flag inside the file (except on JV1 floppies, which don't have such a flag).</p>
<p><b>mkdisk</b> currently does not have code to auto-recognize file formats, so the <b>-p</b> or <b>-u</b> flag must be accompanied by either <b>-1</b> (JV1), <b>-3</b> (JV3), <b>-k</b> (DMK), or <b>-h</b> (hard disk) to identify the file format. There is also no checking for the correct file format, so if you give the wrong flag, the wrong byte inside your file will be changed.</p> <h3>Technical data</h3>
<p>The JV1 format is just an array of 256-byte sectors, in the order (track 0 sector 0, track 0 sector 1, ... track 0 sector 9, track 1 sector 0, ...). It can represent only single-sided, single-density floppies. The directory is assumed to be track 17.</p>
<p>The original JV3 format is documented in the printed manual for Jeff Vavasour's commercial Model III/4 emulator. The <i>xtrs</i> implementation includes some extensions.</p>
<p>Full documentation for both JV1 and JV3 can be found in <a href="http://www.tim-mann.org/trs80/dskspec.html"><i>Common File Formats for Emulated TRS-80 Floppy Disks</i></a> at Tim Mann's TRS-80 site. A copy of this HTML file is also included in the <i>xtrs</i> distribution.</p>
<p>The DMK format was documented in a file on David Keil's web site, now available via <a href="https://web.archive.org/web/20010128070200/http://discover-net.net/~dmkeil/trsdoc.htm#Technical">the Internet Archive</a>; this file is also included with his emulator. Some points are worth bearing in mind, particularly if you're attempting to work with copy-protected TRS-80 disks:</p>
<ul> <li>If neither the single-density nor the ignore-density option is set and single-density data is recorded, each single density byte is written twice (i.e., the four bytes 12345678 would be written as 1212343456567878). This ensures that when single- and double-density sectors are mixed, each type occupies the correct relative amount of space in the track.</li> <li>Bit 15 of an IDAM offset is 1 if the sector is double-density, 0 if single-density. Bit 14 is reserved; it currently must be 0. The actual offset is in bits 13-0. These offsets are relative to the start of the track header, they must be in ascending order (I hope!!), and an offset of 0 or 0xffff terminates the list.</li>
</ul>
<p>An HDV (hard disk) image has the following format. This information is based on email from Matthew Reed. There is an initial 256-byte header block, followed by an array of sectors. The geometry of the drive is defined in the header block, which looks like this (from <i>reed.h</i>):</p>

<pre>/* Matthew Reed's hard drive format.  Thanks to Matthew for providing
   documentation.  The comments below are copied from his mail
   messages, with some additions. */
/* $Id: reed.h,v 1.2 2008/06/26 04:39:56 mann Exp $ */</pre>
<pre>typedef struct {
    Uchar id1;         /* 0: Identifier #1: 56H */
    Uchar id2;         /* 1: Identifier #2: CBH */
    Uchar ver;         /* 2: Version of format: 10H = version 1.0 */
    Uchar cksum;       /* 3: Simple checksum:
                             To calculate, add together bytes 0 to 31
                             of header (excepting byte 3), then XOR
                             result with 4CH */
    Uchar blks;        /* 4: Number of 256 byte blocks in header:
                             should be 1 */
    Uchar mb4;         /* 5: Not used, but HDFORMAT sets to 4 */
    Uchar media;       /* 6: Media type: 0 for hard disk */
    Uchar flag1;       /* 7: Flags #1:
                             bit 7: Write protected: 0 for no, 1 for
                                    yes [xtrshard/dct ignores for now]
                             bit 6: Must be 0
                             bit 5 - 0: reserved */
    Uchar flag2;       /* 8: Flags #2: reserved */
    Uchar flag3;       /* 9: Flags #3: reserved */
    Uchar crtr;        /* 10: Created by:
                              14H = HDFORMAT
                              42H = xtrs mkdisk
                              80H = Cervasio xtrshard port to Vavasour
                                    M4 emulator */
    Uchar dfmt;        /* 11: Disk format: 0 = LDOS/LS-DOS */
    Uchar mm;          /* 12: Creation month: mm */
    Uchar dd;          /* 13: Creation day: dd */
    Uchar yy;          /* 14: Creation year: yy (offset from 1900) */
    Uchar res1[12];    /* 15 - 26: reserved */
    Uchar dparm;       /* 27: Disk parameters:
                              (unused with hard drives)
                              bit 7: Density: 0 = double, 1 = single
                              bit 6: Sides: 0 = one side, 1 = 2 sides
                              bit 5: First sector: 0 if sector 0,
                                     1 if sector 1
                              bit 4: DAM convention: 0 if normal
                                     (LDOS), 1 if reversed (TRSDOS 1.3)
                              bit 3 - 0: reserved */
    Uchar cyl;         /* 28: Number of cylinders per disk */
    Uchar sec;         /* 29: Number of sectors per track (floppy);
                              cyl (hard) */
    Uchar gran;        /* 30: Number of granules per track (floppy);
                              gran (hard) */
    Uchar dcyl;        /* 31: Directory cylinder [mkdisk sets to 1;
                              xtrs ignores] */
    char label[32];    /* 32: Volume label: 31 bytes terminated by 0 */
    char filename[8];  /* 64 - 71: 8 characters of filename (without
                                   extension) [Cervasio addition.  xtrs
                                   actually doesn't limit this to 8
                                   chars or strip the extension] */
    Uchar res2[184];   /* 72 - 255: reserved */
} ReedHardHeader;
</pre> <h2>Authors</h2>
<p><b>mkdisk</b> was written by Timothy Mann (see <a href="http://tim-mann.org/">http://tim-mann.org/</a>).</p>
<p>The floppy file formats here called JV1 and JV3 were developed by Jeff Vavasour for his <i>MS-DOS</i>-based Model I and Model III/4 emulators (respectively). They have become a de facto standard in the TRS-80 emulation community, and much TRS-80 software is available on the Internet in <i>.dsk</i> format. Thanks to Jeff for designing and documenting the formats.</p>
<p>The format here called DMK was developed by David Keil for his <i>MS-DOS</i>-based Model 4 emulator. This format has the advantage that it can represent essentially everything the original TRS-80 floppy disk controllers can write, including all forms of copy protected disk. Thanks to David for designing and documenting this format.</p>
<p>The hard drive format was developed by Matthew Reed for his <i>MS-DOS</i>-based Model I/III and Model 4 emulators. I have duplicated his format to allow users to exchange HDV hard drive images between <i>xtrs</i> and Matthew's emulators. Thanks to Matthew for designing the format and providing documentation.</p> <h2>See also</h2>
<p><b>xtrs</b>(1)</p>
<p><a href="http://www.tim-mann.org/trs80/dskspec.html"><i>Common File Formats for Emulated TRS-80 Floppy Disks</i></a> by Tim Mann; a copy may be locally available with your <i>xtrs</i> installation at <i>/usr/share/doc/xtrs/dskspec.html</i>.</p>
