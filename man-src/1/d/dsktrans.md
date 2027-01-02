---
title: "dsktrans(1)"
name: "dsktrans"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dsktrans/"
description: "dsktrans – Copy from one floppy or image file to another"
---

<p>dsktrans – Copy from one floppy or image file to another</p> <h2>SYNOPSIS</h2>
<pre><code>dsktrans [-itype TYPE] [-otype TYPE] [-iside SIDE] [-oside SIDE] [-icomp COMP] [-ocomp COMP] [-idstep] [-odstep] [-retry COUNT] [-format FMT] [-first CYLINDER] [-last CYLINDER] [-comment TEXT] [-comment @FILE] [-md3] [-logical] [-apricot] [-pcdos] [-noformat] INPUT-IMAGE OUTPUT-IMAGE</code></pre><h2>DESCRIPTION</h2>
<p>Dsktrans copies floppy discs or disc images, optionally converting the image file type. This simulates the process of copying a floppy disc (read a track, write a track). It requires that the disc or image file has a straightforward geometry where all the tracks are have the same layout of sectors. Interleave is not preserved. See also <i>dskconv(1)</i> for a conversion that can transform one disc image file format to another and does not require a regular geometry; and <i>dskdump(1)</i> for a slower but more accurate copy which may preserve more of these details.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-itype TYPE</b></dt> 
<dd>Determines which driver is to be used to read from the source disc. Some examples are:</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd>Select according to the disc image file. This is the default.</dd> 
<dt><b>dsk</b></dt> 
<dd>Use the DSK (CPCEmu format) image driver.</dd> 
<dt><b>edsk</b></dt> 
<dd>Use the extended version of the DSK format.</dd> 
<dt><b>floppy</b></dt> 
<dd>Use the floppy driver.</dd> 
<dt><b>ntwdm</b></dt> 
<dd>(Under Windows 2000 and later) Use Simon Owen's FDRAWCMD floppy driver.</dd> 
<dt><b>myz80</b></dt> 
<dd>Use the hard disk (MYZ80 format) image driver. (This format cannot be autodetected.)</dd> 
<dt><b>cfi</b></dt> 
<dd>Use the CFI (DOS fdcopy format) image driver. (This format cannot be autodetected.)</dd> 
<dt><b>apridisk</b></dt> 
<dd>Use the ApriDisk image driver (from the utility of the same name). (This format cannot be autodetected.)</dd> 
<dt><b>raw</b></dt> 
<dd>Use the raw driver.</dd> 
<dt><b>logical</b></dt> 
<dd>Similar to the raw driver, but the resulting disc image contains tracks laid out in logical filesystem order. Mainly used for imaging discs in formats (such as ADFS) where the mapping of tracks to cylinders/heads does not match the way it's done on the PC.</dd> 
<dt><b>qm</b></dt> 
<dd>Sydex's CopyQM format</dd> 
<dt><b>tele</b></dt> 
<dd>Sydex's Teledisk format</dd>
</dl> 
<dl> 
<dt><b>-otype TYPE</b></dt> 
<dd>Determines which driver is to be used to write to the destination disc. The drivers are as for -itype.  </dd> 
<dt><b>-icomp COMP</b></dt> 
<dd>Select the compression method used on the source disc image file (has no effect when reading a floppy disc).</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd>Detect from the first few bytes of the file. This is the default.</dd> 
<dt><b>sq</b></dt> 
<dd>Huffman coded (SQ / USQ).</dd> 
<dt><b>gz</b></dt> 
<dd>Gzipped (gzip / gunzip).</dd> 
<dt><b>bz2</b></dt> 
<dd>Burrows-Wheeler compressed (bzip2 / bunzip2).</dd>
</dl> 
<dl> 
<dt><b>-ocomp COMP</b></dt> 
<dd>Select the compression to be used on output. Compression methods are as for -icomp, except that bz2 cannot be used.  </dd> 
<dt><b>-iside SIDE</b></dt> 
<dd>Determines which side (0 or 1) of the source disc is to be read from.  </dd> 
<dt><b>-oside SIDE</b></dt> 
<dd>Determines which side (0 or 1) of the destination disc is to be written to.  </dd> 
<dt><b>-idstep</b></dt> 
<dd>Double-step the source drive (used to read 360k discs in 1.2Mb drives). Only supported by the Linux floppy driver.  </dd> 
<dt><b>-odstep</b></dt> 
<dd>Double-step the destination drive (used to write 360k discs in 1.2Mb drives). Only supported by the Linux floppy driver.  </dd> 
<dt><b>-retry COUNT</b></dt> 
<dd>Set the number of times to attempt a read/write/format in case of error.  </dd> 
<dt><b>-format FMT</b></dt> 
<dd>Do not autodetect the disc format; use the named format.  </dd> 
<dt><b>-first CYL</b></dt> 
<dd>Start copying at the specified cylinder. Cylinders prior to this will not be formatted or written.  </dd> 
<dt><b>-last CYL</b></dt> 
<dd>Copy up to and including the specified cylinder.  </dd> 
<dt><b>-comment TEXT</b></dt> 
<dd>Set the comment field in the disc image to the specified text (if supported by the image file format).  </dd> 
<dt><b>-comment @FILE</b></dt> 
<dd>Set the comment field in the disc image to the contents of the specified disc file (if supported by the image file format). If the filename is &quot;-&quot; (i.e. <b>-comment @-</b> ) then you will be asked to type the comment, terminated with a &quot;.&quot; on a line by itself.  </dd> 
<dt><b>-odstep</b></dt> 
<dd>Double-step the destination drive (used to write 360k discs in 1.2Mb drives). Only supported by the Linux floppy driver.  </dd> 
<dt><b>-md3</b></dt> 
<dd>Defeat MicroDesign 3 copy protection. Note that this does not make <i>dsktrans</i> a circumvention device, since the authors of MicroDesign have placed it in the public domain and given permission for the copy-protection to be reverse engineered; I posted their original press release to USENET as &lt;1008359853.26849.0.nnrp-13.c2de7091@news.demon.co.uk&gt;.  </dd> 
<dt><b>-pcdos</b></dt> 
<dd>Convert the first sector from an Apricot superblock to a PC-DOS superblock. This allows Apricot-format discs to be imaged as files (with the output image type as raw) and then loopback-mounted under Linux.  </dd> 
<dt><b>-apricot</b></dt> 
<dd>Reverse -pcdos, and convert the first sector from a PC-DOS superblock to an Apricot superblock. <i>Note that this is the opposite of what this option did in LibDsk 1.1.9 and earlier.</i>  </dd> 
<dt><b>-logical</b></dt> 
<dd>Rearrange the tracks in the logical order. This option has been superseded; instead you should use -otype logical to output to a logically-sectored raw image.  </dd> 
<dt><b>-noformat</b></dt> 
<dd>Don't format the target disc/image - assume it's in the correct format already.</dd>
</dl> <h2>SEE ALSO</h2>
<p>dskconv(1), dskdump(1)</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
<p>Darren Salt wrote the man pages.</p>
