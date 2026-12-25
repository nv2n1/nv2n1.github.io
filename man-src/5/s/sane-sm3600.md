---
title: "sane-sm3600(5)"
name: "sane-sm3600"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-sm3600/"
description: "sane-sm3600 – SANE backend for Microtek scanners with M011 USB chip"
---

<p>sane-sm3600 – SANE backend for Microtek scanners with M011 USB chip</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-sm3600</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to some Microtek scanners with the Toshiba M011 custom USB chip. This backend should be considered alpha.</p>
<p>There are also backends for Microtek scanners with SCSI command set. Refer to <b><a href="/docs/linux/man/5-sane-microtek/">sane-microtek</a></b>(5) and <b><a href="/docs/linux/man/5-sane-microtek2/">sane-microtek2</a></b>(5) for details.</p>
<p>At present, the following scanners are known positively to work with this backend:</p>
 <pre>Vendor     Product id:     Remark:
--------   --------------  -----------
Microtek   ScanMaker 3600  all modes ok
Microtek   ScanMaker 3700  reported to work
Microtek   ScanMaker 3750  reported to work</pre> <p>If you own a Microtek scanner with the M011 chip other than the ones listed above, it may or may not work with SANE!</p>
 <h2>FRONTEND OPTIONS</h2>
<p>This backend dynamically enables the options for the frontend, that are supported by the scanner dependent on the scanning-mode and other options. Unsupported options are disabled.</p>
<p>The following options are supported by the <b>sane-sm3600</b> backend: Color, grayscale, halftone and lineart scans. Also contrast, brightness, and gamma correction.</p>
 <h2>DEVICE NAMES</h2>
<p>This backend does not support device names in a standardized form.</p>
 <h2>CONFIGURATION</h2>
<p>This backend does not support a configuration file right now.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-sm3600.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-sm3600.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_SM3600</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. E.g., a value of 128 requests all debug output to be printed. Smaller levels reduce verbosity. To see error messages on stderr set <b>SANE_DEBUG_SM3600</b> to 1. <p>E.g. just say: <br/> export SANE_DEBUG_SM3600=5</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7)<b>,</b> <b><a href="/docs/linux/man/5-sane-microtek/">sane-microtek</a></b>(5), <b><a href="/docs/linux/man/5-sane-microtek2/">sane-microtek2</a></b>(5) <br/> <i>http://sm3600.sourceforge.net</i></p>
 <h2>AUTHOR</h2>
<p>Marian Eichholz &lt;<i>eichholz@computer.org</i>&gt; <br/> Glenn Ramsey &lt;<i>glenn@componic.com</i>&gt;</p>
