---
title: "sane-epsonds(5)"
name: "sane-epsonds"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-epsonds/"
description: "sane-epsonds – SANE backend for EPSON ESC/I-2 scanners"
---

<p>sane-epsonds – SANE backend for EPSON ESC/I-2 scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-epsonds</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to Epson ESC/I-2 scanners.</p>
<p>Valid command line options and their syntax can be listed by using</p>

<p>scanimage --help -d epsonds</p>
<p>Not all devices support all options.</p>
<dl> 
<dt><i>Scan Mode</i></dt> 
<dd>The <b>--mode</b> switch selects the basic mode of operation of the scanner. Valid choices are Lineart, Gray and Color. The Lineart mode is black and white only, Gray will produce 256 levels of gray or more depending on the scanner and Color means 24 bit color mode or more depending on the scanner. Some scanners will internally use 36 bit color, their external interface however may only support 24 bits. <p>The <b>--depth</b> option selects the bit depth the scanner is using. This option is only available for scanners that support more than one bit depth. Older scanners will always transfer the image in 8bit mode. Newer scanners allow one to select either 8 bits, 12 or 14 bits per color channel. For a color scan this means an effective color depth of 36 or 42 bits over all three channels. The valid choices depend on the scanner model.</p> <p>The <b>--resolution</b> switch selects the resolution for a scan. Some EPSON scanners will scan in any resolution between the lowest and highest possible value. The list reported by the scanner can be displayed using the &quot;--help -d epson&quot; parameters to <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1).</p> <p>The geometry options <b>-l -t -x -y</b> control the scan area: <b>-l</b> sets the top left x coordinate, <b>-t</b> the top left y coordinate, <b>-x</b> selects the width and <b>-y</b> the height of the scan area. All parameters are specified in millimeters.</p> <p>The <b>--source</b> option selects the scan source. Valid options depend on the installed options. The default is &quot;Flatbed&quot;.</p> <p>The <b>--eject</b> option ejects the sheet in the ADF.</p> <p>The <b>--adf-mode</b> option select the ADF mode (simplex/duplex).</p>  </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration file <i>/etc/sane.d/epsonds.conf</i> specifies the device(s) that the backend will use. Possible connection types are:</p>
<dl> 
<dt><b>USB</b></dt> 
<dd>For not automatically detected USB scanners, their VENDOR and PRODUCT ID can be specified manually in the config file. More information about valid syntax for USB devices can be found in <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5).</dd> 
<dt><b>Network (not yet supported)</b></dt> 
<dd>Network scanners can be auto-discovered if <b>autodiscovery</b> is specified after <b>net</b> keyword. An IP address to connect to can also be used.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-epsonds.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-epsonds.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_EPSONDS</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. E.g., a value of 128 requests all debug output to be printed. Smaller levels reduce verbosity. Values around 11-16 will usually be enough for a bug report.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1), <b>xscanimage</b>(1), <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>The backend is written by Alessandro Zummo.</p>
