---
title: "sane-artec_eplus48u(5)"
name: "sane-artec_eplus48u"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-artec_eplus48u/"
description: "sane-artec_eplus48u – SANE backend for the scanner Artec E+ 48U and re-badged models"
---

<p>sane-artec_eplus48u – SANE backend for the scanner Artec E+ 48U and re-badged models</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-artec_eplus48u</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to several USB flatbed scanners using the GT6816 chipset like the Artec E+ 48U. These scanners have a contact image sensor (CIS).</p>
<p>A complete list of supported devices can be found on <i>http://www.sane-project.org/sane-supported-devices.html</i>.</p>
<p>This is ALPHA software. Especially if you test new or untested scanners, keep your hand at the scanner's plug and unplug it, if the head bumps at the end of the scan area.</p>
<p>If you own a scanner other than the ones mentioned on the list that works with this backend, please let us know this by sending the scanner's exact model name and the USB vendor and product ids (e.g. from <i>/proc/bus/usb/devices</i>, <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1) or syslog) to me. Even if the scanner's name is only slightly different from the models mentioned above, please let me know.</p> <h2>KERNEL ISSUES</h2>
<p>If libusb-0.1.6 or later is installed, this section can be skipped. The scanner should be found by <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1) without further actions. For setting permissions and general USB information look at <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5).</p>
<p>When you are using the scanner module, a Linux kernel 2.4.12 or newer is required.</p>
 <h2>FIRMWARE FILE</h2>
<p>You need a firmware file for your scanner. That's a small file containing software that will be uploaded to the scanner's memory. For the scanners mentioned above, it's usually named <i>Artec48.usb</i> or <i>1200.usb</i>. You can find it on the installation CD that was provided by the manufacturer, normally in the directory Win98, WinMe or similar. If the Windows-driver is installed on your computer, then you can also find the firmware file under c:\windows\system32\drivers.</p>
 <h2>CONFIGURATION</h2>
<p>The contents of the <i>artec_eplus48u.conf</i> file is a list of <i>usb</i> lines containing vendor and product ids that correspond to USB scanners. The file can also contain option lines. Empty lines and lines starting with a hash mark (#) are ignored. The scanners are autodetected by <i>usb vendor_id product_id</i> statements which are already included into <i>artec_eplus48u.conf .</i> &quot;vendor_id&quot; and &quot;product_id&quot; are hexadecimal numbers that identify the scanner.</p>
<p>Every <i>usb</i> section can have additional options.</p>
<dl> 
<dt><b>artecFirmwareFile /usr/share/sane/artec_eplus48u/Artec48.usb</b></dt> 
<dd>The path to the firmware file. This option is required.</dd> 
<dt><b>redGamma 1.0</b></dt> 
 
<dt><b>greenGamma 1.0</b></dt> 
 
<dt><b>blueGamma 1.0</b></dt> 
 
<dt><b>masterGamma 1.9</b></dt> 
<dd>These are the default gamma values. If you set the &quot;Defaults&quot; option with a frontend, then the gamma options are reset to the values specified here.</dd> 
<dt><b>redOffset 0x28</b></dt> 
 
<dt><b>greenOffset 0x2f</b></dt> 
 
<dt><b>blueOffset 0x2f</b></dt> 
 
<dt><b>redExposure 0xa7</b></dt> 
 
<dt><b>greenExposure 0x116</b></dt> 
 
<dt><b>blueExposure 0xdc</b></dt> 
<dd>These are the default values for offset and exposure time. You can change them (e.g. to speed up calibration) if you don't want to save the calibration data permanently.</dd> 
<dt><b>vendorString Artec</b></dt> 
 
<dt><b>modelString E+ 48U</b></dt> 
<dd>By default, the scanner is reported as &quot;Artec E+ 48U&quot;. If you don't like this, e.g. because you have an Tevion MD 9693, then change the options accordingly.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/local/etc/sane.d/artec_eplus48u.conf</i></dt> 
<dd>The backend configuration file (see also description of <b>SANE_CONFIG_DIR</b> below).</dd> 
<dt><i>/usr/local/lib/sane/libsane-artec_eplus48u.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/local/lib/sane/libsane-artec_eplus48u.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_CONFIG_DIR</b></dt> 
<dd>This environment variable specifies the list of directories that may contain the configuration file. On *NIX systems, the directories are separated by a colon (`:'), under OS/2, they are separated by a semi-colon (`;'). If this variable is not set, the configuration file is searched in two default directories: first, the current working directory (&quot;.&quot;) and then in <i>/etc/sane.d</i>. If the value of the environment variable ends with the directory separator character, then the default directories are searched after the explicitly specified directories. For example, setting <b>SANE_CONFIG_DIR</b> to &quot;/tmp/config:&quot; would result in directories <i>tmp/config</i>, <i>.</i>, and <i>/etc/sane.d</i> being searched (in this order).</dd> 
<dt><b>SANE_DEBUG_ARTEC_EPLUS48U</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. Higher debug levels increase the verbosity of the output. <p>Example: export SANE_DEBUG_ARTEC_EPLUS48U=3</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5)</p>
 <h2>AUTHOR</h2>
<p>Michael Herder. <br/> This backend is based on the gt68xx test-program written by Sergey Vlasov, Andreas Nowack, and David Stevenson. Thanks to everyone who tested the backend or reported bugs. <br/> This man page is based on man <b><a href="/docs/linux/man/5-sane-gt68xx/">sane-gt68xx</a></b>(5), written by Henning Meier-Geinitz.</p>
 <h2>BUGS</h2>
<p>This backend has been tested on Linux only. If you are using it on a different platform, please contact us.</p>
<p>Interpolation with 1200 dpi is weak.</p>
<p>Support for buttons is missing due to missing support in SANE.</p>
<p>Please contact us if you find a bug: <i>http://www.sane-project.org/bugs.html</i>.</p>
