---
title: "sane-canon_lide70(5)"
name: "sane-canon_lide70"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-canon_lide70/"
description: "sane-canon_lide70 – SANE backend for the Canon LiDE 70 and 600(F) USB flatbed scanners"
---

<p>sane-canon_lide70 – SANE backend for the Canon LiDE 70 and 600(F) USB flatbed scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>canon_lide70</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to the Canon Inc. CanoScan LiDE 70 and 600(F) flatbed scanners. The film unit of the LiDE 600F is not supported.</p>
<p>Due to Canon's unwillingness to provide scanner documentation, this software was developed by analyzing the USB traffic of the Windows XP driver. The precise meaning of the individual commands that are sent to the scanner is known only to a very limited extent. Some sophistication present in the Windows XP driver has been left out. There is, for example, no active calibration.</p>
<p>Testers and reviewers are welcome. Send your bug reports and comments to the sane-devel mailing list <i>&lt;sane-devel@alioth-lists.debian.net&gt;</i>.</p> <h2>CONFIGURATION</h2>
<p>The <i>/etc/sane.d/canon_lide70.conf</i> file identifies the LiDE 70 by its vendor code 0x04a9 and its product code 0x2225. For the LiDE 600(f) the product code is 0x2224.</p>
 <h2>BACKEND SPECIFIC OPTIONS</h2>
<p><b>Scan Mode:</b></p>

<dl> 
<dt><b>--resolution 75|150|300|600|1200 [default 600]</b></dt> 
<dd>Sets the resolution of the scanned image in dots per inch. Scanning at 1200 dpi is not available on the LiDE 600(F) and it is very slow on the LiDE 70.  </dd> 
<dt><b>--mode Color|Gray|Lineart [default: Color]</b></dt> 
<dd>Selects the scan mode. Lineart means fully black and fully white pixels only.  </dd> 
<dt><b>--threshold 0..100 (in steps of 1) [default 75]</b></dt> 
<dd>Select minimum-brightness percentage to get a white point, relevant only for Lineart  </dd> 
<dt><b>--non-blocking[=(yes|no)] [inactive]</b></dt> 
<dd>This option has not yet been implemented. Scans are captured in a temporary file with a typical size of 100MB.  </dd>
</dl>
<p><b>Geometry:</b></p>
<dl> 
<dt><b>-l 0..216.069 [default 0]</b></dt> 
<dd>Top-left x position of scan area in millimeters.</dd> 
<dt><b>-t 0..297 [default 0]</b></dt> 
<dd>Top-left y position of scan area in millimeters.</dd> 
<dt><b>-x 0..216.069 [default 80]</b></dt> 
<dd>Width of scan-area in millimeters.</dd> 
<dt><b>-y 0..297 [default 100]</b></dt> 
<dd>Height of scan-area in millimeters.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/canon_lide70.conf</i></dt> 
<dd>The backend configuration file</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-canon_lide70.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-canon_lide70.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_CANON_LIDE70</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. Higher debug levels increase the verbosity of the output. <p>Example: <br/> SANE_DEBUG_CANON_LIDE70=128 scanimage &gt; /dev/null</p> </dd>
</dl> <h2>KNOWN PROBLEMS</h2>
<p>At low resolutions (75 and 150 dpi, implying high slider speeds) the LiDE 70 misses the top one millimeter of the scan area. This can be remedied by shifting the document one millimeter downward, in cases where such precision matters. Note that <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1) uses the 75 dpi mode for prescans. The problem is worse on the LiDE 600(F), where the offset is five millimeters.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5), <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1), <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1), <br/> http://www.juergen-ernst.de/info_sane.html</p>
 <h2>AUTHOR</h2>
<p>pimvantend, building upon pioneering work by Juergen Ernst.</p>
