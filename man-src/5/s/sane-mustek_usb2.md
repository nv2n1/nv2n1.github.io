---
title: "sane-mustek_usb2(5)"
name: "sane-mustek_usb2"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-mustek_usb2/"
description: "sane-mustek_usb2 – SANE backend for SQ113 based USB flatbed scanners"
---

<p>sane-mustek_usb2 – SANE backend for SQ113 based USB flatbed scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-mustek_usb2</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to USB flatbed scanners based on the Service &amp; Quality SQ113 chipset. At the moment, only the Mustek BearPaw 2448 TA Pro is supported. It's planned to add support for other scanners that are based on the SQ113 and maybe SQ11 chip. For more details, see the <b>sane-mustek_usb2</b> backend homepage: <i>http://www.meier-geinitz.de/sane/mustek_usb2-backend/</i>.</p>
<p>This is BETA software. Especially if you test new or untested scanners, keep your hand at the scanner's plug and unplug it, if the head bumps at the end of the scan area.</p>
<p>If you own a scanner other than the ones listed on the mustek_usb2 homepage that works with this backend, please let me know this by sending the scanner's exact model name and the USB vendor and device ids (e.g. from <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1) or syslog) to me. Even if the scanner's name is only slightly different from the models already listed as supported, please let me know.</p> <h2>LIBUSB ISSUES</h2>
<p>Please use libusb-0.1.8 or later. Without libusb or with older libusb versions all kinds of trouble can be expected. The scanner should be found by <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1) without further actions. For setting permissions and general USB information, look at <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5).</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-mustek_usb2.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-mustek_usb2.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_MUSTEK_USB2</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. Higher debug levels increase the verbosity of the output. <p>Example: export SANE_DEBUG_MUSTEK_USB2=4</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5), <b><a href="/docs/linux/man/5-sane-plustek/">sane-plustek</a></b>(5), <b><a href="/docs/linux/man/5-sane-ma1509/">sane-ma1509</a></b>(5), <b><a href="/docs/linux/man/5-sane-mustek_usb/">sane-mustek_usb</a></b>(5), <b><a href="/docs/linux/man/5-sane-mustek/">sane-mustek</a></b>(5), <b><a href="/docs/linux/man/5-sane-mustek_pp/">sane-mustek_pp</a></b>(5), <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1)</p>
<p><i>/usr/share/doc/libsane/mustek_usb2/mustek_usb2.CHANGES</i> <br/> <i>http://www.meier-geinitz.de/sane/mustek_usb2-backend/</i></p>
 <h2>AUTHOR</h2>
<p>The driver has been written Roy Zhou, Jack Xu, and Vinci Cen from Mustek. <br/> Adjustments to SANE by Henning Meier-Geinitz.</p>
 <h2>BUGS</h2>
<p>Please contact me if you find a bug or missing feature: &lt;<i>henning@meier-geinitz.de</i>&gt;. <br/> Please send a debug log if your scanner isn't detected correctly (see <b>SANE_DEBUG_MUSTEK_USB2</b> above).</p>
