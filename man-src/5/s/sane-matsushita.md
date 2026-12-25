---
title: "sane-matsushita(5)"
name: "sane-matsushita"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-matsushita/"
description: "sane-matsushita – SANE backend for Panasonic KV-SS high speed scanners"
---

<p>sane-matsushita – SANE backend for Panasonic KV-SS high speed scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-matsushita</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to some Panasonic KV-SS high speed scanners. This backend is stable.</p>
<p>At present, the following scanners are known to work with this backend:</p>
 <pre>  Product id
--------------
   KV-SS25
   KV-SS25D
   KV-SS55EX (*)
   KV-S2025C (*)
   KV-S2045C (*)
   KV-S2065L (*)</pre> <p>(*) WARNING: None of the advanced options of these scanners are available (i.e. no color, no high resolution, no automatic cropping). Basically, the driver does no more than what it does for the KV-SS25. I don't have access to such scanners, and thus cannot add these options.</p>
<p>Other Panasonic high speed scanners may or may not work with that backend.</p>
<p>Valid command line options and their syntax can be listed by using:</p> <p><i>scanimage --help -d matsushita</i></p> 
<dl> 
<dt><b>Scan Mode</b></dt> 
 
<dt><b>--mode</b></dt> 
<dd>selects the basic mode of operation of the scanner.</dd> 
<dt><b>--resolution</b></dt> 
<dd>selects the resolution for a scan. Each model supports all or a subset of these resolutions: 100, 150, 200, 240, 300, 360, 400.</dd> 
<dt><b>--duplex</b></dt> 
<dd>indicates whether to scan both side of the sheet.</dd> 
<dt><b>--feeder-mode</b></dt> 
<dd>selects the number of pages to scan (one or until the tray is empty).  </dd> 
<dt><b>Geometry</b></dt> 
 
<dt><b>--paper-size A4|...|Legal|Letter [A4]</b></dt> 
<dd>selects the area to scan. It adjusts the <b>-l -t -x -y</b> options accordingly. It does not need to be the real size of the paper.  </dd> 
<dt><b>-l -t -x -y</b></dt> 
<dd>controls the scan area: -l sets the top left x coordinate, -t the top left y coordinate, -x selects the width and -y the height of the scan area. All parameters are specified in millimeters. It is possible to use the option <i>--paper-size</i> instead.  </dd> 
<dt><b>Enhancement</b></dt> 
 
<dt><b>--brightness</b></dt> 
<dd>controls the brightness of the acquired image. The value varies from 1 to 255, or less, depending on the scanner model.</dd> 
<dt><b>--contrast</b></dt> 
<dd>controls the contrast of the acquired image. Some models do not support that option.</dd> 
<dt><b>--automatic-threshold</b></dt> 
<dd>automatically sets brightness, contrast, white level, gamma, noise reduction and image emphasis. These options are not available when automatic-threshold is in use.</dd> 
<dt><b>--halftone-pattern</b></dt> 
<dd>sets the tonal gradation for the halftone mode. Pattern downloading is not implemented by the backend.</dd> 
<dt><b>--autoseparation</b></dt> 
<dd>provides automatic separation of text and images.</dd> 
<dt><b>--white-level</b></dt> 
<dd>indicates the source of the white base.</dd> 
<dt><b>--noise-reduction</b></dt> 
<dd>reduces the isolated dot noise. This option is not supported by all scanners.</dd> 
<dt><b>--image-emphasis</b></dt> 
<dd>sets the image emphasis. Some selection are not available on all scanners.</dd> 
<dt><b>--gamma</b></dt> 
<dd>sets the gamma curve. It is only valid for Gray modes, and is not available on all scanners. Gamma downloading is not implemented by the backend.   </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration file <i>/etc/sane.d/matsushita.conf</i> supports the device name to use (e.g. <i>/dev/scanner</i>) and the SCSI option to auto-detect the scanners supported.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-matsushita.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-matsushita.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).   </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_MATSUSHITA</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. E.g., a value of 128 requests all debug output to be printed. Smaller levels reduce verbosity.   </dd>
</dl> <h2>LIMITATIONS</h2>
<dl> 
<dt><b>Memory in the KV-SS 25</b></dt> 
<dd>The KV-SS 25 has not enough internal memory to scan a whole A4 page in duplex mode at high resolution. The frontend will return a memory error in that case. Apparently, the KV-SS 25D has not that problem.</dd> 
<dt><b>Pattern and gamma downloading</b></dt> 
<dd>The scanner, with the proper firmware, can download a halftone pattern and a gamma table. This is not implemented.</dd> 
<dt><b>Sub-areas</b></dt> 
<dd>The scanner can support up to 3 sub-areas on each side to define some more precise enhancement options. This is not implemented.</dd> 
<dt><b>Duplex mode</b></dt> 
<dd>The backend does not support the setting of different options for each side. The scan will occur with the same options (halftone pattern, brightness, image emphasis) for both sides.   </dd>
</dl> <h2>SCANNING EXAMPLE</h2>
<p>To date, the only frontend capable of using this scanner at full speed is <b><a href="/docs/linux/man/1-scanadf/">scanadf</a></b>(1).</p>
<p>A <b><a href="/docs/linux/man/1-scanadf/">scanadf</a></b>(1) command line would be:</p>
<p>scanadf -d matsushita --output-file scan%04d.pbm --start-count 0 --duplex --resolution 300 --feeder-mode=&quot;All pages&quot; --paper-size=&quot;A4&quot;</p>

 <h2>BUGS</h2>
<p>None known.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1), <b>xscanimage</b>(1), <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1), <b><a href="/docs/linux/man/7-sane/">sane</a></b>(7)</p>

 <h2>AUTHOR</h2>
<dl> 
<dt>The package is actively maintained by Frank Zago.</dt> 
<dd><i>http://www.zago.net/sane/#matsushita</i></dd>
</dl>
