---
title: "sane-sm3840(5)"
name: "sane-sm3840"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-sm3840/"
description: "sane-sm3840 – SANE backend for Microtek scanners with SCAN08 USB chip"
---

<p>sane-sm3840 – SANE backend for Microtek scanners with SCAN08 USB chip</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-sm3840</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to some Microtek scanners with the SCAN08 USB chip.</p>
<p>There exist backends for Microtek scanners with SCSI command set. Refer to <b><a href="/docs/linux/man/5-sane-microtek/">sane-microtek</a></b>(5) and <b><a href="/docs/linux/man/5-sane-microtek2/">sane-microtek2</a></b>(5) for details.</p>
<p>There also exists a Microtek 3600 series driver, see <b><a href="/docs/linux/man/5-sane-sm3600/">sane-sm3600</a></b>(5) for details.</p>
<p>At present, the following scanners are known positively to work with this backend:</p>
 <pre>Vendor     Product ID:     Remark:
--------   --------------  -----------
Microtek   ScanMaker 3840  All modes OK
Microtek   ScanMaker 4800  All modes OK</pre> <p>If you own a Microtek scanner with the SCAN08 chip other than the ones listed above, it may or may not work with SANE. Feel free to contact the backend author (<i>earle@ziplabel.com</i>) to report results with scanners not on the list.</p>

 <h2>FRONTEND OPTIONS</h2>
<p>The following options are supported by the <b>sane-sm3840</b> driver:</p>
<dl> 
<dt><b>--mode color|gray|lineart|halftone</b></dt> 
<dd>Color or grayscale mode.  </dd> 
<dt><b>--resolution 150|300|600|1200</b></dt> 
<dd>Pixels per inch for scans.  </dd> 
<dt><b>--depth 8|16</b></dt> 
<dd>Note that the least significant bits of 16bpp mode may be noise.  </dd> 
<dt><b>--brightness 1..4096</b></dt> 
<dd>Higher numbers increase brightness of returned image.  </dd> 
<dt><b>--contrast 0.1..9.9</b></dt> 
<dd>Larger numbers decrease contrast of returned image.  </dd> 
<dt><b>--lamp-timeout 1..15</b></dt> 
<dd>Time in minutes until the lamp is turned off after a scan.  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>This backend does not support a configuration file right now.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-sm3840.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-sm3840.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).   </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_SM3840</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. E.g., a value of 128 requests all debug output to be printed. Smaller levels reduce verbosity. To see error messages on stderr set <b>SANE_DEBUG_SM3840</b> to 1.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-microtek/">sane-microtek</a></b>(5), <b><a href="/docs/linux/man/5-sane-microtek2/">sane-microtek2</a></b>(5), <b><a href="/docs/linux/man/5-sane-sm3600/">sane-sm3600</a></b>(5) <br/> <i>http://www.ziplabel.com/sm3840</i></p>
 <h2>AUTHOR</h2>
<p>Earle F. Philhower III &lt;<i>earle@ziplabel.com</i>&gt;</p>
