---
title: "sane-teco2(5)"
name: "sane-teco2"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-teco2/"
description: "sane-teco2 – SANE backend for TECO / RELISYS scanners"
---

<p>sane-teco2 – SANE backend for TECO / RELISYS scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-teco2</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to some TECO SCSI flatbed scanners. This backend should be considered <b>beta-quality</b> software! TECO scanners are sold under various brands like Mustek, Relisys, Piotech, Primax, TRUST. This backend may or may not support yours.</p>
<p>The scanners that should work with this backend are:</p>
 <pre>   Vendor Model               TECO model      status
--------------------------- --------------  -----------
  Mustek ScanMagic 4830S      VM3575         untested
  Primax Jewel 4800           VM356A         good
  Primax Profi 9600           VM6575         basic
  Primax Profi 19200          VM6586         good
  Relisys APOLLO Express 3    VM356A         basic
  Relisys APOLLO Express 6    VM6565         good
  Relisys APOLLO Express 12   ?              untested
  Relisys AVEC II S3          VM3564         good
  Relisys AVEC Super 3        VM3575         basic
  Relisys SCORPIO Pro         VM6575         good
  Relisys SCORPIO Pro-S       VM6586         untested
  Relisys SCORPIO Super 3     VM3575         good</pre> <p>For all these scanners, lineart and gray mode work well. However, most of them do not support more than a handful of resolutions in color mode. See the backend home page (under AUTHOR) for the exact status of each scanner.</p>
<p>Note that the untested scanner will not be directly supported. You should contact the author for that.</p>
<p>The TECO VM number can usually be found at the back of the scanner. It is also part of the FCC ID.</p>
<p>The options the backend supports can either be selected through command line options to programs like <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1) or through GUI elements in <b>xscanimage</b>(1), <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1), <b>quiteinsane</b>(1) or <b>kooka</b>(1).</p>
<p>If you have any success with a scanner not listed here, or if you notice any strange behavior, please report to the backend maintainer or to the SANE mailing list.</p>
 <h2>OPTIONS</h2>
<p>Valid command line options and their syntax can be listed by using:</p>

<p>scanimage --help -d teco2</p>

<dl> 
<dt><b>Scan Mode</b></dt> 
 
<dt><b>--mode Lineart|Gray|Color</b></dt> 
<dd>selects the basic mode of operation of the scanner. The <i>Lineart</i> mode is black and white only (1 bit). <i>Gray</i> mode will produce 256 levels of gray (8 bits). <i>Color</i> will produce a 24 bits color image.  </dd> 
<dt><b>--resolution 1..600</b></dt> 
<dd>Selects the resolution for a scan. The scanner can do all resolutions between 1 and 600, in increments of 1, for <i>Lineart</i> and <i>Gray</i>. For <i>Color</i>, a restricted set of resolutions are available. <p><b>Note:</b> All values with vertical resolution in dpi &gt; 300 (300 x 600) or 600 (600 x 1200) result in a wrong proportion for the scan. The proportion can be adjusted with the following <b><a href="/docs/linux/man/1-convert/">convert</a></b>(1) command from imagemagick: <br/> <i>convert -geometry (dpi/max_xdpi * 100%)x100%</i> <br/> max_xdpi is for the vm3575 constant with 300 dpi e.g. 600dpi adjust with: convert -geometry 200%x100%</p>  </dd> 
<dt><b>--preview</b></dt> 
<dd>requests a preview scan. The resolution used for that scan is 50 dpi (for VM356A and VM6575 75 dpi) and the scan area is the maximum allowed. The scan mode is user selected. The default is &quot;no&quot;.  </dd> 
<dt><b>Geometry options</b></dt> 
 
<dt><b>-l, -t, -x, -y</b></dt> 
<dd>Control the scan area: <b>-l</b> sets the top left x coordinate, <b>-t</b> the top left y coordinate, <b>-x</b> selects the width and <b>-y</b> the height of the scan area. All parameters are specified in millimeters by default.   </dd> 
<dt><b>Enhancement options</b></dt> 
 
<dt><b>--custom-gamma (no custom gamma option for the VM3564 and VM356A)</b></dt> 
<dd>(color mode only) allows the user to specify a gamma table (see the next 3 parameters).  </dd>
</dl> <h2>OPTIONS FOR COLOR MODE</h2>
<p>These options are valid for scan mode <i>Color</i> only.</p>

<dl> 
<dt><b>--red-gamma-table</b></dt> 
<dd>Can be used to download a user defined gamma table for the red channel. The table must be 256 bytes long.  </dd> 
<dt><b>--green-gamma-table</b></dt> 
<dd>Can be used to download a user defined gamma table for the green channel. The table must be 256 bytes long.  </dd> 
<dt><b>--blue-gamma-table</b></dt> 
<dd>Can be used to download a user defined gamma table for the blue channel. The table must be 256 bytes long.  </dd>
</dl> <h2>OPTIONS ONLY FOR VM3564, VM356A, VM3575 and VM6575</h2>
<p>These options are only available for VM3564, VM356A, VM3575 and VM6575 models.</p>
<dl> 
<dt><b>--white-level-r 0..64</b></dt> 
<dd>Selects what red radiance level should be considered &quot;white&quot;, when scanning some sheets by changing the calibration value loaded into the scanner. Scale 0..64 in steps of 1.  </dd> 
<dt><b>--white-level-g 0..64</b></dt> 
<dd>Selects what green radiance level should be considered &quot;white&quot;, when scanning some sheets by changing the calibration value loaded into the scanner. Scale 0..64 in steps of 1.  </dd> 
<dt><b>--white-level-b 0..64</b></dt> 
<dd>Selects what blue radiance level should be considered &quot;white&quot;, when scanning some sheets by changing the calibration value loaded into the scanner. Scale 0..64 in steps of 1.   </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration file <i>/etc/sane.d/teco2.conf</i> supports only one item: the device name to use (eg <i>/dev/scanner</i>).</p>

 <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-teco2.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-teco2.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).   </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_TECO2</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. E.g., a value of 128 requests all debug output to be printed. Smaller levels reduce verbosity.</dd> 
<dt><b>SANE_TECO2_CAL_ALGO</b></dt> 
<dd>Either 0 or 1. Selects the algorithm for the calibration. A value of 1 seems to give better scans on the VM356A, VM3575. Feedback on it is welcome. For VM3564, VM356A, VM3575, VM6575 default 1. For other supported types default 0.   </dd>
</dl> <h2>LIMITATIONS</h2>
<p>The windows TWAIN driver has many more options than this SANE backend. However they are only software adjustments. This backend only implements what the scanner can support.</p>

 <h2>BUGS</h2>
<p>Plenty. Parts of this backend are still under development.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1), <b>xscanimage</b>(1), <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1)</p>

 <h2>AUTHORS</h2>
<dl> 
<dt>Frank Zago</dt> 
<dd><i>http://www.zago.net/sane/#teco2</i></dd> 
<dt>The package is actively maintained by Gerard Klaver.</dt> 
<dd><i>http://gkall.hobby.nl/teco2.html</i>     </dd>
</dl> <h2>CREDITS</h2>
<p>Thanks to:</p>
<dl> 
<dt>Gerard Klaver for his relentless VM3575 testings and contributed a patch to support the VM3564 and VM356A.</dt> 
 
<dt>Mark Plowman for providing the first SCSI traces from a VM3575.</dt> 
 
<dt>Andreas Klaedtke for providing the first SCSI traces from a VM6586 and for his testing, and to Stefan von Dombrowski for his testing.</dt> 
 
<dt>Nicolas Peyresaubes for providing the first SCSI traces from a VM656A and for his testing.</dt> 
 
<dt>Dave Parker for testing the support for the VM6575.</dt> 
 
<dt>Michael Hoeller for testing the support for the VM356A.</dt> 
 
<dt>Christoph Hoeffner for testing the support for the VM3564 (Relisys AVEC II S3 firmware 1.09).</dt> 

</dl>
