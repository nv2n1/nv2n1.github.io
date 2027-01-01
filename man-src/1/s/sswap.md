---
title: "sswap(1)"
name: "sswap"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sswap/"
description: "sswap – secure swap wiper (secure_deletion toolkit)"
---

<p>sswap – secure swap wiper (secure_deletion toolkit)</p>
 <h2>SYNOPSIS</h2>
<pre><code>sswap [-f] [-l] [-l] [-v] [-z] swapdevice</code></pre><h2>DESCRIPTION</h2>
<p><i>sswap</i> is designed to delete data which may lie still on your swapspace in a secure manner which can not be recovered by thieves, law enforcement or other threats. The wipe algorithm is based on the paper &quot;Secure Deletion of Data from Magnetic and Solid-State Memory&quot; presented at the 6th Usenix Security Symposium by Peter Gutmann, one of the leading civilian cryptographers.</p>
<p>The <i>secure data deletion</i> process of sswap goes like this:</p>
<dl> 
<dt><b>*</b></dt> 
<dd>1 pass with 0xff</dd> 
<dt><b>*</b></dt> 
<dd>5 random passes. /dev/urandom is used for a secure RNG if available.</dd> 
<dt><b>*</b></dt> 
<dd>27 passes with special values defined by Peter Gutmann.</dd> 
<dt><b>*</b></dt> 
<dd>5 random passes. /dev/urandom is used for a secure RNG if available.</dd>
</dl> <h2>COMMANDLINE OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>fast (and insecure mode): no /dev/urandom, no synchronize mode.</dd> 
<dt><b>-l</b></dt> 
<dd>lessens the security. Only two passes are written: one mode with 0xff and a final mode with random values.</dd> 
<dt><b>-l</b></dt> 
<dd>-l for a second time lessons the security even more: only one pass with random values is written.</dd> 
<dt><b>-v</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-z</b></dt> 
<dd>wipes the last write with zeros instead of random data</dd>
</dl> <h2>BEWARE</h2>
<dl> 
<dt><b>swapoff</b></dt> 
<dd>unmount your swapspace before using this tool! Otherwise your system might crash!</dd> 
<dt><b>BETA!</b></dt> 
<dd><i>sswap</i> is still beta. It was only tested on Linux but on this system it performed it's work all of the time.  </dd>
</dl> <h2>BUGS</h2>
<p>No bugs. There was never a bug in the secure_deletion package (in contrast to my other tools, whew, good luck ;-) Send me any that you find. Patches are nice too :)</p>
 <h2>AUTHOR</h2>
<p>van Hauser / THC <i>&lt;vh@thc.org&gt;</i></p>
 <h2>DISTRIBUTION</h2>
<p>The newest version of the <i>secure_deletion package</i> can be obtained from <i>http://www.thc.org</i></p>
<p><i>sswap</i> and the <i>secure_deletion package</i> is (C) 1997-2003 by van Hauser / THC (vh@thc.org)</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; Version 2.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><i>srm</i> (1), <i>sfill</i> (1), <i>sdmem</i> (1)</p>
