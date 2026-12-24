---
title: "sane-fujitsu(5)"
name: "sane-fujitsu"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-fujitsu/"
description: "sane-fujitsu – SANE backend for Fujitsu and Ricoh fi series scanners"
---

<p>sane-fujitsu – SANE backend for Fujitsu and Ricoh fi series scanners</p>
 <h2>DESCRIPTION</h2>
<p>The <b>sane-fujitsu</b> library implements a SANE (Scanner Access Now Easy) backend which provides access to most Fujitsu flatbed and ADF scanners, and the subsequent Ricoh models.</p>
<p>This document describes backend version 140.</p>
 <h2>SUPPORTED HARDWARE</h2>
<p>This version supports every known model which speaks the Fujitsu SCSI and SCSI-over-USB protocols. Specifically, the SCSI M309x and M409x series, the SCSI fi-series, and most of the USB fi-, ScanSnap, &amp; iX series scanners are supported. Please see the list at <i>http://www.sane-project.org/sane-supported-devices.html</i> for details.</p>
<p>This backend may support other Fujitsu or newer Ricoh scanners. The best way to determine level of support is to test the scanner directly, or to collect a trace of the windows driver in action. Please contact the author for help or with test results.</p>
 <h2>UNSUPPORTED HARDWARE</h2>
<p>The following scanners are known NOT to work with this backend, either because they have an unsupported chipset, or an unsupported interface type. Some of these scanners may be supported by another backend.</p>
 <pre>--------------------------------------
SCSI:        SERIAL:      USB:
------------ ------------ ------------
ScanStation  M3093E/DE/EX fi-4110EOX/2
ScanPartner  M3096EX      fi-4010CU
SP-Jr        M3097E+/DE   S300/S300M
SP-10/10C    M3099A/EH/EX S1300/S1100
SP-15C/300C               fi-60F/65F
SP-600C/620C              fi-5015C
                          SP-2x/3x</pre> <h2>OPTIONS</h2>
<p>Effort has been made to expose all hardware options, including:</p>
<p><b>source s</b></p>
<p>Selects the source for the scan. Options may include &quot;Flatbed&quot;, &quot;ADF Front&quot;, &quot;ADF Back&quot;, &quot;ADF Duplex&quot;, &quot;Card Front&quot;, &quot;Card Back&quot;, &quot;Card Duplex&quot;.</p>
<p><b>mode m</b></p>
<p>Selects the mode for the scan. Options may include &quot;Lineart&quot;, &quot;Halftone&quot;, &quot;Gray&quot;, and &quot;Color&quot;.</p>
<p><b>resolution, y-resolution</b></p>
<p>Controls scan resolution. Setting <b>--resolution</b> also sets <b>--y-resolution,</b> though this behavior is overridden by some frontends.</p>
<p><b>tl-x, tl-y, br-x, br-y</b></p>
<p>Sets scan area upper left and lower right coordinates. These are renamed <b>t, l, x, y</b> by some frontends.</p>
<p><b>page-width, page-height</b></p>
<p>Sets paper size. Used by scanner to determine centering of scan coordinates when using the ADF (Automatic Document Feeder) and to detect double feed errors.</p>
<p>Other options will be available based on the capabilities of the scanner: machines with IPC or DTC will have additional enhancement options, those with CMP will have compression options, those with a printer will have a group of endorser options.</p>
<p>Additionally, several 'software' options are exposed by the backend. These are reimplementations of features provided natively by larger scanners, but running on the host computer. This enables smaller machines to have similar capabilities. Please note that these features are somewhat simplistic, and may not perform as well as the native implementations. Note also that these features all require that the driver cache the entire image in memory. This will almost certainly result in a reduction of scanning speed.</p>
<p><b>swcrop</b></p>
<p>Requests the driver to detect the extremities of the paper within the larger image, and crop the empty edges.</p>
<p><b>swdeskew</b></p>
<p>Requests the driver to detect the rotation of the paper within the larger image, and counter the rotation.</p>
<p><b>swdespeck X</b></p>
<p>Requests the driver to find and remove dots of X diameter or smaller from the image, and fill the space with the average surrounding color.</p>
<p>Use <i>'scanimage --help'</i> to get a list, but be aware that some options may be settable only when another option has been set, and that advanced options may be hidden by some frontend programs.</p>
 <h2>CONFIGURATION FILE</h2>
<p>The configuration file <i>fujitsu.conf</i> is used to tell the backend how to look for scanners, and provide options controlling the operation of the backend. This file is read each time the frontend asks the backend for a list of scanners, generally only when the frontend starts. If the configuration file is missing, the backend will be unable to locate any scanners.</p>
<p>Scanners can be specified in the configuration file in 4 ways:</p>
<p>&quot;scsi FUJITSU&quot;</p>
<p>Requests backend to search all scsi buses in the system for a device which reports itself to be a scanner made by 'FUJITSU'.</p>
<p>&quot;scsi /dev/sg0&quot; (or other scsi device file)</p>
<p>Requests backend to open the named scsi device. Only useful if you have multiple compatible scanners connected to your system, and need to specify one. Probably should not be used with the other &quot;scsi&quot; line above.</p>
<p>&quot;usb 0x04c5 0x1042&quot; (or other vendor/product ids)</p>
<p>Requests backend to search all usb buses in the system for a device which uses that vendor and product id. The device will then be queried to determine if it is a supported scanner.</p>
<p>&quot;usb /dev/usb/scanner0&quot; (or other device file)</p>
<p>Some systems use a kernel driver to access usb scanners. This method is untested.</p>
<p>The only configuration option supported is &quot;buffer-size=xxx&quot;, allowing you to set the number of bytes in the data buffer to something other than the compiled-in default, 65536 (64K). Some users report that their scanner will &quot;hang&quot; mid-page, or fail to transmit the image if the buffer is not large enough.</p>
<p>Note: This option may appear multiple times in the configuration file. It only applies to scanners discovered by 'scsi/usb' lines that follow this option.</p>
<p>Note: The backend does not place an upper bound on this value, as some users required it to be quite large. Values above the default are not recommended, and may crash your OS or lockup your scsi card driver. You have been warned.</p> <h2>ENVIRONMENT</h2>
<p>The backend uses a single environment variable, <b>SANE_DEBUG_FUJITSU</b>, which enables debugging output to stderr. Valid values are:</p>

<p>5 Errors
<br/>
10 Function trace
<br/>
15 Function detail
<br/>
20 Option commands
<br/>
25 SCSI/USB trace
<br/>
30 SCSI/USB writes
<br/>
31 SCSI/USB reads
<br/>
35 Useless noise</p>
 <h2>KNOWN ISSUES</h2>
<p>Flatbed units may fail to scan at maximum area, particularly at high resolution.</p>
<p>Any model that does not support VPD during inquiry will not function until an override is added to the backend.</p>
<p>CCITT Fax compression used by older scanners is not supported.</p>
<p>JPEG output is supported by the backend, but not by the SANE protocol, so is disabled in this release. It can be enabled if you rebuild from source.</p>
<p>Network interfaces are not supported on any scanner model.</p>
 <h2>CREDITS</h2>
<p>m3091 backend: Frederik Ramm &lt;<i>frederik a t remote d o t org</i>&gt; <br/> m3096g backend: Randolph Bentson &lt;<i>bentson a t holmsjoen d o t com</i>&gt; <br/> (with credit to the unnamed author of the coolscan driver) <br/> fujitsu backend, m3093, fi-4340C, ipc, cmp, long-time maintainer: <br/> Oliver Schirrmeister &lt;<i>oschirr a t abm d o t de</i>&gt; <br/> m3092: Mario Goppold &lt;<i>mgoppold a t tbzpariv d o t tcc-chemnitz dot de</i>&gt; <br/> fi-4220C and basic USB support: Ron Cemer &lt;<i>ron a t roncemer d o t com</i>&gt; <br/> fi-4120, fi-series color, backend re-write, jpeg, current maintainer: <br/> m. allan noah: &lt;<i>kitno455 a t gmail d o t com</i>&gt;</p>
<p>JPEG output and low memory usage support funded by: <br/> Archivista GmbH <i>www.archivista.ch</i></p>
<p>Endorser support funded by: <br/> O A S Oilfield Accounting Service Ltd <br/> 1500, 840 - 7th Avenue S.W. <br/> Calgary, Alberta <br/> T2P 3G2 Canada <br/> 1-403-263-2600 <i>www.oas.ca</i></p>
<p>Automatic length detection support funded by: <br/> Martin G. Miller <i>mgmiller at optonline.net</i></p>
<p>Hardware donated, software image enhancement and fi-6/7xxx support funded by: <br/> PFU America, Inc. <i>fujitsuscanners.com</i></p>
<p>iX500 support funded by: <br/> Prefix Computer Services <i>www.prefixservice.com</i></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-scsi/">sane-scsi</a></b>(5), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5), <b><a href="/docs/linux/man/5-sane-sp15c/">sane-sp15c</a></b>(5), <b><a href="/docs/linux/man/5-sane-avision/">sane-avision</a></b>(5), <b><a href="/docs/linux/man/5-sane-epjitsu/">sane-epjitsu</a></b>(5)</p>
 <h2>AUTHOR</h2>
<p>m. allan noah: &lt;kitno455 a t gmail d o t com&gt;</p>
