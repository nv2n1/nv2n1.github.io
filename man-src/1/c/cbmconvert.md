---
title: "cbmconvert(1)"
name: "cbmconvert"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cbmconvert/"
description: "cbmconvert – create, extract and convert various Commodore binary archives"
---

<p>cbmconvert – create, extract and convert various Commodore binary archives</p> <h2>SYNOPSIS</h2>
<pre><code>cbmconvert [options] ﬁle...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents brieﬂy the <b>cbmconvert</b> command.</p>
<p>There are many archiving programs for the Commodore 64, all of which are incompatible with archiving programs on other systems. The <b>cbmconvert</b> utility tries to address this problem. It extracts ﬁles from most known formats and writes them to several different formats, including some formats used by some Commodore 64 emulators:</p>
<dl> 
<dt><b>Native (raw) ﬁles</b></dt> 
<dd>Files with just the raw data. Written with the <b>-I</b> and <b>-N</b> options, read with the <b>-n</b> option.</dd> 
<dt><b>PC64 ﬁles</b></dt> 
<dd>Also known as &quot;P00&quot; ﬁles. Written with the <b>-P</b> option, read with the <b>-p</b> option.</dd> 
<dt><b>Lynx archives</b></dt> 
<dd>Lynx was originally developed for the Commodore 64. It modiﬁes the next-sector links in place and combines a number of ﬁles on a Commodore disk to a single ﬁle that can be transferred e.g. over a modem connection. Earlier versions of this format do not specify the length of the last contained ﬁle, not protecting it from padding that could be introduced e.g. by the X-modem transfer protocol. There are no checksums on the data either. Lynx archives are written with <b>-L</b> and read with <b>-l</b>.</dd> 
<dt><b>Commodore C2N tape archives</b></dt> 
<dd>Written with <b>-C</b>, read with <b>-c</b>. These ﬁles are raw dumps of the data format the Commodore KERNAL routines maintain. Block checksums and countdown leaders (0x89..0x81 for the ﬁrst copy and 9..1 for the second) are omitted, and the blocks are not stored twice, but only once. The data consists of 192-byte tape header blocks, 192-byte data ﬁle blocks, and arbitrary-length program ﬁle blocks.</dd> 
<dt><b>Commodore 128 CP/M disk images</b></dt> 
<dd>Written with <b>-M</b>, read with <b>-m</b>.</dd> 
<dt><b>CBM DOS disk images</b></dt> 
<dd>Written with <b>-D</b>, read with <b>-d</b>. Commodore 1571 and 1581 support have not been tested properly, and not all 1581 features have been implemented.</dd> 
<dt><b>ARC/SDA (Self-Dissolving Archive)</b></dt> 
<dd>Read with <b>-a</b>. No write support.</dd> 
<dt><b>Arkive</b></dt> 
<dd>Archives in this Lynx-like format are read with the <b>-k</b> option. There is no write support.</dd> 
<dt><b>T64</b></dt> 
<dd>This tape format was introduced by C64S emulator. Many variations of this format exist. These ﬁles are read with the <b>-t</b> option.</dd>
</dl>
<p><b>cbmconvert</b> reads all ﬁles in all input ﬁles listed on the command line and writes them in the speciﬁed format. As there is no interactive user interface, the only way to copy only some ﬁles from a set of archive ﬁles to an archive ﬁle or a disk image is to extract all the ﬁles to a single-ﬁle format such as the PC64 format, and to copy the desited individual ﬁles to the output archive with another invocation of <b>cbmconvert</b>.</p> <h2>OPTIONS</h2>
<p><b>cbmconvert</b> follows the usual Unix command line syntax, with options starting with a dash (`<b>-</b>').</p>
<dl> 
<dt><b>--</b></dt> 
<dd>Stop processing options. This is useful if the ﬁrst ﬁle name begins with a dash.</dd> 
<dt><b>-I</b></dt> 
<dd>Output ﬁles in native (raw) format, with ISO 9660 compliant ﬁle names.</dd> 
<dt><b>-P</b></dt> 
<dd>Output ﬁles in PC64 format.</dd> 
<dt><b>-N</b></dt> 
<dd>Output ﬁles in native (raw) format.</dd> 
<dt><b>-L</b><i> archive.lnx</i></dt> 
<dd>Output ﬁles in Lynx format.</dd> 
<dt><b>-C</b><i> archive.c2n</i></dt> 
<dd>Output ﬁles in Commodore C2N tape format.</dd> 
<dt><b>-D4</b>[<b>d</b>|<b>o</b>]<b> <i>image.d64</i></b></dt> 
<dd>Write to a Commodore 1541 CBM DOS disk image. The <b>o</b> option speciﬁes that ﬁle name collisions should be resolved by overwriting existing ﬁles. The <b>d</b> option speciﬁes that duplicate ﬁle names be allowed. The default behaviour is keep the old ﬁles.</dd> 
<dt><b>-D7</b>[<b>d</b>|<b>o</b>]<b> <i>image.d71</i></b></dt> 
<dd>Write to a Commodore 1571 CBM DOS disk image.</dd> 
<dt><b>-D8</b>[<b>d</b>|<b>o</b>]<b> <i>image.d81</i></b></dt> 
<dd>Write to a Commodore 1581 CBM DOS disk image.</dd> 
<dt><b>-M4</b>[<b>d</b>|<b>o</b>]<b> <i>image.d64</i></b></dt> 
<dd>Write to a Commodore 1541 disk image in the Commodore 128 CP/M format.</dd> 
<dt><b>-M7</b>[<b>d</b>|<b>o</b>]<b> <i>image.d71</i></b></dt> 
<dd>Write to a Commodore 1571 disk image in the Commodore 128 CP/M format.</dd> 
<dt><b>-M8</b>[<b>d</b>|<b>o</b>]<b> <i>image.d81</i></b></dt> 
<dd>Write to a Commodore 1581 disk image in the Commodore 128 CP/M format.</dd> 
<dt><b>-i2</b></dt> 
<dd>Switch disk images when running out of space or a duplicate ﬁle name is detected.</dd> 
<dt><b>-i1</b></dt> 
<dd>Switch disk images when running out of space. This is the default behaviour.</dd> 
<dt><b>-i0</b></dt> 
<dd>Never switch disk images.</dd> 
<dt><b>-o2</b></dt> 
<dd>Write files even with duplicate names. If the <b>-N</b> option is in effect, this will be treated as <b>-o0</b>.</dd> 
<dt><b>-o1</b></dt> 
<dd>Skip files with duplicate names (except the first one).</dd> 
<dt><b>-o0</b></dt> 
<dd>Stop if a duplicate file name is found. This is the default behaviour.</dd> 
<dt><b>-n</b></dt> 
<dd>Input ﬁles in native (raw) format.</dd> 
<dt><b>-p</b></dt> 
<dd>Input ﬁles in PC64 format.</dd> 
<dt><b>-a</b></dt> 
<dd>Input ﬁles in ARC/SDA format.</dd> 
<dt><b>-k</b></dt> 
<dd>Input ﬁles in Arkive format.</dd> 
<dt><b>-l</b></dt> 
<dd>Input ﬁles in Lynx format.</dd> 
<dt><b>-t</b></dt> 
<dd>Input ﬁles in T64 format.</dd> 
<dt><b>-c</b></dt> 
<dd>Input ﬁles in Commodore C2N format.</dd> 
<dt><b>-d</b></dt> 
<dd>Input ﬁles in CBM DOS disk image format.</dd> 
<dt><b>-m</b></dt> 
<dd>Input ﬁles in Commodore 128 CP/M disk image format.</dd> 
<dt><b>-v2</b></dt> 
<dd>Verbose mode. Display all messages.</dd> 
<dt><b>-v1</b></dt> 
<dd>Display warning and error messages. This is the default option.</dd> 
<dt><b>-v0</b></dt> 
<dd>Display error messages only.</dd>
</dl> <h2>BUGS</h2>
<p>Many of the ﬁle formats lack safety measures, such as storing the exact lengths of the contained ﬁles, or storing even rudimentary checksums. Most formats have been reverse-engineered, and there may be other implementations that accept ﬁles in a stricter format than <b>cbmconvert</b> produces or produce ﬁles that <b>cbmconvert</b> does not recognize.</p>
<p>On disk images, it is common to decorate directory listings with unnecessary entries that contain Commodore-speciﬁc graphic characters. Since subdirectories were not supported by Commodore until the 1581 disk drive was introduced, the slash character (`/') is valid in Commodore ﬁle names but not on the Unix system. For these reasons, it is advisable to avoid the raw ﬁle format and the host ﬁle system whenever possible, and to convert directly from one Commodore-speciﬁc format to another.</p>
<p>The program lacks an interactive user interface. A shell-like command line interface could be useful, and a graphical ﬁle manager like interface could be even better. Are there any volunteers?</p>
<p>More disk image formats should be supported, and the 1571 and 1581 support should be tested extensively. Unsupported formats include the 8050, the 8250, the 2040 and the Commodore 64 CP/M format for the 1541.</p> <h2>AUTHOR</h2>
<p>The <b>cbmconvert</b> utility was designed and implemented by Marko Mäkelä.</p>
<p>Support for Commodore 1581 disk images was programmed by Pasi Ojala.</p>
<p>The ARC/SDA dissolving code was originally written by Chris Smeets.</p> <h2>SEE ALSO</h2>
<p><b>c2n</b>(1), <b>disk2zip</b>(1), <b>zip2disk</b>(1).</p>
