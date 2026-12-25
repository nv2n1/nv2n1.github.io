---
title: "sane-teco3(5)"
name: "sane-teco3"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-teco3/"
description: "sane-teco3 – SANE backend for TECO / RELISYS scanners"
---

<p>sane-teco3 – SANE backend for TECO / RELISYS scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-teco3</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to some TECO SCSI flatbed scanners. This backend should be considered <b>alpha-quality</b> software! TECO scanners are sold under various brands like RELYSIS, PIOTECH, TRUST. This backend may or may not support yours.</p>
<p>The scanners that should work with this backend are:</p>
 <pre>  Vendor Model                 TECO model   status
  ---------------------------  ----------  ----------
  Relisys Scorpio                VM3552     tested
  Plustek OpticPro 2400SP        VM3552     untested
  PIOTECH Splendeur 3024         VM3552     tested
  Trust Imagery 2400 SP          VM3552     tested
  Trust Imagery 4800 SP+         VM3552     tested
  Trust Imagery 9600 SP          VM3552     untested</pre> <p>The TECO VM number can usually be found at the back of the scanner. It is also part of the FCC ID.</p>
<p>The options the backend supports can either be selected through command line options to programs like <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1) or through GUI elements in <b>xscanimage</b>(1) or <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1).</p>
<p>If you have any success with a scanner not listed here, or if you notice any strange behavior, please report to the backend maintainer or to the SANE mailing list.</p>
 <h2>OPTIONS</h2>
<p>Valid command line options and their syntax can be listed by using:</p>

<p>scanimage --help -d teco3</p>

<dl> 
<dt><b>Scan Mode</b></dt> 
 
<dt><b>--mode Black &amp; White|Grayscale|Color</b></dt> 
<dd>Selects the basic mode of operation of the scanner. The <i>Black &amp; White</i> mode is black and white only (1 bit). <i>Grayscale</i> will produce 256 levels of gray (8 bits). <i>Color</i> will produce a 24-bit color image.  </dd> 
<dt><b>--resolution 1..1200</b></dt> 
<dd>Selects the resolution for a scan. The scanner can do all resolutions between 1 and 1200, in increments of 1.  </dd> 
<dt><b>--preview</b></dt> 
<dd>Requests a preview scan. The resolution used for that scan is 22 dpi and the scan area is the maximum allowed. The scan mode is user selected. The default is &quot;no&quot;.  </dd> 
<dt><b>Geometry options</b></dt> 
 
<dt><b>-l -t -x -y</b></dt> 
<dd>Control the scan area: <b>-l</b> sets the top left x coordinate, <b>-t</b> the top left y coordinate, <b>-x</b> selects the width and <b>-y</b> the height of the scan area. All parameters are specified in millimeters by default.  </dd>
</dl> <h2>OPTIONS FOR COLOR MODE ONLY</h2>
<dl> 
<dt><b>--custom-gamma</b></dt> 
<dd>Allows the user to specify a gamma table (see the next 3 parameters).  </dd> 
<dt><b>--red-gamma-table</b></dt> 
<dd>Can be used to download a user defined gamma table for the red channel. The table must be 1024 bytes long.  </dd> 
<dt><b>--green-gamma-table</b></dt> 
<dd>Can be used to download a user defined gamma table for the green channel. The table must be 1024 bytes long.  </dd> 
<dt><b>--blue-gamma-table</b></dt> 
<dd>Can be used to download a user defined gamma table for the blue channel. The table must be 1024 bytes long.   </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration file <i>/etc/sane.d/teco3.conf</i> supports only one item: the device name to use (eg <i>/dev/scanner</i>).</p>

 <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-teco3.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-teco3.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).   </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_TECO3</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. E.g., a value of 128 requests all debug output to be printed. Smaller levels reduce verbosity.   </dd>
</dl> <h2>LIMITATIONS</h2>
<p>The windows TWAIN driver has many more options than this SANE backend. However they are only software adjustments. This backend only implements what the scanner can support.</p>

 <h2>BUGS</h2>
<p>Not much.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1), <b>xscanimage</b>(1), <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1), <b><a href="/docs/linux/man/7-sane/">sane</a></b>(7)</p>

 <h2>AUTHOR</h2>
<dl> 
<dt>The package is actively maintained by Frank Zago.</dt> 
<dd><i>http://www.zago.net/sane/#teco3</i></dd>
</dl>
