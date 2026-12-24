---
title: "sane-epjitsu(5)"
name: "sane-epjitsu"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-epjitsu/"
description: "sane-epjitsu – SANE backend for Epson-based Fujitsu USB scanners"
---

<p>sane-epjitsu – SANE backend for Epson-based Fujitsu USB scanners</p>
 <h2>DESCRIPTION</h2>
<p>The <b>sane-epjitsu</b> library implements a SANE (Scanner Access Now Easy) backend which provides basic access the Fujitsu fi-60F/fi-65F and ScanSnap S300/S1300(i)/S1100(i) scanners.</p>
 <h2>HARDWARE SUPPORT</h2>
<p>These scanners are fairly limited, only supporting a couple of modes and resolutions, and always scanning full width. The backend supports missing modes (binary, grayscale) and intermediate resolutions in software, but provides only minimal scan area controls. See <b>KNOWN ISSUES.</b></p>
<p>This backend may support other scanners. If physical inspection reveals an Epson chipset, please contact the author for instructions on collecting a USB trace under Windows to verify.</p>
 <h2>OPTIONS</h2>
<p>A limited effort has been made to expose the standard options to the API. This allows a frontend to set resolution, color mode, and choose the ADF setting. The <b>sane-epjitsu</b> backend supports the following basic options for most scanners:</p>
<p><b>source s</b></p>
<p>Selects the source for the scan. Options may include &quot;Flatbed&quot;, &quot;ADF Front&quot;, &quot;ADF Back&quot;, &quot;ADF Duplex&quot;.</p>
<p><b>mode m</b></p>
<p>Selects the mode for the scan. Options may include &quot;Lineart&quot;, &quot;Gray&quot;, &quot;Color&quot;.</p>
<p><b>resolution</b>,<b> y-resolution</b></p>
<p>Controls scan resolution. Setting <b>--resolution</b> also sets <b>--y-resolution</b>, though this behavior is overridden by some frontends.</p>
<p>Other options will be available based on the capabilities of the scanner. Use <i>'scanimage --help'</i> to get a list. Be aware that some options may appear only when another option has been set, and that advanced options may be hidden by the frontend.</p> <h2>CONFIGURATION FILE</h2>
<p>The configuration file <i>/etc/sane.d/epjitsu.conf</i> is used to tell the backend how to look for scanners, and provide options controlling the operation of the backend. This file is read each time the frontend asks the backend for a list of scanners, generally only when the frontend starts. If the configuration file is missing, the backend will not work.</p>
<p>Scanners can be specified in the configuration file in two ways:</p>
<p>&quot;usb 0x04c5 0x10c7&quot; (or other vendor/product ids)</p>
<p>Requests backend to search all usb buses in the system for a device which uses that vendor and product id. The device will then be queried to determine if it is a supported scanner.</p>
<p>&quot;usb /dev/usb/scanner0&quot; (or other device file)</p>
<p>Some systems use a kernel driver to access usb scanners. This method is untested.</p>
<p>The only configuration option supported is &quot;firmware /PATH/TO/FILE&quot;, allowing you to set the location of the firmware file you have extracted from the Windows driver.</p>
<p><b>Note:</b> This firmware is a copyrighted work of Fujitsu, so cannot be provided by the backend or the author. Please do not ask.</p>
<p><b>Note:</b> These scanners REQUIRE a firmware file to function. See the supplied configuration file for more detail.</p>
<p><b>Note:</b> This option may appear multiple times in the configuration file. It only applies to scanners discovered by 'usb' lines that follow this option.</p> <h2>ENVIRONMENT</h2>
<p>The backend uses a single environment variable, <b>SANE_DEBUG_EPJITSU,</b> which enables debugging output to stderr. Valid values are:</p>

<p>5 Errors
<br/>
10 Function trace
<br/>
15 Function detail
<br/>
20 Option commands
<br/>
25 USB trace
<br/>
30 USB detail
<br/>
35 Useless noise</p>
 <h2>KNOWN ISSUES</h2>
<p>Only limited scan area options are exposed.
<br/>
fi-60F and fi-65F hardware grayscale mode is not used, because the calibration code is not finished.</p>
 <h2>CREDITS</h2>
<p>S300 support funded by Microdea, Inc. and Archivista, GmbH. <br/> fi-60F support funded by TrueCheck, Inc. <br/> Improved calibration code provided by Richard Goedeken.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5) <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>m. allan noah: &lt;<i>kitno455 a t gmail d o t com</i>&gt;</p>
