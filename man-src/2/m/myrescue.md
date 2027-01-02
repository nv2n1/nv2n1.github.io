---
title: "myrescue(2)"
name: "myrescue"
section: "2"
letter: "m"
url: "/docs/linux/man/2-myrescue/"
description: "myrescue – Harddisc Rescue"
---

<p>myrescue – Harddisc Rescue</p> <h2>SYNOPSIS</h2>
<pre><code>myrescue [-b block-size] [-B bitmap-file] [-A] [-S] [-r retry-count] [-f skip-failed] [-s start-block] [-e end-block] [-R] [-G good-range] [-F failed-range] [-T] [-J jump-after-blocks] [-U usb-device-file] input-file output-file</code></pre><h2>DESCRIPTION</h2>
<p>myrescue is a program to rescue the still-readable data from a damaged harddisk. It is similar in purpose to dd_rescue, but it can be run in multiple passes and has options to avoid damaged areas to first handle the not yet damaged part of the disk.</p>
<p>The program tries to copy the device blockwise to a file and keeps a table (&quot;block bitmap&quot;) noting whether a block has been successfully copied, not yet handled or has had errors. This block bitmap is used in successive passes to only read the not yet rescued blocks.</p>
<p>The program has a special skip mode to handle read errors. Usually harddisk surface defects cover more than just one block and continuous reading in defect areas can damage the surface, the heads and (by permanent recalibration) the drive mechanics. If this happens, the chances of rescuing the remaining undamaged data drop dramatically. So in skip mode, myrescue tries to get out of damaged areas quickly by exponentially increasing the stepsize. The skipped blocks are marked as unhandled in the block bitmap and can be retried later.</p>
<p>As another alternative, the program can jump around on the disc, trying random blocks to first get an overview of the damage. In case of regular defects (e.g. an entire failed head) this can be used to determine the physical disc structure and to avoid these regions in the first run.</p>
<p>Also there are options to avoid getting close to already recognized defects or stay in the proximity of good regions.</p>
<p>Finally, the program has an option to multiply try to read a block before considering it damaged.</p> <h2>NOTE</h2>
<p><b>This tools is no replacement for a professional data recovery service!</b> If you do have the latter option, don't even think of using <b>myrescue</b>, as it may further damage your disk. This tool is provided only for the case that you are absolutely desperate and definitely cannot afford a professional data recovery and know what you are doing.</p>
<p>Data recovery - whether professional or DIY - is always careful detective work. Damaged drives deteriorate rapidly and behave nondeterministically, you may not get a second chance once you made a mistake. So you have to be fully aware of what you're doing and understand precisely what's happening. If you are unsure it's probably best to stop right now and ask a linux guru for assistance.</p>
<p>In any case do not expect too much. While complete restores have been witnessed, you should not take them for granted. A better attitude is to consider your data lost and be glad for any survivors that turn up.</p>
<p>The usual GPL disclaimer applies. Especially the NON-WARRANTY OF FITNESS FOR A PARTICULAR PURPOSE. Don't blame (or sue) me if it fails to recover or further damages your data.</p>
<p>And a final word you probably don't want to hear in this situation: For the future consider a routinely backup to avoid a &quot;next time&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b><i> block-size</i></dt> 
<dd>The size of the blocks (in bytes). Set this to your harddiscs error detection/correction unit size. Usually this is 4096, which happens to be the default.</dd> 
<dt><b>-B</b><i> bitmap-file</i></dt> 
<dd>The file containing the status table of all blocks. Nice (or frightening...) to view with hexdump. 01 means OK; 02 means that the block was OK, but took a long time to read; 00 means not yet done; negative values mean the number of failed read attempts. If not given, defaults to <i>output-file</i><b>.bitmap</b></dd> 
<dt><b>-A</b></dt> 
<dd>Abort when encountering errors.</dd> 
<dt><b>-S</b></dt> 
<dd>Activate skip mode: When encountering errors increase the stepsize exponentially until a readable block is found.</dd> 
<dt><b>-f</b><i> skip-failed</i></dt> 
<dd>Skip blocks that have already had <i>skip-failed</i> failures. Useful to avoid scratching the same block over and over again.</dd> 
<dt><b>-r</b><i> retry-count</i></dt> 
<dd>The number of times to read a block before it is declared bad for this run. (You can still retry it on the next run.) Default: 1</dd> 
<dt><b>-s</b><i> start-block</i></dt> 
<dd>The number of the block to start with. Default: 0</dd> 
<dt><b>-e</b><i> end-block</i></dt> 
<dd>The number of the block, where reading stops (not included!). Default: size of <i>input-file</i> divided by <i>block-size</i>.</dd> 
<dt><b>-R</b></dt> 
<dd>Reverse reading direction, i.e. from <i>end-block</i> (excluded) to <i>start-block</i></dd> 
<dt><b>-G</b><i> good-range</i></dt> 
<dd>Only try to read blocks within <i>good-range</i> blocks from an already successfully read block.</dd> 
<dt><b>-F</b><i> failed-range</i></dt> 
<dd>Extends -f to also skip any block within <i>failed-range</i> blocks of a block to be skipped as specified by -f.</dd> 
<dt><b>-T</b></dt> 
<dd>Also avoid blocks, that were successfully read, but took an unusually long time to read. In case of growing defects, these blocks can mark the boundaries of defective regions. This options makes -A, -S and -F treat such blocks as defective.</dd> 
<dt><b>-J</b><i> jump-after-blocks</i></dt> 
<dd>Randomly jump across the disc after reading <i>jump-after-blocks</i> blocks in both directions. This might be useful to scan discs with scattered defects. In jump mode -S causes myrescue to jump to a new block upon the first failed sector or upon hitting a sector to be skipped as specified by -f, -G or -F.</dd> 
<dt><b>-U</b><i> usb-device-file</i></dt> 
<dd>(Linux-specific feature) Perform a bus reset for the specified <i>usb-device-file</i> after every failed read attempt. Certain faulty SD cards will disappear completely from the bus after a read error occurs and the USB reader has to be reset completely in order to continue.</dd> 
<dt><b>-h</b>, <b>-?</b></dt> 
<dd>Display usage information.</dd>
</dl> <h2>RECOMMENDED PROCEDURE</h2>
<p>NOTE: In data recovery every case needs special consideration and a specific approach - mindlessly running procedures is a bad idea. So consider the following an example, keep a close eye on the process and be prepared to stop and reconsider if anything unusual happens. And once again: If you are feeling unsure, stop and ask someone experienced for assistance.</p>
<ul> <li>Make sure you have sufficient disk space for twice the whole partition (complete partition size, not just the used amount of data) plus some space for the block bitmap (1 byte per block). Of course this should NOT be on the damaged disc.</li> <li>Determine the hardware block size (CRC/ECC unit) of your harddisk. This may be found out from hdparm, some entries in /proc/ide/hd? or on the web. I have not yet checked whether this is possible with an ioctl. If you have, please let me know.</li> <li>Start a skip mode run with one retry per block to first copy the undamaged area.</li> <li>Start a normal run with one retry per block to copy the remaining skipped blocks. You may try to use -f 1 to skip the damaged blocks from the first run.</li> <li>Repeat until the number of errors seems to have converged. Try waiting a couple of hours between the retries.</li> <li>Repeat this with higher retry counts and wait for convergence.</li> <li><b>Make a copy of the rescued data</b> and run fsck on it. The copy is important! Running fsck is risky if blocks containing filesystem structures (superblocks, directories, inodes, journal, ...) are missing. Sometimes the well-meant attempt to correct the filesystem can damage the image file, so always work on a copy.</li> <li>Mount the filesystem (if copied to a file: via loopback) and check your data. If directory information has been destroyed, fsck moves unidentifiable file fragments to lost+found, so you should also check this location.</li>
</ul>
<p>It may help to try reading non-defect areas in between to allow the drive to recalibrate.</p>
<p>The developers are glad to hear about your experiences. Please post them to the <b>Experiences</b> forum on the Sourceforge Project page. Thank you!</p> <h2>KNOWN BUGS</h2>
<p>The handling of the <i>bitmap-file</i> currently relies on the filesystem semantics, that when <b><a href="/docs/linux/man/2-lseek/">lseek</a></b>(2) ing beyond the end of file and then writing, the space in between is filled with zero-bytes.</p>
<p>The block bitmap maxes out after 127 failed read attempts.</p> <h2>AUTHORS</h2>
<p>Kristof Koehler &lt;kristofk@users.sourceforge.net&gt;, Peter Schlaile &lt;schlaile@users.sourceforge.net&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dd/">dd</a></b>(1), <b>dd_rescue</b>(no manpage?)</p>
<p>http://www.google.de/search?q=data+recovery</p>
<p>http://myrescue.sourceforge.net/</p>
