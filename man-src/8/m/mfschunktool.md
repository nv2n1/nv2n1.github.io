---
title: "mfschunktool(8)"
name: "mfschunktool"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mfschunktool/"
description: "mfschunktool – checks chunk integrity offline"
---

<p>mfschunktool – checks chunk integrity offline</p> <h2>SYNOPSIS</h2>
<pre><code>mfschunktool [-f] [-r] [-n] [-e] [-x] [-m damaged_dir] chunk_file|mfs_hdd_path ...</code></pre><h2>DESCRIPTION</h2>
<p><b>mfschunktool</b> checks chunk integrity using stored CRC checksums in chunk's header. It can also 'repair' chunk (fix stored checksums). This tool may be useful to check last written chunks after possible data corruption (power down etc.) If the supplied parameter is a file, the tool will check this file. If the supplied parameter is a directory, the tool will traverse this directory recursively and try to check all files that seem to be chunks (they are named like chunk files or, if <b>-n</b> option is used, also have headers like chunk files, even when the name is wrong).</p>
<p><b>Notice! This tool should never be used while the chunk server process is active!</b> If the tool is used on a chunk disk (aka path in mfshdd.cfg file) it will check if the chunk server is working and refuse to operate. But if it's used on a single file or subdirectory, such check is not possible and it's the responsibility of the user to make sure the tool is not used on &quot;working&quot; chunks, as it could lead to data loss.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>turn on fast mode (in this mode only last block is tested - usually this is enough to find corrupted chunks)</dd> 
<dt><b>-r</b></dt> 
<dd>turn on repair mode (if checksums on given chunk don't match then they will be overwritten by checksums calculated using actual data)</dd> 
<dt><b>-n</b></dt> 
<dd>turn on name fixing mode (if the chunk file name is not correct but there is proper file header, the tool will rename given file using data stored in the header)</dd> 
<dt><b>-e</b></dt> 
<dd>turn on empty block crc check for 1.0 version chunks (force checking crc values for non existing blocks - may fail in case of chunks that were truncated)</dd> 
<dt><b>-x</b></dt> 
<dd>turn on reporting successful check (print 'OK' message when everything is correct)</dd> 
<dt><b>-m</b> <i>damaged_dir</i></dt> 
<dd>move damaged chunks to a specified directory <i>damaged_dir</i>; see NOTES</dd>
</dl> <h2>NOTES</h2>
<p>The option to move damaged chunks to a specified directory is most useful when whole directories (disks) with chunks are scanned, and can be employed in different ways, depending on what other options are used at the same time.</p>
<p>If <b>-r</b> option is used together with <b>-m</b> option, then only chunks that are unrepairable will be moved. This is a fast approach to chunk repairing, that repairs and cleans the chunk directory (disk) in one go.</p>
<p>If only option <b>-m</b> is used, then all damaged chunks will be moved to a specified directory. The user can then use the <b>mfschunktool</b> again in this directory, this time with the <b>-r</b> option, to repair all chunks that can be repaired, but only introduce the repaired chunks back into the system if there is no other copy available from another chunkserver (a copy that did not need a repair operation in the first place). This is a more time consuming, but safer approach to repairing multiple chunks, e.g. after a power failure.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfschunkserver</b>(8)</p>
