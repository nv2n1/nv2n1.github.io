---
title: "sane-rts8891(5)"
name: "sane-rts8891"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-rts8891/"
description: "sane-rts8891 – SANE backend for rts8891 based scanners"
---

<p>sane-rts8891 – SANE backend for rts8891 based scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-rts8891</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to scanners based on the rts8891 ASIC.</p>
<p>The scanners that work with this backend are:</p>
 <pre>   Vendor Model           status
----------------------  -----------
  Umax Astra 4400       untested
  Umax Astra 4450       untested
  HP scanjet 4000c      good
  HP scanjet 4470c      good</pre> <p>The options the backend supports can either be selected through command line options to programs like <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1) or through GUI elements in <b>xscanimage</b>(1) or <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1).</p>
<p>If you notice any strange behavior, please report to the backend maintainer or to the SANE mailing list.</p>
<p>Valid command line options and their syntax can be listed by using</p>

<p>scanimage --help -d rts8891</p>

<dl> 
<dt><b>Scan Mode Options</b></dt> 
 
<dt><b>--mode</b></dt> 
<dd>selects the basic mode of operation of the scanner. Valid choices are <i>Color</i>, <i>Gray</i> and <i>Lineart</i>. The default mode is <i>Color</i>. The <i>Lineart</i> mode is for black and white only (1 bit). <i>Gray</i> will produce 256 levels of gray (8 bits). <i>Color</i> mode allows for over 16 million different colors produced from 24 bits of color information.  </dd> 
<dt><b>--resolution</b></dt> 
<dd>selects the resolution for a scan. The horizontal and vertical resolutions are set by the value of this option. The scanner is capable of the following resolutions for the specified option value:</dd>
</dl>
 <pre>  Value   Hor. Resolution  Vert. Resolution
  -----   ---------------  -------------------
  75      75dpi            75dpi
  150     150dpi           150dpi
  300     300dpi           300dpi
  600     600dpi           600dpi
  1200    1200dpi          1200dpi</pre> 
<dl> 
<dt><b>--preview</b></dt> 
<dd>requests a preview scan. The resolution used for that scan is 75 dpi and the scan area and the scan mode are as specified through their options, or the default if not specified. The default value for preview mode is &quot;no&quot;.  </dd> 
<dt><b>--threshold</b></dt> 
<dd>selects the minimum-brightness to get a white point. The threshold is only used with Lineart mode scans. It is specified as a percentage in the range 0..100% (in steps of 1). The default value of the threshold option is 50.   </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration file <i>/etc/sane.d/rts8891.conf</i> contains the usb device ids of supported scanners (eg usb 0x043d 0x007c) and scanner configuration options. Empty lines and lines starting with a hash mark (#) are ignored.</p>
<p>The options supported are <b>allowsharing</b>, <b>modelnumber</b></p>
<p>Option</p>
<dl> 
<dt><b>allowsharing</b></dt> 
<dd>enables or not the sharing of the scanner between multiple frontends at the same time.</dd> 
<dt><b>modelnumber</b></dt> 
<dd>is used to force the reported model by the backend and is only useful in the case of a scanner which NVRAM has been erased.  </dd>
</dl> <pre>0 to report a HP4470c.
1 to report a HP4400c.
2 to report an Astra 4400.</pre>  <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-rts8891.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-rts8891.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_RTS8891 SANE_DEBUG_RTS8891_LOW SANE_DEBUG_RTS88XX_LIB</b></dt> 
<dd>If the library was compiled with debug support enabled, these environment variables control the debug level for this backend. E.g., a value of 255 requests all debug output to be printed. Smaller levels reduce verbosity.  </dd>
</dl> <h2>LIMITATIONS</h2>
<p>Scanners of the same model exist with different sensors, due to lack of data (ie USB logs) some sensors are better supported than others. At least 75 dpi mode is working for any model. Sharing the scanner between several frontends at the same time (allowsharing option) may not work on some USB controllers.</p>
<p>XPA is not (yet) supported.</p> <h2>BUGS</h2>
<p>No bugs currently known.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1), <b>xscanimage</b>(1), <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1), <b><a href="/docs/linux/man/7-sane/">sane</a></b>(7)</p>
 <h2>AUTHOR</h2>
<dl> 
<dt>This backend has been developed by Stéphane Voltz.</dt> 
<dd><i>http://stef.dev.free.fr/sane/rts8891</i>  </dd>
</dl> <h2>CREDITS</h2>
<dl> 
<dt>Many thanks go to:</dt> 
<dd>Laurent Fournier who donated me a HP4470c. Vladimir Sysoev and &quot;TheUnruly Squash&quot; for the time they spent recording USB activity and testing the experimental version on HP4400 models.</dd>
</dl>
