---
title: "pktsetup(8)"
name: "pktsetup"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pktsetup/"
description: "pktsetup – set up and tear down packet device associations"
---

<p>pktsetup – set up and tear down packet device associations</p>
 <h2>SYNOPSIS</h2>
<pre><code>pktsetup packet_device block_device
  
  pktsetup -d packet_device
  
  pktsetup -s</code></pre><h2>DESCRIPTION</h2>
<p><b>Pktsetup</b> is used to associate packet devices with CD or DVD block devices, so that the packet device can then be mounted and potentially used as a read/write filesystem. This requires kernel support for the packet device, and the UDF filesystem.</p>
<p>See: HOWTO.udf (in the udftools documents directory)</p>
 <h2>EXIT STATUS</h2>
<p><b>Pktsetup</b> returns 0 on success, nonzero on failure.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d </b><i>packet-device</i><b></b></dt> 
<dd>Delete the association between the specified <i>packet-device</i> and its block device.  </dd> 
<dt><b>-s</b></dt> 
<dd>Show the current device mapping, one device per line, in the format <br/> <i>name</i> : <i>pktdevid</i> -&gt; <i>blkdevid</i> <br/> (e.g. &quot;0 : 253:0 -&gt; 22:0&quot;)  </dd>
</dl> <h2>EXAMPLE</h2>
<p>The following commands provide an example of using the packet device.</p>
<dl> 
 
<dd> <pre>cdrwtool -d /dev/sr0 -q
pktsetup 0 /dev/sr0
mount -t udf /dev/pktcdvd0 /mnt
 ...
umount /dev/pktcdvd0
pktsetup -d 0</pre> </dd>
</dl> <h2>FILES</h2>
<pre>/dev/pktcdvd0,/dev/pktcdvd1,...  CD/DVD packet devices</pre>
 <h2>AUTHOR</h2>
<pre>Jens Axboe &lt;axboe@suse.de&gt;
Some additions by Richard Atterer &lt;atterer@debian.org&gt;</pre>
 <h2>AVAILABILITY</h2>
<p><b>pktsetup</b> is part of the udftools package and is available from https://github.com/pali/udftools/.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cdrwtool/">cdrwtool</a></b>(1)</p>
