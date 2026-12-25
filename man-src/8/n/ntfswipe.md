---
title: "ntfswipe(8)"
name: "ntfswipe"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ntfswipe/"
description: "ntfswipe – overwrite unused space on an NTFS volume"
---

<p>ntfswipe – overwrite unused space on an NTFS volume</p> <h2>SYNOPSIS</h2>
<pre><code>ntfswipe [options] device</code></pre><h2>DESCRIPTION</h2>
<p><b>ntfswipe</b> clears all or part of unused space on an NTFS volume by overwriting with zeroes or random bytes.</p> <h2>OPTIONS</h2>
<p>Below is a summary of all the options that <b>ntfswipe</b> accepts. Nearly all options have two equivalent names. The short name is preceded by <b>-</b> and the long name is preceded by <b>--</b>. Any single letter options, that don't take an argument, can be combined into a single command, e.g. <b>-fv</b> is equivalent to <b>-f -v</b>. Long named options can be abbreviated to any unique prefix of their name.</p>
<dl> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Wipe all unused space. This may take significant time. If the option --unused-fast (or -U) is also present, the faster wiping method is used.</dd> 
<dt><b>-b</b>, <b>--bytes</b> BYTE-LIST</dt> 
<dd>Define the allowed replacement bytes which are drawn randomly to overwrite the unused space. BYTE-LIST is a comma-separated list of values in range 0-255 expressed in octal, decimal or hexadecimal base.</dd> 
<dt><b>-c</b>, <b>--count</b> NUM</dt> 
<dd>Define the number of times the unused space is to be overwritten. If both options <b>--bytes</b> and <b>--count</b> are set, the space is repeatedly overwritten this number of times by each of the values in the list.</dd> 
<dt><b>-d</b>, <b>--directory</b></dt> 
<dd>Wipe all the directory indexes, which may contain names of deleted files.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>This will override some sensible defaults, such as not using a mounted volume. Use this option with caution.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a list of options with a brief description of each one.</dd> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>Display details about unused space, without wiping anything.</dd> 
<dt><b>-l</b>, <b>--logfile</b></dt> 
<dd>Overwrite the logfile (update journal).</dd> 
<dt><b>-m</b>, <b>--mft</b></dt> 
<dd>Overwrite the unused space in the MFT (main file table, which contains the file names, and the contents of short files).</dd> 
<dt><b>-n</b>, <b>--no-action</b></dt> 
<dd>Executes the wiping process without writing to device.</dd> 
<dt><b>-p</b>, <b>--pagefile</b></dt> 
<dd>Overwrite the Windows swap space.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress some debug/warning/error messages.</dd> 
<dt><b>-s</b>, <b>--undel</b></dt> 
<dd>Overwrite the space which had been allocated to a file which has been deleted recently and is still undeletable. This option is not compatible with <b>--bytes</b> and the replacement bytes are random ones or taken from a standard list.</dd> 
<dt><b>-t</b>, <b>--tails</b></dt> 
<dd>Overwrite the space at the end of files which is unused, but allocated because the allocations are always done by full clusters.</dd> 
<dt><b>-u</b>, <b>--unused</b></dt> 
<dd>Overwrite the space which is currently not allocated to any file (but may have been used in the past).</dd> 
<dt><b>-U</b>, <b>--unused-fast</b></dt> 
<dd>Overwrite the space which is currently not allocated to any file, trying not to overwrite the space not written to since the previous wiping.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Display more debug/warning/error messages. This option may be used twice to display even more messages.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show the version number, copyright and license of <b>ntfswipe</b>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Wipe out all unused space in an NTFS volume.</p> <p><b>ntfswipe -a /dev/sda1</b></p>
<p>Wipe out all deleted file names from an NTFS volume.</p><p><b>ntfswipe -dms /dev/sda1</b></p>
 <h2>BUGS</h2>
<p>There are no known problems with <b>ntfswipe</b>. If you find a bug please send an email describing the problem to the development team: <br/> ntfs-3g-devel@lists.sf.net</p> <h2>AUTHORS</h2>
<p><b>ntfswipe</b> was written by Richard Russon, Anton Altaparmakov and Yura Pakhuchiy. It was ported to ntfs-3g by Erik Larsson.</p> <h2>AVAILABILITY</h2>
<p><b>ntfswipe</b> is part of the <b>ntfs-3g</b> package and is available from: <br/> https://github.com/tuxera/ntfs-3g/wiki/</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ntfs-3g/">ntfs-3g</a></b>(8), <b><a href="/docs/linux/man/8-ntfsls/">ntfsls</a></b>(8), <b><a href="/docs/linux/man/8-ntfsprogs/">ntfsprogs</a></b>(8)</p>
