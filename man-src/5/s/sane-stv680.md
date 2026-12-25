---
title: "sane-stv680(5)"
name: "sane-stv680"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-stv680/"
description: "sane-stv680 – SANE backend for STV680 camera's"
---

<p>sane-stv680 – SANE backend for STV680 camera's</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-stv680</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to some STV680 cameras. This backend should be considered <b>beta-quality</b> software! STV680 cameras are sold under various brands like Aiptek. This backend may or may not support yours.</p>
<p>The cameras that should work with this backend are:</p>

<pre>Vendor Model              USB vendor id  USB product id  status
------------------------  -------------  --------------  --------
AIPTEK stv680                0x0553         0x0202       basic
Konica e-mini                0x04c8         0x0722       untested
DigitalDream l'espion XS     0x1183         0x0001       untested
Creative WebCam Go mini      0x041e         0x4007       untested</pre>
<p>For all these cameras, see the backend home page (under AUTHOR) for the exact status of each camera.</p>
<p>For startup of this backend check that if present the stv680 kernel module is removed or disabled. <br/> Also before using, enable the backend by editing the <i>/etc/sane.d/dll.conf</i> file, change #stv680 to stv680.</p>
<p>For problems with the untested cameras, you should contact the author for that.</p>
<p>The options the backend supports can either be selected through command line options to programs like <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1) or through GUI elements in <b><a href="/docs/linux/man/1-xcam/">xcam</a></b>(1). For both programs use the <b>-B</b> option needed for size buffer.</p>
<p>Some frontends examples:</p>
<p><b><a href="/docs/linux/man/1-xcam/">xcam</a></b>(1)</p>
<p>xcam -B</p>
<p><b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1): for writing in batch mode to a file or to a new file each time:</p>

<p>scanimage -B -d stv680:libusb:001:002 --batch=out.ppm --batch-count 5 --mode &quot;Color RGB&quot;</p>
<p>scanimage -B -d stv680:libusb:001:002 --batch=out%d.ppm --batch-count 5 --mode &quot;Color RGB&quot;</p>
<p>If you have any success with a camera not listed here, or if you observe any strange behavior, please report to the backend maintainer or to the SANE mailing list.</p>
<p>Valid command line options and their syntax can be listed by using:</p>

<p>scanimage --help -d stv680</p>

<dl> 
<dt><b>Scan Mode</b></dt> 
 
<dt><b>--mode</b></dt> 
<dd>selects the basic mode of operation of the webcam's valid choices. <p>The read resolution mode is 8 bits, output resolution is 24 bits. Selects the resolution for a scan. The camera can do only the resolutions listed.</p> </dd> 
<dt><b>--Raw</b></dt> 
<dd>In this mode raw data is displayed</dd> 
<dt><b>--Color</b></dt> 
<dd>In this mode the bayer unshuffle is done but no color correction</dd> 
<dt><b>--Color_RGB</b></dt> 
<dd>Bayer unshuffle, color correction</dd> 
<dt><b>--Color_RGB_TXT</b></dt> 
<dd>Bayer unshuffle, color correction, textline with date and time is added   </dd> 
<dt><b>Enhancement options</b></dt> 
 
<dt><b>--white-level-r -32..+32</b></dt> 
<dd>Selects what red radiance level should be considered &quot;white&quot;, when scanning some sheets by changing the calibration value loaded into the scanner. Scale -32 .. 0 .. +32 in steps of 1.  </dd> 
<dt><b>--white-level-g -32..+32</b></dt> 
<dd>Selects what green radiance level should be considered &quot;white&quot;, when scanning some sheets by changing the calibration value loaded into the scanner. Scale -32 .. 0 .. +32 in steps of 1.  </dd> 
<dt><b>--white-level-b -32..+32</b></dt> 
<dd>Selects what blue radiance level should be considered &quot;white&quot;, when scanning some sheets by changing the calibration value loaded into the scanner. Scale -32 .. 0 .. +32 in steps of 1.  </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration file <i>/etc/sane.d/stv680.conf</i> supports only one item: the device name to use (eg usb 0x.... 0x....).</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-stv680.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-stv680.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_DEBUG_STV680</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. E.g., a value of 128 requests all debug output to be printed. Smaller levels reduce verbosity.  </dd>
</dl> <h2>LIMITATIONS</h2>
<p>The windows TWAIN driver has many more options than this SANE backend. However they are only software adjustments. This backend only implements what the webcam can support.</p>
 <h2>BUGS</h2>
<dl> 
<dt>Plenty. Parts of this backend are still under development.</dt> 
<dd>1. Some untested cameras. <br/> 2. Video streaming slow and stops sometimes (scanimage). <br/> 3. Sometimes 1/3 of image is NOK (xcam).   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1), <b><a href="/docs/linux/man/1-xcam/">xcam</a></b>(1)</p>
 <h2>AUTHORS</h2>
<p>Gerard Klaver <i>http://gkall.hobby.nl/stv680-aiptek.html</i></p>
 <h2>CREDITS</h2>
<dl> 
<dt>Thanks to developers of the other stv680 programs:</dt> 
<dd>STV680 kernel module <br/> pencam2 program <br/> <b>libghoto2</b>(3) program (camlib stv0680)</dd>
</dl>
