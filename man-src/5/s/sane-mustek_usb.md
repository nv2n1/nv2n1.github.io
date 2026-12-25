---
title: "sane-mustek_usb(5)"
name: "sane-mustek_usb"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-mustek_usb/"
description: "sane-mustek_usb – SANE backend for Mustek USB flatbed scanners"
---

<p>sane-mustek_usb – SANE backend for Mustek USB flatbed scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-mustek_usb</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to Mustek USB flatbed scanners (including a clone from Trust). At present, the following scanners are known to work more or less with this backend:</p>

<p>Mustek 600 CU
<br/>
Mustek 1200 UB
<br/>
Mustek 1200 CU
<br/>
Mustek 1200 CU Plus
<br/>
Trust Compact Scan USB 19200
</p>
<p>More details can be found on the Mustek USB backend homepage <i>http://www.meier-geinitz.de/sane/mustek_usb-backend/</i>.</p>
<p>The Mustek BearPaw 1200 and 2400 scanners are supported by the plustek backend. See <b><a href="/docs/linux/man/5-sane-plustek/">sane-plustek</a></b>(5) for details. The Mustek BearPaw 1200F is supported by the MA-1509 backend. See <b><a href="/docs/linux/man/5-sane-ma1509/">sane-ma1509</a></b>(5) for details. Other Mustek USB scanners are supported by the gt68xx backend, see <b><a href="/docs/linux/man/5-sane-gt68xx/">sane-gt68xx</a></b>(5).</p>
<p>This backend can only work with scanners that are already detected by the operating system. See <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5) for details.</p>
<p>If you own a Mustek (or Trust) scanner other than the ones listed above that works with this backend, please let me know this by sending the scanner's exact model name and the USB vendor and device ids (e.g. from <i>/proc/bus/usb/devices</i> or syslog) to me.</p>
 <h2>DEVICE NAMES</h2>
<p>This backend expects device names of the form:</p>

<p><i>special</i></p>
<p>Where <i>special</i> is a path-name for the special device that corresponds to a USB scanner. With Linux, such a device name could be <i>/dev/usb/scanner0</i> or <i>/dev/usbscanner1</i>, for example.</p>
<p>For FreeBSD use <i>/dev/uscanner0</i>.</p>
 <h2>CONFIGURATION</h2>
<p>The contents of the <i>mustek_usb.conf</i> file is a list of options and device names that correspond to Mustek USB scanners. Empty lines and lines starting with a hash mark (#) are ignored. If a device name is placed in <i>mustek_usb.conf</i>, it must be followed by a line containing the keyword <b>option</b> and an option specifying the scanner type. The following options can be used: <b>600cu</b>, <b>1200cu</b>, <b>1200cu_plus</b>, <b>1200ub</b>. For the Trust Compact Scan USB 19200 use `option 1200ub'.</p>
<p>Instead of using the device name, the scanner can be autodetected by <b>usb vendor_id product_id</b> statements which are already included into <i>mustek_usb.conf</i>. This is only supported with Linux 2.4.8 and higher and all systems that support libusb. &quot;vendor_id&quot; and &quot;product_id&quot; are hexadecimal numbers that identify the scanner. If this doesn't work, a device name and the option specifying the scanner type must be placed in <i>mustek_usb.conf</i> as described above.</p>
<p>The global <b>option max_block_size</b> can be used to limit the amount of data acquired in one turn from the USB system. It may be worth trying, if USB errors occur.</p>
<p>A sample configuration file is shown below:</p>

<p># Comment
<br/>
option max_block_size 1024
<br/>
usb 0x055f 0x0001
<br/>
/dev/usb/scanner0
<br/>
option 600cu</p>
<p>The first line is ignored. The second line sets the buffer size to a maximum of 1024 bytes. The third line tries to autodetect a scanner with vendor id 0x055f and product id 0x0001 (Mustek 1200 CU). The fourth line tells the backend to attach to <i>/dev/usb/scanner0</i> and the fifth line specifies that <i>/dev/usb/scanner0</i> is a Mustek 600 CU.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/mustek_usb.conf</i></dt> 
<dd>The backend configuration file (see also description of <b>SANE_CONFIG_DIR</b> below).</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-mustek_usb.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-mustek_usb.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_CONFIG_DIR</b></dt> 
<dd>This environment variable specifies the list of directories that may contain the configuration file. On *NIX systems, the directories are separated by a colon (`:'), under OS/2, they are separated by a semi-colon (`;'). If this variable is not set, the configuration file is searched in two default directories: first, the current working directory (&quot;.&quot;) and then in <i>/etc/sane.d</i>. If the value of the environment variable ends with the directory separator character, then the default directories are searched after the explicitly specified directories. For example, setting <b>SANE_CONFIG_DIR</b> to &quot;/tmp/config:&quot; would result in directories <i>tmp/config</i>, <i>.</i>, and <i>/etc/sane.d</i> being searched (in this order).</dd> 
<dt><b>SANE_DEBUG_MUSTEK_USB</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. Higher debug levels increase the verbosity of the output.  <pre>Value  Description
0      no output
1      print fatal errors
2      print important messages
3      print non-fatal errors and less important messages
4      print all but debugging messages
5      print high level debugging messages
6      print medium level debugging messages
7      print low level debugging messages</pre> <p>Example: export SANE_DEBUG_MUSTEK_USB=4</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5), <b><a href="/docs/linux/man/5-sane-mustek/">sane-mustek</a></b>(5), <b><a href="/docs/linux/man/5-sane-mustek_pp/">sane-mustek_pp</a></b>(5), <b><a href="/docs/linux/man/5-sane-plustek/">sane-plustek</a></b>(5), <b><a href="/docs/linux/man/5-sane-gt68xx/">sane-gt68xx</a></b>(5), <b><a href="/docs/linux/man/5-sane-ma1509/">sane-ma1509</a></b>(5) <br/> <i>/usr/share/doc/libsane/mustek_usb/mustek_usb.CHANGES</i>, <br/> <i>/usr/share/doc/libsane/mustek_usb/mustek_usb.TODO</i> <br/> <i>http://www.meier-geinitz.de/sane/mustek_usb-backend/</i></p>
 <h2>AUTHOR</h2>
<p>Henning Meier-Geinitz &lt;<i>henning@meier-geinitz.de</i>&gt; <br/> This backend is based on the Mustek 1200ub backend from Mustek, maintained by Tom Wang.</p>
 <h2>BUGS</h2>
<p>These devices have a hardware bug: Once data is written to them, they can't be reset (toggle = DATA0). That means, any operation that tries to reset the device will result in running into timeouts.</p>
<p>In earlier versions this backend failed when it was loaded the second time in some configurations. The only choice was to replug the scanner in this case. The backend uses a workaround for that bug now but it's only tested on Linux. Reports for other operating systems are appreciated.</p>

<p>More detailed bug information is available at the Mustek backend homepage <i>http://www.meier-geinitz.de/sane/mustek_usb-backend/</i>.</p>
