---

title: "scrub(1)"
name: "scrub"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scrub/"
description: "scrub – write patterns on disk/file"
---

<p>scrub – write patterns on disk/file</p> <h2>SYNOPSIS</h2>
<pre><code>scrub [OPTIONS] special-file [special-file ...]
scrub [OPTIONS] file [file ...]
scrub -X [OPTIONS] directory</code></pre><h2>DESCRIPTION</h2>
<p><b>Scrub</b> iteratively writes patterns on files or disk devices to make retrieving the data more difficult. <b>Scrub</b> operates in one of three modes:</p>
<p>1) The special file corresponding to an entire disk is scrubbed and all data on it is destroyed. This mode is selected if <i>file</i> is a character or block special file. This is the most effective method.</p>
<p>2) A regular file is scrubbed and only the data in the file (and optionally its name in the directory entry) is destroyed. The file size is rounded up to fill out the last file system block. This mode is selected if <i>file</i> is a regular file. See CAVEATS below.</p>
<p>3) A temporary directory is created under <i>directory</i> (which must exist) and is filled with files until the file system is full. Then the files are scrubbed as in 2). This mode is selected with the <i>-X</i> option. See CAVEATS below.</p> <h2>OPTIONS</h2>
<p><b>Scrub</b> accepts the following options:</p>
<dl> 
<dt><i>-v</i>, <i>--version</i></dt> 
<dd>Print scrub version and exit.</dd> 
<dt><i>-r</i>, <i>--remove</i></dt> 
<dd>Remove the file after scrubbing.</dd> 
<dt><i>-p</i>, <i>--pattern</i> <i>PATTERN</i></dt> 
<dd>Select the patterns to write. See SCRUB METHODS below. The default, <i>nnsa</i>, is reasonable for sanitizing modern PRML/EPRML encoded disk devices.</dd> 
<dt><i>-b</i>, <i>--blocksize</i> <i>blocksize</i></dt> 
<dd>Perform <a href="/docs/linux/man/2-read/">read</a>(2) and <a href="/docs/linux/man/2-write/">write</a>(2) calls using the specified blocksize (in bytes). <i>K,</i> <i>M,</i> or <i>G</i> may be appended to the number to change the units to KiBytes, MiBytes, or GiBytes, respectively. Default: 4M.</dd> 
<dt><i>-f</i>, <i>--force</i></dt> 
<dd>Scrub even if target contains signature indicating it has already been scrubbed.</dd> 
<dt><i>-S</i>, <i>--no-signature</i></dt> 
<dd>Do not write scrub signature. Later, <b>scrub</b> will not be able to ascertain if the disk has already been scrubbed.</dd> 
<dt><i>-X</i>, <i>--freespace</i></dt> 
<dd>Create specified directory and fill it with files until write returns ENOSPC (file system full), then scrub the files as usual. The size of each file can be set with <i>-s</i>, otherwise it will be the maximum file size creatable given the user's file size limit or 1g if unlimited.</dd> 
<dt><i>-D</i>, <i>--dirent</i> <i>newname</i></dt> 
<dd>After scrubbing the file, scrub its name in the directory entry, then rename it to the new name. The scrub patterns used on the directory entry are constrained by the operating system and thus are not compliant with cited standards. This option only works with a single target.</dd> 
<dt><i>-s</i>, <i>--device-size</i> <i>size</i></dt> 
<dd>Override the device size (in bytes). Without this option, <b>scrub</b> determines media capacity using OS-specific <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls. <i>K,</i> <i>M,</i> or <i>G</i> may be appended to the number to change the units to KiBytes, MiBytes, or GiBytes, respectively.</dd> 
<dt><i>-L</i>, <i>--no-link</i></dt> 
<dd>If <i>file</i> is a symbolic link, do not scrub the link target. Do remove it, however, if <i>--remove</i> is specified.</dd> 
<dt><i>-R</i>, <i>--no-hwrand</i></dt> 
<dd>Don't use a hardware random number generator even if one is available.</dd> 
<dt><i>-t</i>, <i>--no-threads</i></dt> 
<dd>Don't generate random data in parallel with I/O.</dd> 
<dt><i>-n</i>, <i>--dry-run</i></dt> 
<dd>Do everything but write to targets.</dd> 
<dt><i>-h</i>, <i>--help</i></dt> 
<dd>Print a summary of command line options on stderr.</dd>
</dl> <h2>SCRUB METHODS</h2>
<dl> 
<dt><i>nnsa</i></dt> 
<dd>4-pass NNSA Policy Letter NAP-14.1-C (XVI-8) for sanitizing removable and non-removable hard disks, which requires overwriting all locations with a pseudorandom pattern twice and then with a known pattern: <b>random(x2), 0x00, verify</b>.</dd> 
<dt><i>dod</i></dt> 
<dd>4-pass DoD 5220.22-M section 8-306 procedure (d) for sanitizing removable and non-removable rigid disks which requires overwriting all addressable locations with a character, its complement, a random character, then verify. NOTE: <b>scrub</b> performs the random pass first to make verification easier: <b>random, 0x00, 0xff, verify</b>.</dd> 
<dt><i>bsi</i></dt> 
<dd>9-pass method recommended by the German Center of Security in Information Technologies (http://www.bsi.bund.de): <b>0xff, 0xfe, 0xfd, 0xfb, 0xf7, 0xef, 0xdf, 0xbf, 0x7f</b>.</dd> 
<dt><i>gutmann</i></dt> 
<dd>The canonical 35-pass sequence described in Gutmann's paper cited below.</dd> 
<dt><i>schneier</i></dt> 
<dd>7-pass method described by Bruce Schneier in &quot;Applied Cryptography&quot; (1996): <b>0x00, 0xff, random(x5)</b></dd> 
<dt><i>pfitzner7</i></dt> 
<dd>Roy Pfitzner's 7-random-pass method: <b>random(x7)</b>.</dd> 
<dt><i>pfitzner33</i></dt> 
<dd>Roy Pfitzner's 33-random-pass method: <b>random(x33)</b>.</dd> 
<dt><i>usarmy</i></dt> 
<dd>US Army AR380-19 method: <b>0x00, 0xff, random</b>. (Note: identical to DoD 522.22-M section 8-306 procedure (e) for sanitizing magnetic core memory).</dd> 
<dt><i>fillzero</i></dt> 
<dd>1-pass pattern: <b>0x00</b>.</dd> 
<dt><i>fillff</i></dt> 
<dd>1-pass pattern: <b>0xff</b>.</dd> 
<dt><i>random</i></dt> 
<dd>1-pass pattern: <b>random(x1)</b>.</dd> 
<dt><i>random2</i></dt> 
<dd>2-pass pattern: <b>random(x2)</b>.</dd> 
<dt><i>old</i></dt> 
<dd>6-pass pre-version 1.7 scrub method: <b>0x00, 0xff, 0xaa, 0x00, 0x55, verify</b>.</dd> 
<dt><i>fastold</i></dt> 
<dd>5-pass pattern: <b>0x00, 0xff, 0xaa, 0x55, verify</b>.</dd> 
<dt><i>custom=string</i></dt> 
<dd>1-pass custom pattern. String may contain C-style numerical escapes: \nnn (octal) or \xnn (hex).</dd>
</dl> <h2>CAVEATS</h2>
<p><b>Scrub</b> may be insufficient to thwart heroic efforts to recover data in an appropriately equipped lab. If you need this level of protection, physical destruction is your best bet.</p>
<p>The effectiveness of scrubbing regular files through a file system will be limited by the OS and file system. File systems that are known to be problematic are journaled, log structured, copy-on-write, versioned, and network file systems. If in doubt, scrub the raw disk device.</p>
<p>Scrubbing free blocks in a file system with the <i>-X</i> method is subject to the same caveats as scrubbing regular files, and in addition, is only useful to the extent the file system allows you to reallocate the target blocks as data blocks in a new file. If in doubt, scrub the raw disk device.</p>
<p>On MacOS X HFS file system, <b>scrub</b> attempts to overwrite a file's resource fork if it exists. Although MacOS X claims it will support additional named forks in the future, <b>scrub</b> is only aware of the traditional data and resource forks.</p>
<p><b>scrub</b> cannot access disk blocks that have been spared out by the disk controller. For SATA/PATA drives, the ATA &quot;security erase&quot; command built into the drive controller can do this. Similarly, the ATA &quot;enhanced security erase&quot; can erase data on track edges and between tracks. The DOS utility HDDERASE from the UCSD Center for Magnetic Recording Research can issue these commands, as can modern versions of Linux <b>hdparm</b>. Unfortunately, the analogous SCSI command is optional according to T-10, and not widely implemented.</p> <h2>EXAMPLES</h2>
<p>To scrub a raw device <i>/dev/sdf1</i> with default NNSA patterns:</p>
<dl> 
 
<dd> <pre># scrub /dev/sdf1
scrub: using NNSA NAP-14.1-C patterns
scrub: please verify that device size below is correct!
scrub: scrubbing /dev/sdf1 1995650048 bytes (~1GB)
scrub: random  |................................................|
scrub: random  |................................................|
scrub: 0x00    |................................................|
scrub: verify  |................................................|</pre> </dd>
</dl>
<p>To scrub the file <i>/tmp/scrubme</i> with a sequence of 0xff 0xaa bytes:</p>
<dl> 
 
<dd> <pre># scrub -p custom=&quot;\xff\xaa&quot; /tmp/scrubme
scrub: using Custom single-pass patterns
scrub: scrubbing /tmp/scrubme 78319616 bytes (~74MB)
scrub: 0xffaa  |................................................|</pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Jim Garlick &lt;garlick@llnl.gov&gt;</p>
<p>This work was produced at the University of California, Lawrence Livermore National Laboratory under Contract No. W-7405-ENG-48 with the DOE. Designated UCRL-CODE-2003-006, scrub is licensed under terms of the GNU General Public License.</p> <h2>SEE ALSO</h2>
<p>DoD 5220.22-M, &quot;National Industrial Security Program Operating Manual&quot;, Chapter 8, 01/1995.</p>
<p>NNSA Policy Letter: NAP-14.1-C, &quot;Clearing, Sanitizing, and Destroying Information System Storage Media, Memory Devices, and other Related Hardware&quot;, 05-02-08, page XVI-8.</p>
<p>&quot;Secure Deletion of Data from Magnetic and Solid-State Memory&quot;, by Peter Gutmann, Sixth USENIX Security Symposium, San Jose, CA, July 22-25, 1996.</p>
<p>&quot;Gutmann Method&quot;, Wikipedia, http://en.wikipedia.org/wiki/Gutmann_method.</p>
<p>Darik's boot and Nuke FAQ: http://dban.sourceforge.net/faq/index.html</p>
<p>&quot;Tutorial on Disk Drive Data Sanitization&quot;, by Gordon Hugues and Tom Coughlin, <br/> http://cmrr.ucsd.edu/people/Hughes/DataSanitizationTutorial.pdf.</p>
<p>&quot;Guidelines for Media Sanitization&quot;, NIST special publication 800-88, Kissel et al, September, 2006.</p>
<p><a href="/docs/linux/man/1-shred/">shred</a>(1), <a href="/docs/linux/man/8-hdparm/">hdparm</a>(8)</p>
