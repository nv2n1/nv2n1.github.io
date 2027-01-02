---
title: "superformat(1)"
name: "superformat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-superformat/"
description: "superformat – format floppies"
---

<p>superformat - format floppies</p>

 <h2>Note</h2>
<p>This manpage has been automatically generated from fdutils's texinfo documentation. However, this process is only approximative, and some items, such as cross-references, footnotes and indices are lost in this translation process. Indeed, these items have no appropriate representation in the manpage format. Moreover, only the items specific to each command have been translated, and the general information about fdutils has been dropped in the manpage version. Thus I strongly advise you to use the original texinfo doc.</p>
<dl> 
<dt>*   </dt> 
<dd>To generate a printable copy from the texinfo doc, run the following commands:  <pre>
    ./configure; make dvi; dvips fdutils.dvi</pre>  </dd> 
<dt>*   </dt> 
<dd>To generate a HTML copy, run:  <pre>
    ./configure; make html</pre> <p>A pre-made HTML can be found at: `http://www.tux.org/pub/knaff/fdutils'</p> </dd> 
<dt>*   </dt> 
<dd>To generate an info copy (browsable using emacs' info mode), run:  <pre>
    ./configure; make info</pre>  </dd>
</dl>
<p>The texinfo doc looks most pretty when printed or as HTML. Indeed, in the info version certain examples are difficult to read due to the quoting conventions used in info.</p> <h2>Description</h2>
<pre>superformat [-D <i>dos-drive</i>] [-v <i>verbosity-level</i>] [-b <i>begin-track</i>]
[-e <i>end-track</i>] [--superverify] [--dosverify]
[--noverify] [--verify_later] [--first-sector-number <i>n</i>] [--zero-based]
[-G <i>format-gap</i>] [-F <i>final-gap</i>] [-i <i>interleave</i>] [-c <i>chunksize</i>]
[-g <i>gap</i>] [--absolute-skew <i>absolute-skew</i>] [--head-skew <i>head-skew</i>]
[--track-skew <i>track-skew</i>] [--biggest-last] <i>drive</i> [<i>media-description</i>]</pre>
<p>superformat is used to format disks with a capacity of up to 1992K HD or 3984K ED. See section Extended formats, for a detailed description of these formats. See section Media description, for a detailed description of the syntax for the media description. If no media description is given, superformat formats a disk in the highest available density for that drive, using standard parameters (i.e. no extra capacity formats).</p>
<p>When the disk is formatted, superformat automatically invokes mformat in order to put an MS-DOS filesystem on it. You may ignore this filesystem, if you don't need it.</p>
<p>Superformat allows one to format 2m formats. Be aware, however, that these 2m formats were specifically designed to hold an MS-DOS filesystem, and that they take advantage of the fact that the MS-DOS filesystem uses redundant sectors on the first track (the FAT, which is represented twice). The second copy of the FAT is <i>not</i> represented on the disk.</p>
<p>High capacity formats are sensitive to the exact rotation speed of the drive and the resulting difference in raw capacity. That's why superformat performs a measurement of the disks raw capacity before proceeding with the formatting. This measurement is rather time consuming, and can be avoided by storing the relative deviation of the drive capacity into the drive definition file file. See section Drive descriptions, for more details on this file. The line to be inserted into the drive definition file is printed by superformat after performing its measurement. However, this line depends on the drive and the controller. Do not copy it to other computers. Remove it before installing another drive or upgrade your floppy controller. Swap the drive numbers if you swap the drives in your computer.</p> <h2>Common Options</h2>
<p>Many options have a long and a short form.</p>
<dl> 
<dt>-h </dt> 
<dd></dd> 
<dt>--help</dt> 
<dd>Print the help.</dd> 
<dt>-D <i>drive</i> </dt> 
<dd></dd> 
<dt>--dosdrive <i>dos-drive</i></dt> 
<dd>Selects DOS drive letter for mformat (for example a: or b:). The colon may be omitted. The default is derived from the minor device number. If the drive letter cannot be guessed, and is not given on the command line, mformat is skipped.</dd> 
<dt>-v <i>verbosity-level</i> </dt> 
<dd></dd> 
<dt>--verbosity <i>verbosity-level</i></dt> 
<dd>Sets the verbosity level. 1 prints a dot for each formatted track. 2 prints a changing sign for each formatted track (- for formatting the first head, = for formatting the second head, x for verifying the first head, and + for verifying the second head). 3 prints a complete line listing head and track. 6 and 9 print debugging information.</dd> 
<dt>--superverify </dt> 
<dd>Verifies the disk by first reading the track, than writing a pattern of U's, and then reading it again. This is useful as some errors only show up after the disk has once been written. However, this is also slower.</dd> 
<dt>-B </dt> 
<dd></dd> 
<dt>--dosverify</dt> 
<dd>Verifies the disk using the mbadblocks program. mbadblocks marks the bad sectors as bad in the FAT. The advantage of this is that disks which are only partially bad can still be used for MS-DOS filesystems.</dd> 
<dt>-V </dt> 
<dd></dd> 
<dt>--verify_later</dt> 
<dd>Verifies the whole disk at the end of the formatting process instead of at each track. Verifying the disk at each track has the advantage of detecting errors early on.</dd> 
<dt>-f </dt> 
<dd></dd> 
<dt>--noverify</dt> 
<dd>Skips the verification altogether.</dd> 
<dt>--print-drive-deviation </dt> 
<dd>Does not format, but prints the drive deviation. If file /etc/driveprm exists and provides a deviation for the drive, nothing is printed and the disk is not formatted.</dd>
</dl> <h2>Advanced Options</h2>
<p>Usually, superformat uses sensible default values for these options, which you normally don't need to override. They are intended for expert users. Most of them should only be needed in cases where the hardware or superformat itself has bugs.</p>
<dl> 
<dt>-b <i>begin-track</i> </dt> 
<dd></dd> 
<dt>--begin_track  <i>begin-track</i></dt> 
<dd>Describes the track where to begin formatting. This is useful if the previous formatting failed halfway through. The default is 0.</dd> 
<dt>-e <i>end-track</i> </dt> 
<dd></dd> 
<dt>--end_track <i>end-track</i></dt> 
<dd>Describes where to stop formatting. <i>end_track</i> is the last track to be formatted plus one. This is mainly useful for testing purposes. By default, this is the same as the total number of tracks. When the formatting stops, the final skew is displayed (to be used as absolute skew when you'll continue).</dd> 
<dt>-S <i>sizecode</i> </dt> 
<dd></dd> 
<dt>--sizecode <i>sizecode</i></dt> 
<dd>Set the sector size to be used. The sector size is 128 * (2 ^ <i>sizecode</i>). Sector sizes below 512 bytes are not supported, thus sizecode must be at least 2. By default 512 is assumed, unless you ask for more sectors than would fit with 512 bytes.</dd> 
<dt>--stretch <i>stretch</i> </dt> 
<dd>Set the stretch factor. The stretch factor describes how many physical tracks to skip to get to the next logical track (2 ^ <i>stretch</i>). On double density 5 1/4 disks, the tracks are further apart from each other.</dd> 
<dt>-G <i>fmt-gap</i> </dt> 
<dd></dd> 
<dt>--format_gap <i>fmt-gap</i></dt> 
<dd>Set the formatting gap. The formatting gap tells how far the sectors are away from each other. By default, this is chosen so as to evenly distribute the sectors along the track.</dd> 
<dt>-F <i>final-gap</i> </dt> 
<dd></dd> 
<dt>--final_gap <i>final-gap</i></dt> 
<dd>Set the formatting gap to be used after the last sector.</dd> 
<dt>-i <i>interleave</i> </dt> 
<dd></dd> 
<dt>--interleave <i>interleave</i></dt> 
<dd>Set the sector interleave factor.</dd> 
<dt>-c <i>chunksize</i> </dt> 
<dd></dd> 
<dt>--chunksize <i>chunksize</i></dt> 
<dd>Set the size of the chunks. The chunks are small auxiliary sectors used during formatting. They are used to handle heterogeneous sector sizes (i.e. not all sectors have the same size) and negative formatting gaps.</dd> 
<dt>--biggest-last </dt> 
<dd>For MSS formats, make sure that the biggest sector is last on the track. This makes the format more reliable on drives which are out of spec.</dd> 
<dt>--first-sector-number <i>n</i> </dt> 
<dd>Formats the disk with sector numbers starting at <i>n</i>, rather than 1. Certain CP/M boxes or Music synthesizers use this format.</dd> 
<dt>--zero-based </dt> 
<dd>Shorthand for --first-sector-number 0</dd>
</dl> <h2>Sector skewing options</h2>
<p>In order to maximize the user data transfer rate, the sectors are arranged in such a way that sector 1 of the new track/head comes under the head at the very moment when the drive is ready to read from that track, after having read the previous track. Thus the first sector of the second track is not necessarily near the first sector of the first track. The skew value describes for each track how far sector number 1 is away from the index mark. This skew value changes for each head and track. The amount of this change depends on how fast the disk spins, and on how much time is needed to change the head or the track.</p>
<dl> 
<dt>--absolute_skew <i>absolute-skew</i> </dt> 

<dd>Set the absolute skew. This skew value is used for the first formatted track. It is expressed in raw bytes.</dd></dl>
<dl> 
<dt>--head_skew <i>head-skew</i> </dt> 

<dd>Set the head skew. This is the skew added for passing from head 0 to head 1. It is expressed in raw bytes.</dd></dl>
<dl> 
<dt>--track_skew <i>track-skew</i> </dt> 

<dd>Set the track skew. This is the skew added for seeking to the next track. It is expressed in raw bytes.</dd></dl>
<p>Example: (absolute skew=3, head skew=1, track skew=2)</p>

<pre>track 0 head 0: 4,5,6,1,2,3	(skew=3)
track 0 head 1: 3,4,5,6,1,2	(skew=4)
track 1 head 0: 1,2,3,4,5,6	(skew=0)
track 1 head 1: 6,1,2,3,4,5	(skew=1)
track 2 head 0: 4,5,6,1,2,3	(skew=3)
track 2 head 1: 3,4,5,6,1,2	(skew=4)</pre>
<p>N.B. For simplicity's sake, this example expresses skews in units of sectors. In reality, superformat expects the skews to be expressed in raw bytes.</p> <h2>Media description</h2>
<p>Please see the Media description section in the full fdutils documentation: <br/>
</p>
<dl> 
<dt>- Texinfo documentation (info fdutils)</dt> 
<dd></dd> 
<dt>- HTML documentation in /usr/share/doc/fdutils/Fdutils.html</dt> 
<dd></dd> 
<dt>- or DVI documentation in /usr/share/doc/fdutils/Fdutils.dvi.gz</dt> 

</dl> <h2>Examples</h2>
<p>In all the examples of this section, we assume that drive 0 is a 3 1/2 and drive 1 a 5 1/4.</p>
<p>The following example shows how to format a 1440K disk in drive 0:</p>

<pre>superformat /dev/fd0 hd</pre>
<p>The following example shows how to format a 1200K disk in drive 1:</p>

<pre>superformat /dev/fd1 hd</pre>
<p>The following example shows how to format a 1440K disk in drive 1:</p>

<pre>superformat /dev/fd1 hd sect=18</pre>
<p>The following example shows how to format a 720K disk in drive 0:</p>

<pre>superformat /dev/fd0 dd</pre>
<p>The following example shows how to format a 1743K disk in drive 0 (83 cylinders times 21 sectors):</p>

<pre>superformat /dev/fd0 sect=21 cyl=83</pre>
<p>The following example shows how to format a 1992K disk in drive 0 (83 cylinders times 2 heads times 12 KB per track)</p>

<pre>superformat /dev/fd0 tracksize=12KB cyl=83 mss</pre>
<p>The following example shows how to format a 1840K disk in drive 0. It will have 5 2048-byte sectors, one 1024-byte sector, and one 512-byte sector per track:</p>

<pre>superformat /dev/fd0 tracksize=23b mss 2m ssize=2KB</pre>
<p>All these formats can be autodetected by mtools, using the floppy driver's default settings.</p> <h2>Troubleshooting</h2>
<dl> 
<dt>FDC busy, sleeping for a second </dt> 
<dd>When another program accesses a disk drive on the same controller as the one being formatted, superformat has to wait until the other access is finished. If this happens, check whether any other program accesses a drive (or whether a drive is mounted), kill that program (or unmount the drive), and the format should proceed normally.</dd> 
<dt>I/O errors during verification </dt> 
<dd>Your drive may be too far out of tolerance, and you may thus need to supply a margin parameter. Run floppymeter (see section floppymeter) to find out an appropriate value for this parameter, and add the suggested margin parameter to the command line</dd>
</dl> <h2>Bugs</h2>
<p>Opening up new window while superformat is running produces overrun errors. These errors are benign, as the failed operation is automatically retried until it succeeds.</p> <h2>See Also</h2>
<p>Fdutils' texinfo doc</p>
