---
title: "sane-teco1(5)"
name: "sane-teco1"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-teco1/"
description: "sane-teco1 – SANE backend for TECO / RELISYS scanners"
---

<p>sane-teco1 – SANE backend for TECO / RELISYS scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-teco1</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to some TECO SCSI flatbed scanners. This backend should be considered <b>beta-quality</b> software! TECO scanners are sold under various brands like RELISYS, PIOTECH, TRUST. This backend may or may not support yours.</p>
<p>The scanners that should work with this backend are:</p>
 <pre>   Vendor Model           TECO model      status
----------------------  --------------  -----------
  Relisys AVEC 2400        VM3520        tested
  Relisys AVEC 2412        VM3520+       tested
  Relisys AVEC 4800        VM4530        untested
  Relisys AVEC 4816        VM4530+       untested
  Relisys RELI 2400        VM3530        untested
  Relisys RELI 2412        VM3530+       tested
  Relisys RELI 2412        VM3530+       untested
  Relisys RELI 4816        VM4540        tested
  Relisys RELI 4830        VM4542        tested
  Relisys RELI 9600        VM6530        untested
  Relisys RELI 9612        VM6530*       untested
  Relisys RELI 9624        VM6530+       untested
  Relisys RELI 9630        VM6540        untested
  Relisys RELI DS15        VM3440        untested
  Relisys RELI DS6         VM3420        untested
  Dextra  DF-600P          VM3510        tested
  Dextra  DF-4830T         VM4542        untested
  Dextra  DF-1200T+        VM3530+       untested
  Dextra  DF-9624          VM6530+       untested</pre> <p>Note that the untested scanner will not be directly supported. You should contact the author for that.</p>
<p>The TECO VM number can usually be found at the back of the scanner. It is also part of the FCC ID. <i>sane-find-scanner -v</i> will also show the SCSI inquiry, and if it is a TECO scanner, the name will be there too.</p>
<p>The options the backend supports can either be selected through command line options to programs like <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1) or through GUI elements in <b>xscanimage</b>(1) or <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1).</p>
<p>If you have any success with a scanner not listed here, or if you notice any strange behavior, please report to the backend maintainer or to the SANE mailing list.</p>
<p>Valid command line options and their syntax can be listed by using:</p>

<p>scanimage --help -d teco1</p>

<dl> 
<dt><b>Scan Mode</b></dt> 
 
<dt><b>--mode Black &amp; White|Grayscale|Color</b></dt> 
<dd>Selects the basic mode of operation of the scanner. Valid choices are <i>Black &amp; White</i>, <i>Grayscale</i> and <i>Color</i>. <p>The <i>Black &amp; White</i> mode is for black and white only (1 bit). <i>Grayscale</i> will produce 256 levels of gray (8 bits). <i>Color</i> will produce a 24 bit color image.</p>  </dd> 
<dt><b>--resolution 1..600</b></dt> 
<dd>Selects the resolution for a scan. The scanner can do all resolutions between 1 and 600, in increments of 1.   </dd> 
<dt><b>Geometry options</b></dt> 
 
<dt><b>-l -t -x -y</b></dt> 
<dd>Controls the scan area: <b>-l</b> sets the top left x coordinate, <b>-t</b> the top left y coordinate, <b>-x</b> selects the width and <b>-y</b> the height of the scan area. All parameters are specified in millimeters by default.   </dd> 
<dt><b>Enhancement options</b></dt> 
 
<dt><b>--custom-gamma</b></dt> 
<dd>(color mode only) allows the user to specify a gamma table (see the next 3 parameters).  </dd> 
<dt><b>--red-gamma-table</b></dt> 
<dd>Can be used to download a user defined gamma table for the red channel. The table must be 256 bytes long. Color mode only.  </dd> 
<dt><b>--green-gamma-table</b></dt> 
<dd>Can be used to download a user defined gamma table for the green channel. The table must be 256 bytes long. Color mode only.  </dd> 
<dt><b>--blue-gamma-table</b></dt> 
<dd>Can be used to download a user defined gamma table for the blue channel. The table must be 256 bytes long. Color mode only.  </dd> 
<dt><b>--dither Line art|2x2|3x3|4x4 bayer|4x4 smooth|8x8 bayer|8x8 smooth|8x8 horizontal|8x8 vertical</b></dt> 
<dd>Select the dither mask to use. Black &amp; White only.   </dd> 
<dt><b>--preview</b></dt> 
<dd>Requests a preview scan. The resolution used is 22 dpi and the scan area is the maximum allowed. The scan mode is user selected. The default is &quot;no&quot;.   </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration file <i>/etc/sane.d/teco1.conf</i> supports only one item: the device name to use (eg <i>/dev/scanner</i>).</p>

 <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-teco1.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-teco1.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).   </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_TECO1</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. E.g., a value of 128 requests all debug output to be printed. Smaller levels reduce verbosity.   </dd>
</dl> <h2>LIMITATIONS</h2>
<p>The windows TWAIN driver has many more options than this SANE backend. However they are only software adjustments. This backend only implements what the scanner can support.</p>

 <h2>BUGS</h2>
<p>None known.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1), <b>xscanimage</b>(1), <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1), <b><a href="/docs/linux/man/7-sane/">sane</a></b>(7)</p>
 <h2>AUTHOR</h2>
<dl> 
<dt>The package is actively maintained by Frank Zago.</dt> 
<dd><i>http://www.zago.net/sane/#teco</i>  </dd>
</dl> <h2>CREDITS</h2>
<p>Thanks to Gerard Delafond for the VM4542 support. Thanks to Jean-Yves Simon for the VM3510 support.</p>
