---

title: "srm(1)"
name: "srm"
section: "1"
letter: "s"
url: "/docs/linux/man/1-srm/"
description: "srm – secure remove (secure_deletion toolkit)"
---

<p>srm – secure remove (secure_deletion toolkit)</p>
 <h2>SYNOPSIS</h2>
<pre><code>srm [-d] [-f] [-l] [-l] [-r] [-v] [-z] files</code></pre><h2>DESCRIPTION</h2>
<p><i>srm</i> is designed to delete data on mediums in a secure manner which can not be recovered by thieves, law enforcement or other threats. The wipe algorithm is based on the paper &quot;Secure Deletion of Data from Magnetic and Solid-State Memory&quot; presented at the 6th Usenix Security Symposium by Peter Gutmann, one of the leading civilian cryptographers.</p>
<p>The <i>secure data deletion</i> process of srm goes like this:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>1 pass with 0xff</dd> 
<dt><b>*</b></dt> 
<dd>5 random passes. /dev/urandom is used for a secure RNG if available.</dd> 
<dt><b>*</b></dt> 
<dd>27 passes with special values defined by Peter Gutmann.</dd> 
<dt><b>*</b></dt> 
<dd>5 random passes. /dev/urandom is used for a secure RNG if available.</dd> 
<dt><b>*</b></dt> 
<dd>Rename the file to a random value</dd> 
<dt><b>*</b></dt> 
<dd>Truncate the file</dd>
</dl>
<p>As an additional measure of security, the file is opened in O_SYNC mode and after each pass an fsync() call is done. <i>srm</i> writes 32k blocks for the purpose of speed, filling buffers of disk caches to force them to flush and overwriting old data which belonged to the file.</p> <h2>COMMANDLINE OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>ignore the two special dot files . and .. on the commandline. (so you can execute it like &quot;srm -d .* *&quot;)</dd> 
<dt><b>-f</b></dt> 
<dd>fast (and insecure mode): no /dev/urandom, no synchronize mode.</dd> 
<dt><b>-l</b></dt> 
<dd>lessens the security. Only two passes are written: one mode with 0xff and a final mode random values.</dd> 
<dt><b>-l</b></dt> 
<dd>-l for a second time lessons the security even more: only one random pass is written.</dd> 
<dt><b>-r</b></dt> 
<dd>recursive mode, deletes all subdirectories.</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-z</b></dt> 
<dd>wipes the last write with zeros instead of random data</dd>
</dl> <h2>LIMITATIONS</h2>
<dl> 
<dt><b>NFS</b></dt> 
<dd>Beware of NFS. You can't ensure you really completely wiped your data from the remote disks.</dd> 
<dt><b>Raid</b></dt> 
<dd>Raid Systems use stripped disks and have got large caches. It's hard to wipe them.</dd> 
<dt><b>swap, /tmp, etc.</b></dt> 
<dd>Some of your data might have a temporary (deleted) copy somewhere on the disk. You should use <i>sfill</i> which comes with the <i>secure_deletion package</i> to ensure to wipe also the free diskspace. However, If already a small file acquired a block with your precious data, no tool known to me can help you here. For a secure deletion of the swap space <i>sswap</i> is available.  </dd>
</dl> <h2>BUGS</h2>
<p>No bugs. There was never a bug in the secure_deletion package (in contrast to my other tools, whew, good luck ;-) Send me any that you find. Patches are nice too :)</p>
 <h2>AUTHOR</h2>
<p>van Hauser / THC <i>&lt;vh@thc.org&gt;</i></p>
 <h2>DISTRIBUTION</h2>
<p>The newest version of the <i>secure_deletion package</i> can be obtained from <i>http://www.thc.org</i></p>
<p><i>srm</i> and the <i>secure_deletion package</i> is (C) 1997-2003 by van Hauser / THC (vh@thc.org)</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; Version 2.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><i>sfill</i> (1), <i>sswap</i> (1), <i>sdmem</i> (1)</p>
