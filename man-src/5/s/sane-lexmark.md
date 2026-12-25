---
title: "sane-lexmark(5)"
name: "sane-lexmark"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-lexmark/"
description: "sane-lexmark – SANE backend for Lexmark X1100/X1200 Series scanners"
---

<p>sane-lexmark – SANE backend for Lexmark X1100/X1200 Series scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-lexmark</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to the scanner part of Lexmark X1100/X1200 AIOs. This backend should be considered <b>beta-quality</b> software!</p>
<p>The scanners that should work with this backend are:</p>
 <pre>   Vendor Model           status
----------------------  -----------
  Lexmark X74             good
  Lexmark X1110           untested
  Lexmark X1140           untested
  Lexmark X1150           good
  Lexmark X1170           good
  Lexmark X1180           good
  Lexmark X1185           complete
  Lexmark X12xx           good in USB1.1,
                          not fully tested in USB2.0
  Dell    A920            good</pre> <p>The options the backend supports can either be selected through command line options to programs like <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1) or through GUI elements in <b>xscanimage</b>(1) or <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1).</p>
<p>If you notice any strange behavior, please report to the backend maintainer or to the SANE mailing list.</p>
<p>Valid command line options and their syntax can be listed by using</p> <p>scanimage --help -d lexmark:usb:&lt;usb port&gt;</p> 
<dl> 
<dt><b>Scan Mode Options</b></dt> 
 
<dt><b>--mode</b></dt> 
<dd>selects the basic mode of operation of the scanner. Valid choices are <i>Color</i>, <i>Gray</i> and <i>Lineart</i>. The default mode is <i>Color</i>. The <i>Lineart</i> mode is black and white only (1 bit). <i>Gray</i> mode will produce 256 levels of gray (8 bits). <i>Color</i> mode allows for over 16 million different colors produced from 24 bits of color information.  </dd> 
<dt><b>--resolution</b></dt> 
<dd>selects the resolution for a scan. The horizontal and vertical resolutions are set by the value of this option. The scanner is capable of the following resolutions for the specified option value:</dd>
</dl>
 <pre>  Value   Hor. Resolution  Vert. Resolution
  -----   ---------------  -------------------
  75      75dpi            75dpi
  150     150dpi           150dpi
  300     300dpi           300dpi
  600     600dpi           600dpi
  1200    600dpi           1200dpi  (only for X11xx models with 'B2' sensor)</pre> 
<dl> 
<dt><b>--preview</b></dt> 
<dd>requests a preview scan. The resolution used for that scan is 75 dpi and the scan area and the scan mode are as specified through their options, or the default if not specified. The default value for preview mode is &quot;no&quot;.  </dd> 
<dt><b>--threshold</b></dt> 
<dd>selects the minimum-brightness to get a white point. The threshold is only used with Lineart mode scans. It is specified as a percentage in the range 0..100% (in steps of 1). The default value of the threshold option is 50.   </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration file <i>/etc/sane.d/lexmark.conf</i> contains only the usb device id (eg usb 0x043d 0x007c).</p>

 <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-lexmark.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-lexmark.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).   </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_LEXMARK</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. E.g., a value of 255 requests all debug output to be printed. Smaller levels reduce verbosity.</dd> 
<dt><b>SANE_DEBUG_LEXMARK_LOW</b></dt> 
<dd>Provides debug output for low level Lexmark functions.  </dd>
</dl> <h2>LIMITATIONS</h2>
<p>The windows TWAIN driver has many more options than this SANE backend. However they are only software adjustments. This backend only implements what the scanner can support. For instance, shading correction (vertical stripes due to sensor variation across its width) is done in software. Head park position is also detected by software. The data compression isn't supported for the X1200 series on USB 1.1, leading to slow scans.</p>
 <h2>BUGS</h2>
<p>No bugs currently known.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1), <b>xscanimage</b>(1), <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1), <b><a href="/docs/linux/man/7-sane/">sane</a></b>(7)</p>

 <h2>AUTHOR</h2>
<dl> 
<dt>The backend was originally written by Fred Odendaal.</dt> 
<dd><i>http://ca.geocities.com/freshshelf@rogers.com/</i></dd> 
<dt>The new version is currently developed by Stéphane Voltz.</dt> 
<dd><i>http://stef.dev.free.fr/sane/lexmark</i></dd> 
<dt>X74 support was written by Torsten Houwaart</dt> 
<dd>&lt;<i>ToHo@gmx.de</i>&gt;  </dd>
</dl> <h2>CREDITS</h2>
<dl> 
<dt>Many thanks go to:</dt> 
<dd>Julien Furgerot who lent me a Dell A920. Robert Price, Dani Ele and Dalai Felinto for the time they spent recording USB activity and testing the experimental version.</dd>
</dl>
