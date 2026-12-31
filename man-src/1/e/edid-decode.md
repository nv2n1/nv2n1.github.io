---

title: "edid-decode(1)"
name: "edid-decode"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edid-decode/"
description: "edid-decode – Decode EDID data in human-readable format"
---

<p>edid-decode – Decode EDID data in human-readable format</p> <h2>SYNOPSIS</h2>
<pre><code>edid-decode &lt;options&gt; [in [out]]</code></pre><h2>DESCRIPTION</h2>
<p><b>edid-decode</b> decodes EDID monitor description data in human-readable format. If [in] is not given, or [in] is '-', then the EDID will be read from standard input. If [out] is given then the EDID that was read from [in] is written to [out] or to standard output if [out] is '-'. By default the output is written as a hex dump when writing to standard output or a raw EDID if written to a file.</p>
<p>If [out] is given then edid-decode only does the conversion, it will skip the decoding step.</p>
<p>Input files may be raw binaries or ASCII text. ASCII input is scanned for hex dumps; heuristics are included to search for hexdumps in <b><a href="/docs/linux/man/1-edid-decode/">edid-decode</a>(1)</b> output (as long as the initial hex dump was included), <b><a href="/docs/linux/man/1-xrandr/">xrandr</a>(1)</b> property output and <b><a href="/docs/linux/man/1-xorg/">Xorg</a>(1)</b> log file formats, otherwise the data is treated as a raw hexdump. EDID blocks for connected monitors can be found in <b>/sys/class/drm/*/edid</b> on modern Linux systems with kernel modesetting support.</p>
<p>All timings are shown in a short format, for example:</p>
<p> <br/> VIC 16: 1920x1080 60.000 Hz 16:9 67.500 kHz 148.500 MHz (native) <br/> VIC 5: 1920x1080i 60.000 Hz 16:9 33.750 kHz 74.250 MHz <br/> VIC 39: 1920x1080i 50.000 Hz 16:9 31.250 kHz 72.000 MHz</p>
<p>Each format starts with a timings type prefix, the resolution, an optional interlaced indicator ('i'), the frame rate (field rate for interlaced formats), the picture aspect ratio, the horizontal frequency, the pixelclock frequency and optionally additional flags between parenthesis.</p>
<p>Note that for interlaced formats the frame height is given, not the field height. So each field in a 1920x1080i format has 540 lines.</p>
<p>Detailed timings have another 2-3 lines of data:</p>
<p> <br/> VIC 16: 1920x1080 60.000 Hz 16:9 67.500 kHz 148.500 MHz (native) <br/> Hfront 88 Hsync 44 Hback 148 Hpol P <br/> Vfront 4 Vsync 5 Vback 36 Vpol P <br/> VIC 5: 1920x1080i 60.000 Hz 16:9 33.750 kHz 74.250 MHz <br/> Hfront 88 Hsync 44 Hback 148 Hpol P <br/> Vfront 2 Vsync 5 Vback 15 Vpol P Vfront +0.5 Odd Field <br/> Vfront 2 Vsync 5 Vback 15 Vpol P Vback +0.5 Even Field <br/> VIC 39: 1920x1080i 50.000 Hz 16:9 31.250 kHz 72.000 MHz <br/> Hfront 32 Hsync 168 Hback 184 Hpol P <br/> Vfront 23 Vsync 5 Vback 57 Vpol N Both Fields</p>
<p>These describe the horizontal and vertical front porch, sync, backporch and sync polarity values. For interlaced formats there are two lines for the vertical information: one for the Odd Field (aka Field 1) and one for the Even Field (aka Field 2). The vertical front porch of the Odd Field is actually 2.5 (hence the 'Vfront +0.5' at the end of the line), and the back porch of the Even Field is actually 15.5 (hence the 'Vback +0.5' at the end of the line).</p>
<p>There is a special 'VIC 39' interlaced format where both fields have the same vertical timings, in that case this is marked with 'Both Fields'.</p>
<p>The following timing types can be shown:</p>
 <dl> 
<dt>DMT #: Discrete Monitor Timing (see DMT 1.3 standard). The number is the DMT ID in hexadecimal.</dt> 
 
<dt>CVT: Coordinated Video Timings (formula-based, see CVT 1.2 standard)</dt> 
 
<dt>GTF: Generalized Timing Formula (formula-based, see GTF 1.1 standard)</dt> 
 
<dt>IBM: Old IBM Timings</dt> 
 
<dt>Apple: Old Apple Timings</dt> 
 
<dt>VIC #: Video Identification Code (see CTA-861 standard). The number is the actual</dt> 
<dd>VIC code.</dd> 
<dt>HDMI VIC #: HDMI-specific Video Identification Code (see HDMI 2.1 standard). The number</dt> 
<dd>is the actual HDMI VIC code.</dd> 
<dt>DTD #: Detailed Timings Descriptor (see EDID standard). Also used for</dt> 
<dd>DisplayID Video Timing Modes Types I, II, VI, VII, VIII and X. The number denotes that this is the Nth DTD in the Base Block and CTA Extension Blocks.</dd> 
<dt>VTDB #: 20-byte DTD or 6- or 7-byte CVT descriptor in a CTA Extension Block.</dt> 
<dd>The number denotes that this is the Nth such timing in the CTA Extension Blocks.</dd> 
<dt>RID #@#: A CTA-861.6 Video Format Descriptor with the given Resolution ID (first</dt> 
<dd>number) at the given framerate (second number).</dd>
</dl> <p>By default DTDs are shown in the long format while others are just shown in the short format. With the option <b>--short-timings</b> all timings are shown in short format only. With the option <b>--long-timings</b> all timings are shown in long format.</p>
<p>Alternate formats for long timings can be chosen via the <b>--xmodeline</b> or <b>--fbmode</b> options.</p>
 <h2>STANDARDS</h2>
<dl> 
<dt>The following EDID standards are supported by edid-decode:</dt> 

</dl> <dl> 
<dt>EDID 1.3: VESA Enhanced Extended Display Identication Data Standard, Release A, Revision 1</dt> 
 
<dt>EDID 1.4: VESA Enhanced Extended Display Identication Data Standard, Release A, Revision 2</dt> 
 
<dt>DisplayID 1.3: VESA Display Identification Data (DisplayID) Standard, Version 1.3</dt> 
 
<dt>DisplayID 2.1: VESA DisplayID Standard, Version 2.1</dt> 
 
<dt>DI-EXT: VESA Display Information Extension Block Standard, Release A</dt> 
 
<dt>LS-EXT: VESA Enhanced EDID Localized String Extension Standard, Release A</dt> 
 
<dt>VTB-EXT: VESA Video Timing Block Extension Data Standard, Release A</dt> 
 
<dt>DTCDB: VESA Display Transfer Characteristics Data Block Standard, Version 1.0</dt> 
 
<dt>DDDB: VESA Display Device Data Block (DDDB) Standard, Version 1</dt> 
 
<dt>HDMI 1.4b: High-Definition Multimedia Interface, Version 1.4b</dt> 
 
<dt>HDMI 2.1: High-Definition Multimedia Interface, Version 2.1</dt> 
 
<dt>HDMI 2.1: Amendment A1 to HDMI Specification Version 2.1</dt> 
 
<dt>CTA-861-H: A DTV Profile for Uncompressed High Speed Digital Interfaces</dt> 
 
<dt>CTA-861.6: Improvements on Audio and Video Signaling</dt> 
 
<dt>SPWG Notebook Panel Specification, Version 3.5</dt> 
 
<dt>EPI Embedded Panel Interface, Revision 1.0</dt> 
 
<dt>Microsoft EDID extension for head-mounted and specialized monitors, Version 3</dt> 

</dl> 
<dl> 
<dt>The following related standards are also used by edid-decode:</dt> 

</dl> <dl> 
<dt>DMT 1.3: VESA and Industry Standards and Guidelines for Computer Display Monitor Timing (DMT), Version 1.0, Rev. 13</dt> 
 
<dt>CVT 2.0: VESA Coordinated Video Timings (CVT) Standard, Version 2.0</dt> 
 
<dt>CVT 1.2: VESA Coordinated Video Timings (CVT) Standard, Version 1.2</dt> 
 
<dt>CVT 1.2: VESA CVT v1.2 Errata E2</dt> 
 
<dt>GTF 1.1: VESA Generalized Timing Formula Standard, Version: 1.1</dt> 

</dl>  <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Prints the help message.</dd> 
<dt><b>-o</b>, <b>--output-format</b> <i>&lt;fmt&gt;</i></dt> 
<dd>If [out] is specified, then write the EDID in format <i>&lt;fmt&gt;</i>. <p>The output format can be one of: <br/> hex: hex numbers in ascii text (default for stdout) <br/> raw: binary data (default unless writing to stdout) <br/> carray: c-program struct <br/> xml: XML data</p> </dd> 
<dt><b>-c</b>, <b>--check</b></dt> 
<dd>Check if the EDID conforms to the standards. Warnings and failures are reported at the end.</dd> 
<dt><b>-C</b>, <b>--check-inline</b></dt> 
<dd>Check if the EDID conforms to the standards. Warnings and failures are reported as they happen.</dd> 
<dt><b>-n</b>, <b>--native-resolution</b></dt> 
<dd>Report the native resolution at the end. There may be multiple native resolution reports depending on whether the Source only parses Block 0 (e.g. DVI outputs) or Block 0 and the CTA-861 Extension Blocks (HDMI), or just the DisplayID Extension Blocks (typical for DisplayPort). If all blocks contain the same native resolution, then only that resolution is reported. For older displays there may be two separate native resolutions: progressive and interlaced.</dd> 
<dt><b>-p</b>, <b>--preferred-timings</b></dt> 
<dd>Report the preferred timings at the end. There may be multiple preferred timing reports depending on whether the Source only parses Block 0 (e.g. DVI outputs), or Block 0 and the CTA-861 Extension Blocks (HDMI), or Block 0 and the DisplayID Extension Blocks (typical for DisplayPort).</dd> 
<dt><b>--diagonal</b> <i>&lt;inches&gt;</i></dt> 
<dd>Specify the diagonal of the display in inches. This will enable additional checks for the image size, checking if it corresponds to the diagonal. This assumes square pixels.</dd> 
<dt><b>-P</b>, <b>--physical-address</b></dt> 
<dd>Just report the HDMI Source Physical Address and nothing else. Reports f.f.f.f if the EDID could not be parsed, or if there was no CTA-861 Vendor-Specific Data Block with OUI 00-0C-03. Otherwise it reports the Source Physical Address as provided in that Data Block. This can be used as input to HDMI CEC utilities such as the linux cec-ctl(1) utility.</dd> 
<dt><b>-S</b>, <b>--short-timings</b></dt> 
<dd>Report all video timings in a short format.</dd> 
<dt><b>-L</b>, <b>--long-timings</b></dt> 
<dd>Report all video timings in a long format.</dd> 
<dt><b>-N</b>, <b>--ntsc</b></dt> 
<dd>Report the video timings with values suitable for NTSC-based video. E.g., this will show refresh rates of 29.97 Hz instead of 30 Hz. This is only done for timings with refresh rates that are a multiple of 6.</dd> 
<dt><b>-X</b>, <b>--xmodeline</b></dt> 
<dd>Report all long video timings in the ModeLine format as defined in <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5). This ModeLine can be used in the xorg.conf file or passed to <a href="/docs/linux/man/1-xrandr/">xrandr</a>(1) with the xrandr <b>--newmode</b> option.</dd> 
<dt><b>-F</b>, <b>--fbmode</b></dt> 
<dd>Report all long video timings in the video mode format as defined in fb.modes(5).</dd> 
<dt><b>-V</b>, <b>--v4l2-timings</b></dt> 
<dd>Report all long video timings in the video mode format as defined in the linux header v4l2-dv-timings.h for use with the V4L2 VIDIOC_S_DV_TIMINGS ioctl.</dd> 
<dt><b>-s</b>, <b>--skip-hex-dump</b></dt> 
<dd>Skip the initial hex dump of the EDID.</dd> 
<dt><b>-H</b>, <b>--only-hex-dump</b></dt> 
<dd>Only show the hex dump of the EDID, then exit.</dd> 
<dt><b>--skip-sha</b></dt> 
<dd>Don't show the SHA hash. Normally edid-decode will show the SHA, i.e. the hash of the git commit used to compile edid-decode. This uniquely identifies the version of edid-decode that is used to generate the warnings and failures. But it will also change the output of edid-decode for every new commit in the git repository, even if nothing else changed in the edid-decode output. Use this option to avoid including the SHA in the edid-decode output.</dd> 
<dt><b>--hide-serial-numbers</b></dt> 
<dd>Replace any serial numbers in the human readable output by '...'. Note that they are still easily extracted from the EDID hex dump at the start.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the SHA hash and the last commit date.  </dd>
</dl> <h2>TIMING OPTIONS</h2>
<p>The following options report the timings for DMT, VIC and HDMI VIC codes and calculate the timings for CVT or GTF timings, based on the given parameters. The EDID will not be shown, although it can be used with the <b>--gtf</b> option in order to read the secondary curve parameters.</p>
<dl> 
<dt><b>--std</b> <i>&lt;byte1&gt;</i>,<i>&lt;byte2&gt;</i></dt> 
<dd>Show the standard timing represented by these two bytes.</dd> 
<dt><b>--dmt</b> <i>&lt;dmt&gt;</i></dt> 
<dd>Show the timings for the DMT with the given DMT ID.</dd> 
<dt><b>--vic</b> <i>&lt;vic&gt;</i></dt> 
<dd>Show the timings for this VIC.</dd> 
<dt><b>--hdmi-vic</b> <i>&lt;hdmivic&gt;</i></dt> 
<dd>Show the timings for this HDMI VIC.</dd> 
<dt><b>--cvt</b> <b>w</b>=<i>&lt;width&gt;</i>,<b>h</b>=<i>&lt;height&gt;</i>,<b>fps</b>=<i>&lt;fps&gt;</i>[,<b>rb</b>=<i>&lt;rb&gt;</i>][,<b>interlaced</b>][,<b>overscan</b>]</dt> 
<dd>[,<b>alt</b>][,<b>hblank</b>=<i>&lt;hblank&gt;</i>][,<b>vblank</b>=<i>&lt;vblank&gt;</i>][,<b>early-vsync</b>] <br/> Calculate the CVT timings for the given format. <p><i>&lt;width&gt;</i> is the width in pixels, <i>&lt;height&gt;</i> is the frame (not field!) height in lines. <br/> <i>&lt;fps&gt;</i> is frames per second for progressive timings and fields per second for interlaced timings. <br/> <i>&lt;rb&gt;</i> can be 0 (no reduced blanking, default), or 1-3 for the reduced blanking version. <br/> If <b>interlaced</b> is given, then this is an interlaced format. <br/> If <b>overscan</b> is given, then this is an overscanned format. I.e., margins are required. <br/> If <b>alt</b> is given and <i>&lt;rb&gt;</i>=2, then report the timings optimized for video: 1000 / 1001 * <i>&lt;fps&gt;</i>. <br/> If <b>alt</b> is given and <i>&lt;rb&gt;</i>=3, then the horizontal blanking is 160 instead of 80 pixels. <br/> If <b>hblank</b> is given and <i>&lt;rb&gt;</i>=3, then the horizontal blanking is <i>&lt;hblank&gt;</i> pixels (range of 80-200 and divisible by 8), overriding <b>alt</b>. <br/> If <b>vblank</b> is given and <i>&lt;rb&gt;</i>=3, then the vertical blanking time is <i>&lt;vblank&gt;</i> microseconds (460 minimum, values &gt; 705 might not be supported by all RBv3 timings compliant source devices. <br/> If <b>early-vsync</b> is given and <i>&lt;rb&gt;</i>=3, then select an early vsync timing.</p> </dd> 
<dt><b>--gtf</b> <b>w</b>=<i>&lt;width&gt;</i>,<b>h</b>=<i>&lt;height&gt;</i>[,<b>fps</b>=<i>&lt;fps&gt;</i>][,<b>horfreq</b>=<i>&lt;horfreq&gt;</i>][,<b>pixclk</b>=<i>&lt;pixclk&gt;</i>]</dt> 
<dd>[,<b>interlaced</b>][,<b>overscan</b>][,<b>secondary</b>][,<b>C</b>=<i>&lt;c&gt;</i>][,<b>M</b>=<i>&lt;m&gt;</i>][,<b>K</b>=<i>&lt;k&gt;</i>][,<b>J</b>=<i>&lt;j&gt;</i>] <br/> Calculate the GTF timings for the given format. <p><i>&lt;width&gt;</i> is the width in pixels, <i>&lt;height&gt;</i> is the frame (not field!) height in lines. <br/> <i>&lt;fps&gt;</i> is frames per second for progressive timings and fields per second for interlaced timings. <br/> <i>&lt;horfreq&gt;</i> is the horizontal frequency in kHz. <br/> <i>&lt;pixclk&gt;</i> is the pixel clock frequency in MHz. Only one of <b>fps</b>, <b>horfreq</b> or <b>pixclk</b> must be given. <br/> If <b>interlaced</b> is given, then this is an interlaced format. <br/> If <b>overscan</b> is given, then this is an overscanned format. I.e., margins are required. <br/> If <b>secondary</b> is given, then the secondary GTF is used for reduced blanking, where <i>&lt;c&gt;</i>, <i>&lt;m&gt;</i>, <i>&lt;k&gt;</i> and <i>&lt;j&gt;</i> are parameters for the secondary curve. If none of the secondary curve parameters were set, and an EDID file is passed as command line option, then the secondary curve parameters are read from that EDID. <br/> The default secondary curve parameters are 40 for <i>&lt;c&gt;</i>, 600 for <i>&lt;m&gt;</i>, 128 for <i>&lt;k&gt;</i> and 20 for <i>&lt;j&gt;</i>. These values correspond to the normal curve that GTF uses.</p> </dd> 
<dt><b>--ovt</b> (<b>rid</b>=<i>&lt;rid&gt;</i>|<b>w</b>=<i>&lt;width&gt;</i>,<b>h</b>=<i>&lt;height&gt;</i>),<b>fps</b>=<i>&lt;fps&gt;</i></dt> 
<dd>Calculate the OVT timings for the given format. Either specify a <i>&lt;rid&gt;</i> or specify <i>&lt;width&gt;</i> and <i>&lt;height&gt;</i>. <i>&lt;fps&gt;</i> is frames per second.</dd> 
<dt><b>--list-established-timings</b></dt> 
<dd>List all known Established Timings.</dd> 
<dt><b>--list-dmts</b></dt> 
<dd>List all known DMTs.</dd> 
<dt><b>--list-vics</b></dt> 
<dd>List all known VICs.</dd> 
<dt><b>--list-hdmi-vics</b></dt> 
<dd>List all known HDMI VICs.</dd> 
<dt><b>--list-rids</b></dt> 
<dd>List all known CTA-861 RIDs.</dd> 
<dt><b>--list-rid-timings</b> <i>&lt;rid&gt;</i></dt> 
<dd>List all timings for the specified <i>&lt;rid&gt;</i> or all known RIDs if <i>&lt;rid&gt;</i> is 0.  </dd>
</dl> <h2>NOTES</h2>
<p>Not all fields are decoded, or decoded completely. <b>edid-decode</b> does attempt to validate its input against the relevant standards, but its opinions have not been double-checked with the relevant standards bodies, so they may be wrong. Do not rely on the output format, as it will likely change in future versions of the tool as additional fields and extensions are added.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xorg/">Xorg</a>(1), <a href="/docs/linux/man/1-xrandr/">xrandr</a>(1), cec-ctl(1), <a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a>(5), fb.modes(5)</p> <h2>AUTHORS</h2>
<p>edid-decode was written by Adam Jackson, with contributions from Eric Anholt, Damien Lespiau, Hans Verkuil and others. For complete history and the latest version, see <b>http://git.linuxtv.org/cgit.cgi/edid-decode.git</b></p>
