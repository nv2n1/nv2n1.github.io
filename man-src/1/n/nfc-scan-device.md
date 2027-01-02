---
title: "nfc-scan-device(1)"
name: "nfc-scan-device"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nfc-scan-device/"
description: "nfc-scan-device – Scan NFC devices"
---

<p>nfc-scan-device – Scan NFC devices</p> <h2>SYNOPSIS</h2>
<pre><code>nfc-scan-device [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>nfc-scan-device</b> is a utility for listing any available device compliant with libnfc. It can optionnally display device's capabilities.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Tells <i>nfc-scan-device</i> to be verbose and display detailed information about the devices found.</dd> 
<dt><b>-i</b></dt> 
<dd>Tells <i>nfc-scan-device</i> to allow intrusive scan (eg. serial ports scan). This is equivalent to set environment variable LIBNFC_INTRUSIVE_SCAN to &quot;yes&quot;.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>For a SCL3711 device (in verbose mode):</p>
<p> <br/> - SCM Micro / SCL3711-NFC&amp;RW: <br/> pn53x_usb:002:017 <br/> chip: PN533 v2.7 <br/> initator mode modulations: ISO/IEC 14443A (106 kbps), FeliCa (424 kbps, 212 kbps), ISO/IEC 14443-4B (847 kbps, 424 kbps, 212 kbps, 106 kbps), Innovision Jewel (106 kbps), D.E.P. (424 kbps, 212 kbps, 106 kbps) <br/> target mode modulations: ISO/IEC 14443A (106 kbps), FeliCa (424 kbps, 212 kbps), D.E.P. (424 kbps, 212 kbps, 106 kbps)</p>
 <h2>BUGS</h2>
<p>Please report any bugs on the <b>libnfc</b> issue tracker at: <br/> <b>https://github.com/nfc-tools/libnfc/issues</b></p> <h2>LICENCE</h2>
<p><b>libnfc</b> is licensed under the GNU Lesser General Public License (LGPL), version 3. <br/> <b>libnfc-utils</b> and <b>libnfc-examples</b> are covered by the the BSD 2-Clause license.</p> <h2>AUTHORS</h2>
<p>Roel Verdult &lt;roel@libnfc.org&gt;, <br/> Romain Tartière &lt;romain@libnfc.org&gt;, <br/> Romuald Conty &lt;romuald@libnfc.org&gt;.</p>
<p>This manual page was written by Romuald Conty &lt;romuald@libnfc.org&gt;. It is licensed under the terms of the GNU GPL (version 2 or later).</p>
