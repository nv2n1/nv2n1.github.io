---
title: "sane-hpljm1005(5)"
name: "sane-hpljm1005"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-hpljm1005/"
description: "sane-hpljm1005 – SANE backend for Hewlett-Packard LaserJet M1005 MFP Scanner"
---

<p>sane-hpljm1005 – SANE backend for Hewlett-Packard LaserJet M1005 MFP Scanner</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-hpljm1005</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to the following Hewlett-Packard scanner:</p>

<p>LaserJet M1005</p>
<p>If you own a scanner other than the ones listed above that works with this backend, please let us know this by sending the scanner's exact model name and the USB vendor and device ids (e.g. from <i>/proc/bus/usb/devices</i>, <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1) or syslog) to us. Even if the scanner's name is only slightly different from the models mentioned above, please let us know.</p> <h2>CONFIGURATION</h2>
<p>None required.</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-hpljm1005.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-hpljm1005.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_HPLJM1005</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. Higher debug levels increase the verbosity of the output. <p>There is not currently a great deal of diagnostic output, it being mainly confined to error conditions.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5), <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>Philippe Rétornaz &lt;<i>couriousous@mandriva.org</i>&gt;</p>
