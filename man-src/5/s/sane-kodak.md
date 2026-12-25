---
title: "sane-kodak(5)"
name: "sane-kodak"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-kodak/"
description: "sane-kodak – SANE backend for big Kodak flatbed and ADF scanners"
---

<p>sane-kodak – SANE backend for big Kodak flatbed and ADF scanners</p>
 <h2>DESCRIPTION</h2>
<p>The <b>sane-kodak</b> library implements a SANE (Scanner Access Now Easy) backend which provides access to large Kodak flatbed and ADF scanners.</p>
<p>This document describes backend version 7, which shipped with SANE 1.0.21.</p>
 <h2>SUPPORTED HARDWARE</h2>
<p>This version should support models which speak the Kodak SCSI and Firewire protocols. The i1860 was used to develop the backend, but other models may work with only minimal modifications. Please see the list at <i>http://www.sane-project.org/sane-supported-devices.html</i> for an updated list.</p>
<p>If you have a machine not on that list, or reported as 'untested': the best way to determine level of support is to test the scanner directly, or to collect a trace of the windows driver in action. Please contact the author for help or with test results.</p>
 <h2>UNSUPPORTED HARDWARE</h2>
<p>Most of the recent Kodak consumer or workgroup level machines are based on other chipsets and are not supported by this backend. Some of these scanners may be supported by another backend.</p>
 <h2>OPTIONS</h2>
<p>Effort has been made to expose the basic hardware options, including:</p>
<p><b>--source s</b></p>
<p>Selects the source for the scan. Options may include &quot;Flatbed&quot;, &quot;ADF Front&quot;, &quot;ADF Back&quot;, &quot;ADF Duplex&quot;.</p>
<p><b>--mode m</b></p>
<p>Selects the mode for the scan. Options may include &quot;Lineart&quot;, &quot;Halftone&quot;, &quot;Gray&quot;, and &quot;Color&quot;.</p>
<p><b>--resolution</b></p>
<p>Controls scan resolution. Available choices may be limited by mode.</p>
<p><b>--tl-x</b>, <b>--tl-y</b>, <b>--br-x</b>, <b>--br-y</b></p>
<p>Sets scan area upper left and lower right coordinates. These are renamed <b>-t</b>, <b>-l</b>, <b>-x</b>, <b>-y</b> by some frontends.</p>
<p><b>--page-width</b>, <b>--page-height</b></p>
<p>Sets paper size. Used by scanner to determine centering of scan coordinates when using the ADF (Automatic Document Feeder) and to detect double feed errors.</p>
<p>Other options will be available based on the capabilities of the scanner. Use <i>scanimage --help</i> to get a list, but be aware that some options may be settable only when another option has been set, and that advanced options may be hidden by some frontend programs.</p> <h2>CONFIGURATION FILE</h2>
<p>The configuration file <i>kodak.conf</i> is used to tell the backend how to look for scanners, and provide options controlling the operation of the backend. This file is read each time the frontend asks the backend for a list of scanners, generally only when the frontend starts. If the configuration file is missing, the backend will use a set of compiled defaults, which are identical to the default configuration file shipped with SANE.</p>
<p>Scanners can be specified in the configuration file in 2 ways:</p>
<p>&quot;scsi KODAK&quot;</p>
<p>Requests backend to search all scsi buses in the system for a device which reports itself to be a scanner made by 'KODAK'.</p>
<p>&quot;scsi /dev/sg0&quot; (or other scsi device file)</p>
<p>Requests backend to open the named scsi device. Only useful if you have multiple compatible scanners connected to your system, and need to specify one. Probably should not be used with the other &quot;scsi&quot; line above.</p>
<p>The only configuration option supported is &quot;buffer-size=xxx&quot;, allowing you to set the number of bytes in the data buffer to something other than the compiled-in default, 32768 (32K). Some users report that their scanner will &quot;hang&quot; mid-page, or fail to transmit the image if the buffer is not large enough.</p>
<p>Note: This option may appear multiple times in the configuration file. It only applies to scanners discovered by 'scsi/usb' lines that follow this option.</p>
<p>Note: The backend does not place an upper bound on this value, as some users required it to be quite large. Values above the default are not recommended, and may crash your OS or lockup your scsi card driver. You have been warned.</p> <h2>ENVIRONMENT</h2>
<p>The backend uses a single environment variable, <b>SANE_DEBUG_KODAK</b>, which enables debugging output to stderr. Valid values are:</p>

<p>5 Errors
<br/>
10 Function trace
<br/>
15 Function detail
<br/>
20 Option commands
<br/>
25 SCSI trace
<br/>
30 SCSI detail
<br/>
35 Useless noise</p>
 <h2>KNOWN ISSUES</h2>
<p>Most hardware options are either not supported or not exposed for control by the user, including: multifeed detection, image compression, autocropping, endorser, thresholding, multi-stream, etc.</p> <h2>CREDITS</h2>
<p>The various authors of the <b><a href="/docs/linux/man/5-sane-fujitsu/">sane-fujitsu</a></b>(5) backend provided useful code. <br/> Kodak provided access to hardware, documentation and personnel.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1)</p>
 <h2>AUTHOR</h2>
<p>m. allan noah: &lt;<i>kitno455 a t gmail d o t com</i>&gt;</p>
