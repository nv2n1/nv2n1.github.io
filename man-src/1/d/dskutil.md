---
title: "dskutil(1)"
name: "dskutil"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dskutil/"
description: "dskutil – Simple sector edtor for discs and disc images."
---

<p>dskutil – Simple sector edtor for discs and disc images.</p> <h2>SYNOPSIS</h2>
<pre><code>dskutil [-type TYPE] [-side SIDE] [-comp COMP] [-dstep] [-retry COUNT] [-format FMT] DISKIMAGE</code></pre><h2>DESCRIPTION</h2>
<p>dskutil is an interactive command-driven sector editor, patterned after the venerable CP/M sector editor DU90. This explains some of its idiosyncracies, such as the fact that commands deal in logical track numbers but physical sector numbers.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-type TYPE</b></dt> 
<dd>Determines which LibDsk driver is to be used to access the disc.</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd>Select according to the disc image file. This is the default.</dd> 
<dt><b>dsk</b></dt> 
<dd>Use the DSK (CPCEmu format) image driver.</dd> 
<dt><b>edsk</b></dt> 
<dd>Use the extended version of the DSK format.</dd> 
<dt><b>floppy</b></dt> 
<dd>Use the floppy driver.</dd> 
<dt><b>myz80</b></dt> 
<dd>Use the hard disk (MYZ80 format) image driver. (This format cannot be autodetected.)</dd> 
<dt><b>cfi</b></dt> 
<dd>Use the CFI (DOS fdcopy format) image driver. (This format cannot be autodetected.)</dd> 
<dt><b>apridisk</b></dt> 
<dd>Use the ApriDisk image driver (from the utility of the same name). (This format cannot be autodetected.)</dd> 
<dt><b>raw</b></dt> 
<dd>Use the raw driver.</dd>
</dl> 
<dl> 
<dt><b>-comp COMP</b></dt> 
<dd>Select the compression method used on the disc image file (has no effect when reading a floppy disc).</dd>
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
<dt><b>-side SIDE</b></dt> 
<dd>Determines which side (0 or 1) of the source disc is to be scanned. If this option is not present both sides will be scanned.  </dd> 
<dt><b>-dstep</b></dt> 
<dd>Double-step the source drive (used to read 360k discs in 1.2Mb drives). Only supported by the Linux floppy driver.  </dd> 
<dt><b>-retry COUNT</b></dt> 
<dd>Set the number of times to attempt a read/write/format in case of error.  </dd> 
<dt><b>-format FMT</b></dt> 
<dd>Do not autodetect the disc format; use the named format. The format need only be an approximation to the actual format used by the disc.  </dd> 
<dt><b>-first CYL</b></dt> 
<dd>Start scanning at the specified cylinder.  </dd> 
<dt><b>-last CYL</b></dt> 
<dd>Scan up to and including the specified cylinder.</dd>
</dl> <h2>COMMANDS</h2>
<p>The following single-letter commands are used. Operands in brackets such as [filename] are optional. Numeric inputs are shown as nn for decimal, and xx for hex. In either case, prefixing the number with &quot;#&quot; selects the alternate number system.</p>
<p>Multiple commands on a line are allowed, separated by semicolons.</p>

<dl> 
<dt>+[x]</dt> 
<dd>Increase the current sector number by <i>[x]</i> and read the resulting sector, incrementing the track if necessary.</dd> 
<dt>-[x]</dt> 
<dd>Decrease the current sector number by <i>[x]</i> and read the resulting sector, decrementing the track if necessary.</dd> 
<dt>#</dt> 
<dd>Display the disc geometry for the current drive/disc image.</dd> 
<dt>$[variable[=value]]</dt> 
<dd>View and amend the geometry. &quot;$&quot; by itself shows all possible variables with their current values; &quot;$variable&quot; shows the value of one variable; and &quot;$variable=value&quot; sets a new value. Note that changing the size of the sector with &quot;$secsize=nn&quot; will cause the current sector buffer and clip buffer to be cleared.</dd> 
<dt>=ascii</dt> 
<dd>Search for an ASCII string, starting at the current sector. Hex codes can be included in the ASCII by surrounding them with angle brackets - for example, to search for the word &quot;Hello&quot; at the start of a line, you could use &quot;=&lt;0A&gt;Hello&quot;. The search string is case-sensitive.</dd> 
<dt>&lt;</dt> 
<dd>Save the currently-loaded sector to a clip buffer.</dd> 
<dt>&gt;</dt> 
<dd>Restore the contents of the clip buffer to the current sector buffer.</dd> 
<dt>?</dt> 
<dd>Display a command summary.</dd> 
<dt>A[from,to]</dt> 
<dd>Dump the contents of the sector buffer as ASCII. If <i>from</i> and <i>to</i> are included, then only values between those offsets will be shown.</dd> 
<dt>CHoffset,value,value,value...</dt> 
<dd>Change bytes in the current sector buffer. The offset and values are in hex.</dd> 
<dt>CAoffset,ascii</dt> 
<dd>Replace bytes in the current sector buffer with an ASCII string. As with the &quot;=&quot; command, the ASCII can contain embedded hex bytes in angle brackets.</dd> 
<dt>CHfrom-to,value,value,value...</dt> 
<dd>The same as CH above, but fills the range from <i>from</i> to <i>to</i> with the byte sequence, repeating or truncating it as necessary.</dd> 
<dt>CAfrom-to,ascii</dt> 
<dd>The same as CHfrom-to, except that the byte sequence is specified as ASCII.</dd> 
<dt>D[from,to]</dt> 
<dd>Dump the contents of the sector buffer as ASCII and hex.</dd> 
<dt>Gxx</dt> 
<dd>Go to logical sector number <i>xx</i></dd> 
<dt>H[from,to]</dt> 
<dd>Dump the contents of the sector buffer as hex.</dd> 
<dt>Kfilename</dt> 
<dd>Save all &quot;yanked&quot; sectors (see Y below) to the specified file. This also clears them from memory.</dd> 
<dt>Lfilename[,type[,compression]]</dt> 
<dd>Open a new drive or disc image. If this has a different sector size from the current sector size, the sector buffer and clip buffer will be cleared.</dd> 
<dt>N[geometry]</dt> 
<dd>Change geometry. N by itself re-runs the automatic probe; N with the name of a geometry selects one of the formats known to LibDsk.</dd> 
<dt>R</dt> 
<dd>(Re)read the current sector.</dd> 
<dt>Snn</dt> 
<dd>Set the current sector number, and read.</dd> 
<dt>Tnn</dt> 
<dd>Set the current track number. Does not read.</dd> 
<dt>V</dt> 
<dd>Compare the contents of the sector buffer with the current sector on disc.</dd> 
<dt>W</dt> 
<dd>Write the sector buffer to disc.</dd> 
<dt>X</dt> 
<dd>Leave dskutil.</dd> 
<dt>Y</dt> 
<dd>Append the current sector to a &quot;yank&quot; buffer. It can then be saved with the K command.</dd> 
<dt>Z[nn]</dt> 
<dd>Sleep for <i>nn</i> seconds; if <i>nn</i> is not present, sleeps for one second.</dd> 
<dt>/nn</dt> 
<dd>This must be the last command on a line. It repeats the preceding line <i>nn</i> times.</dd>
</dl> <h2>BUGS</h2>
<p>On platforms with no <a href="/docs/linux/man/3-sleep/">sleep</a>(3) function, the Z command works by busy-waiting.</p>
<p>Commands are always input using <a href="/docs/linux/man/3-fgets/">fgets</a>(3), even when the host system provides a more sophisticated input method such as <a href="/docs/linux/man/3-readline/">readline</a>(3).</p>
<p>While the current feature set is a fairly good match for DU90 (less the features specific to the CP/M filesystem) it doesn't cover all the features of LibDsk.</p> <h2>AUTHOR</h2>
<p>John Elliott &lt;seasip.webmaster@gmail.com&gt;.</p>
