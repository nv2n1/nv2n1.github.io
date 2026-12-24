---
title: "sane-hp3900(5)"
name: "sane-hp3900"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-hp3900/"
description: "sane-hp3900 – SANE backend for RTS8822 chipset based scanners"
---

<p>sane-hp3900 – SANE backend for RTS8822 chipset based scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-hp3900</b> library implements a SANE (Scanner Access Now Easy) backend that provides access at least to the following USB flatbed scanners:</p>
 <pre>Model:                     Chipset:
------                     --------
HP ScanJet 3800            RTS8822BL-03A
HP ScanJet 3970            RTS8822L-01H
HP ScanJet 4070 Photosmart RTS8822L-01H
HP ScanJet 4370            RTS8822L-02A
HP ScanJet G2710           RTS8822BL-03A
HP ScanJet G3010           RTS8822L-02A
HP ScanJet G3110           RTS8822L-02A
UMAX Astra 4900/4950       RTS8822L-01H *
BenQ 5550                  RTS8823L-01E *</pre> <p>More details can be found on the <b><a href="/docs/linux/man/5-sane-hp3900/">sane-hp3900</a></b>(5) backend homepage <i>http://sourceforge.net/projects/hp3900-series/</i>.</p>
<p>This is ALPHA software. Keep your hand at the scanner's plug and unplug it, if scanner does not start to scan. See also the <b>BUGS</b> section.</p>
<p>If you own a scanner other than the ones listed above that works with this backend, please let us know this by sending the scanner's exact model name and the USB vendor and device ids (e.g. from <i>/proc/bus/usb/devices</i>, <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1) or syslog) to us. Even if the scanner's name is only slightly different from the models mentioned above, please let us know.</p> <h2>CONFIGURATION</h2>
<p>The contents of the <i>hp3900.conf</i> file is a list of usb lines containing vendor and product ids that correspond to USB scanners. The file can also contain the names of device files that correspond to an HP 39XX scanner. Empty lines and lines starting with a hash mark (#) are ignored. The scanners are autodetected by <b>usb vendor_id product_id</b> statements which are already included into <i>hp3900.conf</i>. &quot;vendor_id&quot; and &quot;product_id&quot; are hexadecimal numbers that identify the scanner. If autodetection does not work, add the device name of your scanner to the configuration file,</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/hp3900.conf</i></dt> 
<dd>The backend configuration file (see also description of <b>SANE_CONFIG_DIR</b> below).</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-hp3900.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-hp3900.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_CONFIG_DIR</b></dt> 
<dd>This environment variable specifies the list of directories that may contain the configuration file. On *NIX systems, the directories are separated by a colon (`:'), under OS/2, they are separated by a semi-colon (`;'). If this variable is not set, the configuration file is searched in two default directories: first, the current working directory (<i>.</i>) and then in <i>/etc/sane.d</i>. If the value of the environment variable ends with the directory separator character, then the default directories are searched after the explicitly specified directories. For example, setting <b>SANE_CONFIG_DIR</b> to &quot;/tmp/config:&quot; would result in directories <i>tmp/config</i>, <i>.</i>, and <i>/etc/sane.d</i> being searched (in this order).</dd> 
<dt><b>SANE_DEBUG_HP3900</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. Higher debug levels increase the verbosity of the output. <p>Example: export SANE_DEBUG_HP3900=4</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5), <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1), <br/> <i>http://sourceforge.net/projects/hp3900-series/</i> <br/> <i>http://jkdsoftware.dyndns.org/drupal/?q=es/books/151</i></p>
 <h2>AUTHOR</h2>
<p>Jonathan Bravo Lopez &lt;<i>jkdsoft@gmail.com</i>&gt;</p>
 <h2>BUGS</h2>
<p>Scanning is only tested with Linux/ix86/gcc. Be careful when testing on other operating systems and especially on big-endian platforms. The scanner may get wrong data.</p>
