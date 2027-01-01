---
title: "sfill(1)"
name: "sfill"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfill/"
description: "sfill – secure free disk and inode space wiper (secure_deletion toolkit)"
---

<p>sfill – secure free disk and inode space wiper (secure_deletion toolkit)</p>
 <h2>SYNOPSIS</h2>
<pre><code>sfill [-f] [-i] [-I] [-l] [-l] [-v] [-z] directory/mountpoint</code></pre><h2>DESCRIPTION</h2>
<p><i>sfill</i> is designed to delete data which lies on available diskspace on mediums in a secure manner which can not be recovered by thieves, law enforcement or other threats. The wipe algorithm is based on the paper &quot;Secure Deletion of Data from Magnetic and Solid-State Memory&quot; presented at the 6th Usenix Security Symposium by Peter Gutmann, one of the leading civilian cryptographers.</p>
<p>The <i>secure data deletion</i> process of sfill goes like this:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>1 pass with 0xff</dd> 
<dt><b>*</b></dt> 
<dd>5 random passes. /dev/urandom is used for a secure RNG if available.</dd> 
<dt><b>*</b></dt> 
<dd>27 passes with special values defined by Peter Gutmann.</dd> 
<dt><b>*</b></dt> 
<dd>5 random passes. /dev/urandom is used for a secure RNG if available.</dd>
</dl>
<p>afterwards as many temporary files as possible are generated to wipe the free inode space. After no more temporary files can be created, they are removed and sfill is finished.</p> <h2>COMMANDLINE OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>fast (and insecure mode): no /dev/urandom, no synchronize mode.</dd> 
<dt><b>-i</b></dt> 
<dd>wipe only free inode space, not free disk space</dd> 
<dt><b>-I</b></dt> 
<dd>wipe only free disk space, not free inode space</dd> 
<dt><b>-l</b></dt> 
<dd>lessens the security. Only two passes are written: one mode with 0xff and a final mode with random values.</dd> 
<dt><b>-l</b></dt> 
<dd>-l for a second time lessons the security even more: only one random pass is written.</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-z</b></dt> 
<dd>wipes the last write with zeros instead of random data</dd>
</dl>
<p><b>directory/mountpoint</b> this is the location of the file created in your filesystem. It should lie on the partition you want to write.</p> <h2>LIMITATIONS</h2>
<dl> 
<dt><b>FILESYSTEM INTELLIGENCE</b></dt> 
<dd>Most filesystems (ext2, ffs, etc.) have several features included to enhance performance, which will result in that sfill might not receive all available free space. Sad but true. Nothing can be done about that ...</dd> 
<dt><b>NFS</b></dt> 
<dd>Beware of NFS. You can't ensure you really completely wiped your data from the remote disks. (especially because of caching)</dd> 
<dt><b>Raid</b></dt> 
<dd>Raid Systems use stripped disks and have got large caches. It's hard to wipe them.</dd> 
<dt><b>swap</b></dt> 
<dd>Some of your data might have a copy in your swapspace. <i>sswap</i> is available for this task.</dd> 
<dt><b>fat32</b></dt> 
<dd>The size of files with <i>fat32</i> filesystems is limited to 4 GB; <i>sfill</i> can fail to smash the complete filesystem if the free space is bigger than this limit, because this command creates the biggest possible anonymous file and securely erases its content. <p>To work around this limitation, the recommended package <i>libgsecuredelete0</i> can be installed, and one can call the script <i>/usr/libexec/libgsecuredelete0/gsd-sfill-helper</i> which creates as many anonymous files as the filesystem can bare, and then smashes them all.</p>  </dd>
</dl> <h2>BUGS</h2>
<p>No bugs. There was never a bug in the secure_deletion package (in contrast to my other tools, whew, good luck ;-) Send me any that you find. Patches are nice too :)</p>
 <h2>AUTHOR</h2>
<p>van Hauser / THC <i>&lt;vh@thc.org&gt;</i></p>
 <h2>DISTRIBUTION</h2>
<p>The newest version of the <i>secure_deletion package</i> can be obtained from <i>http://www.thc.org</i></p>
<p><i>sfill</i> and the <i>secure_deletion package</i> is (C) 1997-2003 by van Hauser / THC (vh@thc.org)</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; Version 2.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><i>srm</i> (1), <i>sswap</i> (1), <i>sdmem</i> (1)</p>
