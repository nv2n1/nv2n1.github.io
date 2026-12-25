---
title: "sane-ma1509(5)"
name: "sane-ma1509"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-ma1509/"
description: "sane-ma1509 – SANE backend for Mustek BearPaw 1200F USB scanner"
---

<p>sane-ma1509 – SANE backend for Mustek BearPaw 1200F USB scanner</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-ma1509</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to the Mustek BearPaw 1200F USB flatbed scanner. This scanner is based on the MA-1509 chipset. Other scanners that use this chip (if they exist) may also work.</p>
<p>This backend is ALPHA software. Be careful and remove the power plug immediately if your hear unusual noises.</p>
<p>More details can be found on the <b>sane-ma1509</b> backend homepage <i>http://www.meier-geinitz.de/sane/ma1509-backend/</i>.</p>
<p>Other Mustek USB scanners are supported by the <b><a href="/docs/linux/man/5-sane-mustek_usb/">sane-mustek_usb</a></b>(5), <b><a href="/docs/linux/man/5-sane-gt68xx/">sane-gt68xx</a></b>(5) and <b><a href="/docs/linux/man/5-sane-plustek/">sane-plustek</a></b>(5) backends.</p>
<p>This backend can only work with scanners that are already detected by the operating system. See <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5) for details.</p>
<p>If you own a scanner other than the Mustek BearPaw 1200F that works with this backend, please let me know this by sending the scanner's exact model name and the USB vendor and device ids (e.g. from <i>/proc/bus/usb/devices</i> or syslog) to me.</p>
 <h2>DEVICE NAMES</h2>
<p>This backend expects device names of the form:</p>

<p><i>special</i></p>
<p>Where <i>special</i> is a path-name for the special device that corresponds to a USB scanner. With Linux, such a device name could be <i>/dev/usb/scanner0</i> or <i>libusb:001:002</i>, for example.</p> <h2>CONFIGURATION</h2>
<p>The contents of the <i>ma1509.conf</i> file is a list of options and device names that correspond to Mustek BearPaw 1200F scanners. Empty lines and lines starting with a hash mark (#) are ignored.</p>
<p>Instead of using the device name, the scanner can be autodetected by <b>usb vendor_id product_id</b> statements which are already included into <i>ma1509.conf</i>. This is only supported with Linux 2.4.8 and higher and all systems that support libsub. &quot;vendor_id&quot; and &quot;product_id&quot; are hexadecimal numbers that identify the scanner. If this doesn't work, a device name must be placed in <i>ma1509.conf</i> as described above.</p>
<p>To set the time the lamp needs for warm-up, use <b>option</b> <b>warmup-time</b> in <i>ma1509.conf</i>. The time is given in seconds after the option. The default is 30 seconds.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/ma1509.conf</i></dt> 
<dd>The backend configuration file (see also description of <b>SANE_CONFIG_DIR</b> below).</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-ma1509.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-ma1509.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_CONFIG_DIR</b></dt> 
<dd>This environment variable specifies the list of directories that may contain the configuration file. On *NIX systems, the directories are separated by a colon (`:'), under OS/2, they are separated by a semi-colon (`;'). If this variable is not set, the configuration file is searched in two default directories: first, the current working directory (&quot;.&quot;) and then in <i>/etc/sane.d</i>. If the value of the environment variable ends with the directory separator character, then the default directories are searched after the explicitly specified directories. For example, setting <b>SANE_CONFIG_DIR</b> to &quot;/tmp/config:&quot; would result in directories <i>tmp/config</i>, <i>.</i>, and <i>/etc/sane.d</i> being searched (in this order).</dd> 
<dt><b>SANE_DEBUG_MA1509</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. Higher debug levels increase the verbosity of the output.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5), <b><a href="/docs/linux/man/5-sane-gt68xx/">sane-gt68xx</a></b>(5), <b><a href="/docs/linux/man/5-sane-plustek/">sane-plustek</a></b>(5), <b><a href="/docs/linux/man/5-sane-mustek_usb/">sane-mustek_usb</a></b>(5), <b><a href="/docs/linux/man/5-sane-mustek/">sane-mustek</a></b>(5), <b><a href="/docs/linux/man/5-sane-mustek_pp/">sane-mustek_pp</a></b>(5), <br/> <i>http://www.meier-geinitz.de/sane/ma1509-backend/</i></p>
 <h2>AUTHOR</h2>
<p>Henning Meier-Geinitz &lt;<i>henning@meier-geinitz.de</i>&gt;</p>
 <h2>BUGS</h2>
<p>Resolutions higher than 600 dpi don't work <br/> Transparency adapter and automatic document feeder is not supported yet <br/> No support for &quot;high-speed&quot; mode (jpeg)</p>
<p>More detailed bug information is available at the MA-1509 backend homepage <i>http://www.meier-geinitz.de/sane/ma1509-backend/</i>.</p>
