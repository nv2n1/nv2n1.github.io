---
title: "sane-hp3500(5)"
name: "sane-hp3500"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-hp3500/"
description: "sane-hp3500 – SANE backend for Hewlett-Packard ScanJet 3500 series scanners"
---

<p>sane-hp3500 – SANE backend for Hewlett-Packard ScanJet 3500 series scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-hp3500</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to the following Hewlett-Packard USB flatbed scanners:</p>

<p>ScanJet 3500C
<br/>
ScanJet 3530C
<br/>
ScanJet 3570C</p>
<p>If you own a scanner other than the ones listed above that works with this backend, please let us know this by sending the scanner's exact model name and the USB vendor and device ids (e.g. from <i>/proc/bus/usb/devices</i>, <b>sane-find-scanner (1)</b> or syslog) to us. Even if the scanner's name is only slightly different from the models mentioned above, please let us know.</p> <h2>CONFIGURATION</h2>
<p>None required.</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-hp3500.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-hp3500.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>SANE_DEBUG_HP3500</b> If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. Higher debug levels increase the verbosity of the output.</p>
<p>Example: export SANE_DEBUG_HP3500=4</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5), <br/> <i>http://projects.troy.rollo.name/rt-scanners/</i></p>
 <h2>AUTHOR</h2>
<p>Troy Rollo &lt;<i>sane@troy.rollo.name</i>&gt;</p>
