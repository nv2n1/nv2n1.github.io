---
title: "sane-leo(5)"
name: "sane-leo"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-leo/"
description: "sane-leo – SANE backend for LEO Technologies scanners"
---

<p>sane-leo – SANE backend for LEO Technologies scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-leo</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to some LEO SCSI flatbed scanners. This backend should be considered <b>beta-quality</b> software! LEO scanners were also sold under the Across Technologies brand.</p>
<p>The scanners that should work with this backend are:</p>
 <pre>   Vendor Model           status
----------------------  -----------
  Across FS-1130          tested
  LEO S3                  tested</pre> <p>The options the backend supports can either be selected through command line options to programs like <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1) or through GUI elements in <b>xscanimage</b>(1) or <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1).</p>
<p>If you have any strange behavior, please report to the backend maintainer or to the SANE mailing list.</p>
<p>Valid command line options and their syntax can be listed by using</p>
<p>scanimage --help -d leo</p>

<dl> 
<dt><b>Scan Mode</b></dt> 
 
<dt><b>--mode</b></dt> 
<dd>selects the basic mode of operation of the scanner. Valid choices are <i>Black &amp; White</i>, <i>Grayscale</i> and <i>Color</i>. The <i>Black &amp; White</i> mode is black and white only (1 bit). <i>Grayscale</i> mode will produce 256 levels of gray (8 bits). <i>Color</i> mode will produce a 24 bit color image.  </dd> 
<dt><b>--resolution</b></dt> 
<dd>selects the resolution for a scan. The scanner can do all resolutions between 1 and 300, in increments of 1.   </dd> 
<dt><b>Geometry options</b></dt> 
 
<dt><b>-l -t -x -y</b></dt> 
<dd>control the scan area: -l sets the top left x coordinate, -t the top left y coordinate, -x selects the width and -y the height of the scan area. All parameters are specified in millimeters by default.   </dd> 
<dt><b>Enhancement options</b></dt> 
 
<dt><b>--custom-gamma</b></dt> 
<dd>(grayscale and color mode only) allows the user to specify a gamma table (see the next 3 parameters).  </dd> 
<dt><b>--red-gamma-table</b></dt> 
<dd>(color mode only) can be used to download a user defined gamma table for the red channel. The table must be 256 bytes long.  </dd> 
<dt><b>--green-gamma-table</b></dt> 
<dd>(color mode only) can be used to download a user defined gamma table for the green channel. The table must be 256 bytes long.  </dd> 
<dt><b>--blue-gamma-table</b></dt> 
<dd>(color mode only) can be used to download a user defined gamma table for the blue channel. The table must be 256 bytes long.  </dd> 
<dt><b>--halftone</b></dt> 
<dd>(Black &amp; White only) select the halftone mask to use. Possible values are <i>Diamond</i>, <i>8x8 Coarse Fatting</i>, <i>8x8 Fine Fatting</i>, <i>8x8 Bayer</i> and <i>8x8 Vertical Line</i>.  </dd> 
<dt><b>--preview</b></dt> 
<dd>requests a preview scan. The resolution used for that scan is 28 dpi and the scan area is the maximum allowed. The scan mode is user selected. The default is &quot;no&quot;.   </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration file <i>/etc/sane.d/leo.conf</i> supports only one information: the device name to use (eg <i>/dev/scanner</i>).</p>

 <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-leo.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-leo.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).   </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_LEO</b></dt> 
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
<dd><i>http://www.zago.net/sane/#leo</i></dd>
</dl>
