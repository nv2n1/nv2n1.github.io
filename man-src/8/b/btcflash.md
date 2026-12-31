---
title: "btcflash(8)"
name: "btcflash"
section: "8"
letter: "b"
url: "/docs/linux/man/8-btcflash/"
description: "BTCFLASH – firmware flash utility for BTC DRW1008 DVD+/-RW recorder."
---

<p>BTCFLASH – firmware flash utility for BTC DRW1008 DVD+/-RW recorder.</p>
 <h2>SYNOPSIS</h2>
<pre><code>btcflash DEVICE FILE</code></pre><h2>DESCRIPTION</h2>
<p><b>BTCFLASH</b> may also work with other BTC DVD recorders, such as the DRW1004 and DRW1108, but they have not been tested. USE AT YOUR OWN RISK!</p>
<p>Firmware files may be obtained by running BTC's Windows flash utility, then searching in the WINDOWSTEMP or WINNTTEMP directory for a *.HEX file. It will probably be in a subdirectory named PAC*.tmp.DIR, and the HEX file will be named Vnnnn.HEX, where nnnn is the firmware version number. You'll also find IDEFLASH.EXE or BTCFLASH.EXE in the same directory.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>DEVICE</b></dt> 
<dd>Write the firmware to the given device.</dd> 
<dt><b>FILE</b></dt> 
<dd>Read the firmware from the given file. This utility will also accept firmware files in &quot;.BIN&quot; format.  </dd>
</dl> <h2>AUTHOR</h2>
<p>BTCFLASH was written by David Huang &lt;khym@azeotrope.org&gt;.</p>
<p>This manual page was written by Daniel Baumann &lt;daniel@debian.org&gt;, for the Debian project (but may be used by others).</p>
