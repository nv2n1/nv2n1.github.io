---
title: "sane-u12(5)"
name: "sane-u12"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-u12/"
description: "sane-u12 – SANE backend for Plustek USB flatbed scanners, based on older parport designs"
---

<p>sane-u12 – SANE backend for Plustek USB flatbed scanners, based on older parport designs</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-u12</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to USB flatbed scanners based on Plusteks' ASIC 98003 (parallel-port ASIC) and a GeneSys Logics' USB-parport bridge chip.</p>
 <h2>SUPPORTED DEVICES</h2>
<p>The backend is able to support some early Plustek USB scanners that based their old parport design around the ASIC 98003 and other rebadged Plustek devices. The following tables will give you a short overview.</p>
<p>If your Plustek scanner has another Product ID, then the device is <b>NOT</b> supported by this backend.</p>
<p>Vendor Plustek - ID: 0x07B3 <br/>
</p>
<pre>----------------------------------------------------------
Model:                   Vendor-ID:       Product-ID:
----------------------------------------------------------
OpticPro U12             0x07B3           0x0001
OpticPro U1212           0x07B3           0x0001
OpticPro UT12            0x07B3           0x0001</pre>
<p>Vendor KYE/Genius <br/>
</p>
<pre>--------------------------------------------------------
USB Model:               Vendor-ID:       Product-ID:
--------------------------------------------------------
ColorPage Vivid III USB  0x07B3           0x0001
ColorPage HR6 V1         0x0458           0x2004</pre> <h2>CONFIGURATION</h2>
<p>To use your scanner with this backend, you need at least two entries in the configuration file <i>/etc/sane.d/u12.conf</i></p>

<p><i>[usb] vendor-id product-id</i>
<br/>
<i>device /dev/usbscanner</i></p>
<p><i>[usb]</i> tells the backend, that the following devicename (here <i>/dev/usbscanner</i>) has to be interpreted as USB scanner device. If vendor- and product-id has not been specified, the backend tries to detect this by its own. If device is set to <i>auto</i> then the next matching device is used.</p>
<p><b>The Options:</b></p>
<p>option warmup t</p>
<p><i>t</i> specifies the warmup period in seconds</p>
<p>option lampOff t</p>
<p><i>t</i> is the time in seconds for switching off the lamps in standby mode</p>
<p>option lOffonEnd b</p>
<p><i>b</i> specifies the behaviour when closing the backend, 1 --&gt; switch lamps off, 0 --&gt; do not change lamp status</p>

<p>See the <i>u12.conf</i> file for examples.</p>
<p><b>Note:</b> You have to make sure, that the USB subsystem is loaded correctly and you have access to the device-node. For more details see <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5) manpage. You might use <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1) to check that you have access to your device.</p>
<p><b>Note:</b> <br/> If there's no configuration file, the backend defaults to <b>device auto</b></p>
 <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/u12.conf</i></dt> 
<dd>The backend configuration file</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-u12.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-u12.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_CONFIG_DIR</b></dt> 
<dd>This environment variable specifies the list of directories that may contain the configuration file. On *NIX systems, the directories are separated by a colon (`:'), under OS/2, they are separated by a semi-colon (`;'). If this variable is not set, the configuration file is searched in two default directories: first, the current working directory (&quot;.&quot;) and then in <i>/etc/sane.d</i>. If the value of the environment variable ends with the directory separator character, then the default directories are searched after the explicitly specified directories. For example, setting <b>SANE_CONFIG_DIR</b> to &quot;/tmp/config:&quot; would result in directories <i>tmp/config</i>, <i>.</i>, and <i>/etc/sane.d</i> being searched (in this order).</dd> 
<dt><b>SANE_DEBUG_U12</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. Higher debug levels increase the verbosity of the output. <p>Example: export SANE_DEBUG_U12=10</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5), <b><a href="/docs/linux/man/5-sane-plustek/">sane-plustek</a></b>(5), <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1), <b>xscanimage</b>(1), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1) <br/> <i>/usr/share/doc/libsane/u12/U12.changes</i></p>
 <h2>CONTACT AND BUG-REPORTS</h2>
<p>Please send any information and bug-reports to: <br/> <b>SANE Mailing List</b></p>
<p>Additional info and hints can be obtained from our mailing-List archive at: <i>http://www.sane-project.org/mailing-lists.html</i>.</p>
<p>To obtain debug messages from the backend, please set the environment-variable <b>SANE_DEBUG_U12</b> before calling your favorite SANE frontend (e.g. <b>xscanimage</b>(1)):</p>
<p><i>export SANE_DEBUG_U12=20 ; xscanimage</i></p>
<p>The value controls the verbosity of the backend.</p>
 <h2>KNOWN BUGS &amp; RESTRICTIONS</h2>
<p>* The driver is in alpha state, so please don't expect too much!!!</p>
<p>* When using libusb, it might be, that the backend hangs. In that case, reconnect the scanner.</p>
