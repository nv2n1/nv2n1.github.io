---
title: "sbcenc(1)"
name: "sbcenc"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sbcenc/"
description: "sbcenc – SBC encoder utility"
---

<p>sbcenc – SBC encoder utility</p>
 <h2>SYNOPSIS</h2>
<pre><code>sbcenc [options] file(s)</code></pre><h2>DESCRIPTION</h2>
<p><b>sbcenc</b> command encode SBC audio file.</p>
 <h2>OPTIONS:</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display help  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Verbose mode  </dd> 
<dt><b>-s, --subbands</b></dt> 
<dd>Number of subbands to use (4 or 8)  </dd> 
<dt><b>-b, --bitpool</b></dt> 
<dd>Bitpool value (default is 32)  </dd> 
<dt><b>-j, --joint</b></dt> 
<dd>Joint stereo  </dd> 
<dt><b>-d, --dualchannel</b></dt> 
<dd>Dual channel  </dd> 
<dt><b>-S, --snr</b></dt> 
<dd>Use SNR mode (default is loudness)  </dd> 
<dt><b>-B, --blocks</b></dt> 
<dd>Number of blocks (4, 8, 12 or 16)  </dd>
</dl> <h2>AUTHOR</h2>
<p>Marcel Holtmann &lt;marcel@holtmann.org&gt;</p>

<p>This manual page was written by Nobuhiro Iwamatsu &lt;iwamatsu@debian.org&gt;, for the Debian project (but may be used by others).</p>
