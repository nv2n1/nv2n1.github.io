---
title: "sane-plustek(5)"
name: "sane-plustek"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-plustek/"
description: "sane-plustek – SANE backend for LM983[1/2/3] based USB flatbed scanners"
---

<p>sane-plustek – SANE backend for LM983[1/2/3] based USB flatbed scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-plustek</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to USB flatbed scanners based on National Semiconductor Merlin chipsets (LM9831, 9832 and 9833). If you're looking for parallel-port support for Plustek scanner please refer to the <b><a href="/docs/linux/man/5-sane-plustek_pp/">sane-plustek_pp</a></b>(5) backend.</p>
 <h2>SUPPORTED DEVICES</h2>
<p>The Backend is able to support USB scanner based on the National Semiconductor chipsets LM9831, LM9832 and LM9833. The following tables show various devices which are currently reported to work. If your Plustek scanner has another Product ID, then the device is <b>NOT</b> supported by this backend.</p>
<p>Vendor Plustek - ID: 0x07B3 <br/>
</p>
<pre>----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
OpticPro U12       LM9831  600x1200dpi 42bit 512Kb 0x0010
OpticPro UT12      LM9831  600x1200dpi 42bit 512Kb 0x0013
OpticPro UT12      LM9832  600x1200dpi 42bit 512Kb 0x0017
OpticPro UT16      LM9832  600x1200dpi 42bit 512Kb 0x0017
OpticPro U24       LM9831 1200x2400dpi 42bit   2Mb 0x0011
OpticPro U24       LM9832 1200x2400dpi 42bit   2Mb 0x0015
OpticPro UT24      LM9832 1200x2400dpi 42bit   2Mb 0x0017</pre>
<p>Vendor KYE/Genius - ID: 0x0458 <br/>
</p>
<pre>----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
Colorpage HR6 V2   LM9832  600x1200dpi 42bit 512Kb 0x2007
Colorpage HR6 V2   LM9832  600x1200dpi 42bit 512Kb 0x2008
Colorpage HR6A     LM9832  600x1200dpi 42bit 512Kb 0x2009
Colorpage HR7      LM9832  600x1200dpi 42bit 512Kb 0x2013
Colorpage HR7LE    LM9832  600x1200dpi 42bit 512Kb 0x2015
Colorpage HR6X     LM9832  600x1200dpi 42bit 512Kb 0x2016</pre>
<p>Vendor Hewlett-Packard - ID: 0x03F0 <br/>
</p>
<pre>----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
ScanJet 2100C      LM9831  600x1200dpi 42bit 512Kb 0x0505
ScanJet 2200C      LM9832  600x1200dpi 42bit 512Kb 0x0605</pre>
<p>Vendor Mustek - ID: 0x0400 <br/>
</p>
<pre>----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
BearPaw 1200       LM9831  600x1200dpi 42bit 512Kb 0x1000
BearPaw 1200       LM9832  600x1200dpi 42bit 512Kb 0x1001*
BearPaw 2400       LM9832 1200x2400dpi 42bit   2Mb 0x1001</pre><p>* see also description for model override switch below!</p><p>Vendor UMAX - ID: 0x1606 <br/>
</p>
<pre>----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
UMAX 3400          LM9832  600x1200dpi 42bit 512Kb 0x0050
UMAX 3400/3450     LM9832  600x1200dpi 42bit 512Kb 0x0060
UMAX 5400          LM9832 1200x2400dpi 42bit 512Kb 0x0160</pre>
<p>Vendor COMPAQ - ID: 0x049F <br/>
</p>
<pre>----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
S4-100             LM9832  600x1200dpi 42bit 512Kb 0x001A</pre>
<p>Vendor Epson - ID: 0x04B8 <br/>
</p>
<pre>----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
Perfection 1250    LM9832 1200x2400dpi 42bit 512Kb 0x010F
Perfection 1260    LM9832 1200x2400dpi 42bit 512Kb 0x011D</pre>
<p>Vendor CANON - ID: 0x04A9 <br/>
</p>
<pre>----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
CanoScan N650/656U LM9832  600x1200dpi 42bit 512Kb 0x2206
CanoScan N1220U    LM9832 1200x2400dpi 42bit 512Kb 0x2207
CanoScan D660U     LM9832  600x1200dpi 42bit 512Kb 0x2208
CanoScan N670/676U LM9833  600x1200dpi 48bit 512Kb 0x220D
CanoScan N1240U    LM9833 1200x2400dpi 48bit 512Kb 0x220E
CanoScan LIDE20    LM9833  600x1200dpi 48bit 512Kb 0x220D
CanoScan LIDE25    LM9833 1200x2400dpi 48bit 512Kb 0x2220
CanoScan LIDE30    LM9833 1200x2400dpi 48bit 512Kb 0x220E</pre>
<p>Vendor Syscan - ID: 0x0A82 <br/>
</p>
<pre>----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
Travelscan 662     LM9833  600x1200dpi 48bit 512Kb 0x6620
Travelscan 464     LM9833  600x1200dpi 48bit 512Kb 0x4600</pre>
<p>Vendor Portable Peripheral Co., Ltd. - ID: 0x0A53 <br/>
</p>
<pre>----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
Q-Scan USB001      LM9832   300x600dpi 42bit 512Kb 0x1000
Q-Scan USB201      LM9832   300x600dpi 42bit 512Kb 0x2000</pre>
<p>Vendor Visioneer - ID: 0x04A7 <br/>
</p>
<pre>----------------------------------------------------------
USB Model:         ASIC:  Properties:              Prod-ID
----------------------------------------------------------
Strobe XP100       LM9833  600x1200dpi 48bit 512Kb 0x0427</pre> <h2>OTHER PLUSTEK SCANNERS</h2>
<p>For parallelport device support see the <b><a href="/docs/linux/man/5-sane-plustek_pp/">sane-plustek_pp</a></b>(5) backend. <br/> The SCSI scanner OpticPro 19200S is a rebadged Artec AM12S scanner and is supported by the <b><a href="/docs/linux/man/5-sane-artec/">sane-artec</a></b>(5) backend. <br/> Only the National Semiconductor LM983[1/2/] based devices of Plustek are supported by this backend. Older versions of the U12, the UT12, the U1212 and U1248 (GrandTech chipset) are not supported.</p>

<pre>Model             Chipset    backend
------------------------------------
U1248             GrandTech  gt68xx
UT16B             GrandTech  gt68xx
OpticSlim 1200    GrandTech  gt68xx
OpticSlim 2400    GrandTech  gt68xx
U12                P98003     u12
UT12               P98003     u12
1212U              P98003     u12</pre><p>For a more complete and up to date list see: <i>http://www.sane-project.org/sane-supported-devices.html</i>.</p> <h2>CONFIGURATION</h2>
<p>To use your scanner with this backend, you need at least two entries in the configuration file <i>/etc/sane.d/plustek.conf</i></p> <p><i>[usb] vendor-id product-id</i> <br/> <i>device /dev/usbscanner</i></p> <p><i>[usb]</i> tells the backend, that the following devicename (here <i>/dev/usbscanner</i>) has to be interpreted as USB scanner device. If vendor- and product-id has not been specified, the backend tries to detect this by its own. If device is set to <i>auto</i> then the next matching device is used. <br/> The following options can be used for a default setup of your device. Most of them are also available through the frontend.</p>
<p><b>The Options:</b></p>
<p>option warmup t</p>
<p><i>t</i> specifies the warmup period in seconds, if set to -1, the automatic warmup function will be used</p>
<p>option lampOff t</p>
<p><i>t</i> is the time in seconds for switching off the lamps in standby mode</p>
<p>option lOffonEnd b</p>
<p><i>b</i> specifies the behaviour when closing the backend, 1 --&gt; switch lamps off, 0 --&gt; do not change lamp status</p>
<p>option mov m</p>
<p><i>m</i> is the model override switch. It works only with Mustek BearPaw devices.
</p><pre>m/PID |    0x1000    |    0x1001
------+--------------+--------------
  0   | BearPaw 1200 | BearPaw 2400
  1   |  no function | BearPaw 1200</pre> <p>option invertNegatives b</p>
<p><i>b</i> 0 --&gt; do not invert the picture during negative scans,
<br/>
1 --&gt; invert picture</p>
<p>option cacheCalData b</p>
<p><i>b</i> 0 --&gt; do not save calibration results,
<br/>
1 --&gt; save results of calibration in <i>~/.sane/</i> directory</p>
<p>option altCalibration b</p>
<p><i>b</i> 0 --&gt; use standard calibration routines,
<br/>
1 --&gt; use alternate calibration (only non Plustek devices, standard for CIS devices)</p>
<p>option skipFine b</p>
<p><i>b</i> 0 --&gt; perform fine calibration,
<br/>
1 --&gt; skip fine calibration (only non Plustek devices)</p>
<p>option skipFineWhite b</p>
<p><i>b</i> 0 --&gt; perform white fine calibration,
<br/>
1 --&gt; skip white fine calibration (only non Plustek devices)</p>
<p>option skipDarkStrip b</p>
<p><i>b</i> 0 --&gt; perform dark calibration, with enabled lamp using the dark calibration strip of the scanner. If the scanner does not have such a strip, the alternative way is to switch off the lamp during this step.
<br/>
1 --&gt; always switch off the lamp for dark calibration, even a black strip is available</p>
<p>option skipCalibration b</p>
<p><i>b</i> 0 --&gt; perform calibration,
<br/>
1 --&gt; skip calibration (only non Plustek devices)</p>
<p>option enableTPA b</p>
<p><i>b</i> 0 --&gt; default behaviour, specified by the internal tables,
<br/>
1 --&gt; override internal tables and allow TPA mode (EPSON/UMAX only)</p>

<p>option posOffX x <br/> option posOffY y <br/> option tpaOffX x <br/> option tpaOffY y <br/> option negOffX x <br/> option negOffY y</p>
<p><i>x y</i> By using this settings, the user can adjust the given image positions. <b>Please note, that there's no internal range checking for</b> <b>this feature.</b></p>
<p>option posShadingY p <br/> option tpaShadingY p <br/> option negShadingY p</p>
<p><i>p</i> overrides the internal shading position. The values are in steps. <b>Please note, that there's no internal range checking for</b> <b>this feature.</b></p>
<p>option redGamma r <br/> option greenGamma g <br/> option blueGamma b <br/> option grayGamma gr</p>
<p><i>r g b gr</i></p><p>By using these values, the internal linear gamma table (r,g,b,gr = 1.0) can be adjusted.</p><p>option red_gain r <br/> option red_offset ro <br/> option green_gain g <br/> option green_offset go <br/> option blue_gain b <br/> option blue_offset bo</p>
<p><i>r g b ro go bo</i> These values can be used to set the gain and offset values of the AFE for each channel. The range is between 0 and 63. -1 means autocalibration.</p>

<p>See the <i>plustek.conf</i> file for examples.</p>
<p><b>Note:</b> <br/> You have to make sure, that the USB subsystem is loaded correctly and you have access to the device-node. For more details see <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5) manpage. You might use <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1) to check that you have access to your device.</p>
<p><b>Note:</b> <br/> If there's no configuration file, the backend defaults to <b>device auto</b></p>
 <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/plustek.conf</i></dt> 
<dd>The backend configuration file</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-plustek.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-plustek.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_CONFIG_DIR</b></dt> 
<dd>This environment variable specifies the list of directories that may contain the configuration file. On *NIX systems, the directories are separated by a colon (`:'), under OS/2, they are separated by a semi-colon (`;'). If this variable is not set, the configuration file is searched in two default directories: first, the current working directory (&quot;.&quot;) and then in <i>/etc/sane.d</i>. If the value of the environment variable ends with the directory separator character, then the default directories are searched after the explicitly specified directories. For example, setting <b>SANE_CONFIG_DIR</b> to &quot;/tmp/config:&quot; would result in directories <i>tmp/config</i>, <i>.</i>, and <i>/etc/sane.d</i> being searched (in this order).</dd> 
<dt><b>SANE_DEBUG_PLUSTEK</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. Higher debug levels increase the verbosity of the output. <p>Example: export SANE_DEBUG_PLUSTEK=10</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5), <b><a href="/docs/linux/man/5-sane-u12/">sane-u12</a></b>(5), <b><a href="/docs/linux/man/5-sane-gt68xx/">sane-gt68xx</a></b>(5), <b><a href="/docs/linux/man/5-sane-mustek_pp/">sane-mustek_pp</a></b>(5), <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1) <br/> <i>/usr/share/doc/libsane/plustek/Plustek-USB.changes</i></p>
 <h2>CONTACT AND BUG-REPORTS</h2>
<p>Please send any information and bug-reports to: <br/> <b>SANE Mailing List</b></p>
<p>Additional info and hints can be obtained from our mailing-List archive at: <i>http://www.sane-project.org/mailing-lists.html</i>.</p>
<p>To obtain debug messages from the backend, please set the environment-variable <b>SANE_DEBUG_PLUSTEK</b> before calling your favorite SANE frontend (e.g. <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1)):</p>
<p><i>export SANE_DEBUG_PLUSTEK=20 ; scanimage</i></p>
<p>The value controls the verbosity of the output. Please note that values greater than 24 force the backend to output raw data files which could be rather large. The suffix of these files is &quot;.raw&quot;. For problem reports it should be enough the set the verbosity to 13.</p>
 <h2>KNOWN BUGS &amp; RESTRICTIONS</h2>
<p>* The driver does not support these manic scalings up to 16 times the physical resolution. The only scaling is done on resolutions between the physical resolution of the CCD-/CIS-sensor and the stepper motor i.e. you have a 600x1200 dpi scanner and you are scanning using 800dpi, so scaling is necessary, because the sensor only delivers 600dpi but the motor is capable to perform 1200dpi steps.</p>
<p>* Plusteks' model policy is somewhat inconsistent. They sell technically different devices under the same product name. Therefore it is possible that some devices like the UT12 or U12 won't work - please check the model list above and compare the product-id to the one your device has.</p>
<p>* Negative/Slide scanning quality is poor.</p>
