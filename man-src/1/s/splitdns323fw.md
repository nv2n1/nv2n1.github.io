---
title: "splitdns323fw(1)"
name: "splitdns323fw"
section: "1"
letter: "s"
url: "/docs/linux/man/1-splitdns323fw/"
description: "splitdns323fw – extract data from DNS-323 (and other) firmware images"
---

<p>splitdns323fw – extract data from DNS-323 (and other) firmware images</p> <h2>SYNOPSIS</h2>
<pre><code>splitdns323fw [-k KERNEL] [-i INITRD] [-d DEFAULTS] firmwarefile</code></pre><h2>DESCRIPTION</h2>
<p>splitdns323fw parses an existing firmware image for a device such as the D-Link DNS-323, DNS-321, and Conceptronics CH3SNAS.</p>
<p>By default, if only the <i>firmwarefile</i> option is given, the script verifies the checksums of the included components and prints a bunch of useful info about the image. If you specify one or more of the other options, however, the corresponding section of the firmware image will be written to that file.</p>
<p><b>-k</b> kernel, <b>--kernel</b>=<i>kernel</i></p>
<dl> 
 
<dd>Write the kernel part of the firmware image to the specified file.</dd>
</dl>
<p><b>-i</b> initrd, <b>--initrd</b>=<i>initrd</i></p>
<dl> 
 
<dd>Write the initrd part of the firmware image to the specified file.</dd>
</dl>
<p><b>-d</b> defaults.tar.gz, <b>--defaults</b>=<i>defaults.tar.gz</i></p>
<dl> 
 
<dd>Write the defaults part of the firmware image to the specified file.</dd>
</dl> <h2>BUGS</h2>
<p>E-mail bug reports to <b>theshed+dns323-firmware-tools@hezmatt.org</b>. I don't guarantee to be able to help, but I'll give it a shot. Patches are far more helpful.</p> <h2>AUTHOR</h2>
<p><b>splitdns323fw</b> was written by Matt Palmer, based on reverse-engineering work done by Leschinsky Oleg.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008 Matt Palmer. <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mkimage/">mkimage</a></b>(1), <b>mkdns323fw</b>(1).</p>
