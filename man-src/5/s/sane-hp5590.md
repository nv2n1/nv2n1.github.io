---
title: "sane-hp5590(5)"
name: "sane-hp5590"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-hp5590/"
description: "sane-hp5590 – SANE backend for Hewlett-Packard 4500C/4570C/5500C/5550C/5590/7650 Workgroup/Document scanners"
---

<p>sane-hp5590 – SANE backend for Hewlett-Packard 4500C/4570C/5500C/5550C/5590/7650 Workgroup/Document scanners</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-hp5590</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to the following Hewlett-Packard Workgroup/Document scanners:</p>
<dl> 
<dt>•</dt> 
<dd>ScanJet 4500C</dd> 
<dt>•</dt> 
<dd>ScanJet 4570C</dd> 
<dt>•</dt> 
<dd>ScanJet 5500C</dd> 
<dt>•</dt> 
<dd>ScanJet 5550C</dd> 
<dt>•</dt> 
<dd>ScanJet 5590</dd> 
<dt>•</dt> 
<dd>ScanJet 7650</dd>
</dl>
<p>If you own a scanner other than the ones listed above that works with this backend, please let us know this by sending the scanner’s exact model name and the USB vendor and device ids (e.g. from <i>/sys/bus/usb/devices</i>, <b><a href="/docs/linux/man/1-sane-find-scanner/">sane-find-scanner</a></b>(1) or syslog) to us. Even if the scanner’s name is only slightly different from the models mentioned above, please let us know.</p> <h2>OPTIONS</h2>
<p>The options the backend supports can either be selected through command line options to programs like <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1) or through GUI elements in <b>xscanimage</b>(1) or <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1). Valid command line options and their syntax can be listed by using:</p>
<dl> 
 
<dd> <pre><i></i>
<i>scanimage --help -d hp5590:interface:device</i>
<i></i></pre> </dd>
</dl>
<p>where <i>interface</i> and <i>device</i> specify the device in question, as in the configuration file. Add <b>--all-options</b> to also list the hardware read-out options. The <b>-d</b> parameter and its argument can be omitted to obtain information on the first scanner identified.</p>
<p>Use the command:</p>
<dl> 
 
<dd> <pre><i></i>
<i>scanimage -L</i>
<i></i></pre> </dd>
</dl>
<p>to list all devices recognized by your SANE installation.</p> <h2>DEVICE SPECIFIC OPTIONS</h2>
<dl> 
<dt><b>-l <i>n</i></b></dt> 
<dd>Top-left X position of scan area in <b>mm</b>. Allowed range: 0 .. 215.889.</dd> 
<dt><b>-t <i>n</i></b></dt> 
<dd>Top-left Y position of scan area in <b>mm</b>. Allowed range: 0 .. 297.699.</dd> 
<dt><b>-x <i>n</i></b></dt> 
<dd>X width of scan-area in <b>mm</b>. Allowed range: 0 .. 215.889.</dd> 
<dt><b>-y <i>n</i></b></dt> 
<dd>Y height of scan-area in <b>mm</b>. Allowed range: 0 .. 297.699.</dd>
</dl>
<p>By default, the maximum size will be scanned.</p>
<dl> 
<dt><b>--mode <i>mode</i></b></dt> 
<dd>Select color mode. <i>mode</i> must be one of: “Color”, “Color (48 bits)”, “Gray”, “Lineart”.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>“Color” - Scanning is done with 3 * 8 bit RGB color values per pixel.</dd> 
<dt>•</dt> 
<dd>“Color (48 bits)” - Scanning is done with 3 * 16 bit RGB color values per pixel.</dd> 
<dt>•</dt> 
<dd>“Gray” - Scanning is done with 1 * 8 bit gray value per pixel.</dd> 
<dt>•</dt> 
<dd>“Lineart” - Scanning is done with 1 bit black and white value per pixel.</dd>
</dl> <dl> 
<dt><b>--source <i>source</i></b></dt> 
<dd>Select the source for scanning. <i>source</i> must be one of: “Flatbed”, “ADF”, “ADF Duplex”, “TMA Slides”, “TMA Negatives”.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>“Flatbed” - Scan document on the flat document glass.</dd> 
<dt>•</dt> 
<dd>“ADF” - Scan frontsides of documents with automatic document feeder.</dd> 
<dt>•</dt> 
<dd>“ADF Duplex” - Scan front- and backsides of documents with automatic document feeder. Note, the backside images must be rotated in a separate post process step.</dd> 
<dt>•</dt> 
<dd>“TMA Slides” - Slide scanning with transparent media adapter. (Not fully supported by hp5590 backend).</dd> 
<dt>•</dt> 
<dd>“TMA Negatives” - Negative film scanning with transparent media adapter. (Not fully supported by hp5590 backend).</dd>
</dl> <dl> 
<dt><b>--resolution <i>res</i></b></dt> 
<dd>Set the resolution of the scanned image in <b>dpi</b>. <i>res</i> must be one of: 100, 200, 300, 600, 1200, 2400.</dd>
</dl>
<p>Default settings: Lineart, Flatbed, 100dpi.</p>
<dl> 
<dt><b>--extend-lamp-timeout[=yes|no]</b></dt> 
<dd>Extend lamp timeout period. no = 15 minutes, yes = 1 hour. (Default: no)</dd> 
<dt><b>--wait-for-button[=yes|no]</b></dt> 
<dd>Wait for button press before scanning starts. (Default: no)</dd> 
<dt><b>--preview[=yes|no]</b></dt> 
<dd>Request a preview-quality scan. (Default: no)</dd> 
<dt><b>--hide-eop-pixel[=yes|no]</b></dt> 
<dd>Hide end-of-page indicator pixels and overwrite with color of next neighbor pixels. (Default: yes) <br/> The scanner uses the last pixel in every scan line for storing the end-of-page status. This is needed to detect the end of the document sheet when the automatic document feeder (ADF) is used. Unfortunately the end-of-page pixels are also generated in flatbed scans. It is recommended to hide these pixels.</dd> 
<dt><b>--trailing-lines-mode <i>mode</i></b></dt> 
<dd>Filling mode of trailing lines after end of page when automatic document feeder (ADF) is used. <i>mode</i> must be one of: “last”, “raw”, “raster”, “white”, “black”, “color”. (Default: “last”)</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>“last” = repeat the last scan line (recommended),</dd> 
<dt>•</dt> 
<dd>“raw” = read raw scan data (not recommended),</dd> 
<dt>•</dt> 
<dd>“raster” = generate black and white pixel pattern,</dd> 
<dt>•</dt> 
<dd>“white” = white pixels,</dd> 
<dt>•</dt> 
<dd>“black” = black pixels,</dd> 
<dt>•</dt> 
<dd>“color” = RGB or gray colored pixels (see next option).</dd>
</dl> <dl> 
<dt><b>--trailing-lines-color <i>n</i></b></dt> 
<dd>Set color value for filling trailing scan lines in trailing lines mode “color” (see previous option). (Default color: violet) <br/> The RGB color value must be specified and calculated as 65536 * r + 256 * g + b, with r, g, b being values in the range of 0 .. 255.</dd>
</dl> <h2>READ OUT OPTIONS</h2>
<p>The following options allow reading out the button state, counter value, color setting, and the state of document in ADF. This can be used to programmatically control corresponding scanner options like switching between <i>flatbed</i> and <i>ADF</i> mode, or triggering post processing tasks after scanning.</p>
<dl> 
<dt><b>--button-pressed</b></dt> 
<dd>Get the id of the last button pressed. Id is one of “none”, “power”, “scan”, “collect”, “file”, “email”, “copy”, “up”, “down”, “mode”, “cancel”. <br/> The scanner stores the id of the last button pressed until it is read. After read out, the state is reset and subsequent readings will return “none”.  </dd> 
<dt><b>--color-led</b></dt> 
<dd>Get the state of the color LED indicators. The state is either “color” or “black_white”.  </dd> 
<dt><b>--counter-value</b></dt> 
<dd>Get the counter value as shown on LCD. The value is in the range of 1 .. 99.  </dd> 
<dt><b>--doc-in-adf</b></dt> 
<dd>Get the state of the document-available indicator of the automatic document feeder (ADF). The state is either “yes” or “no”.  </dd>
</dl> <h2>HINTS FOR USERS OF SCANBD</h2>
<p><b>scanbd</b>(8) is a scanner button daemon, which can read scanner buttons and trigger scan actions.</p>
<p>Do not use the old <b>scanbuttond</b>(8) interface with hp5590. It is outdated and shall not be used any more. The regular interface of <b>scanbd</b>(8) is fully supported by the current version of the <i>hp5590</i> backend.</p>
<p>This example shows a minimum configuration file and the corresponding script file for <b>scanbd</b>(8) to be included in <i>scanbd.conf</i>.</p>
<dl> 
<dt>•</dt> 
<dd><i>hp5590.conf</i></dd> 
 
<dd> <pre><i></i>
<i>device hp5590 {</i>
<i>    # Device matching</i>
<i>    filter = &quot;^hp5590.*&quot;</i>
<i>    desc = &quot;HP5590 Scanner Family&quot;</i>
<i>    # Read out counter value and store in environment variable.</i>
<i>    function function_lcd_counter {</i>
<i>        filter = &quot;^counter-value.*&quot;</i>
<i>        desc   = &quot;hp5590: LCD counter&quot;</i>
<i>        env    = &quot;SCANBD_FUNCTION_LCD_COUNTER&quot;</i>
<i>    }</i>
<i>    # Run scan script when button is pressed.</i>
<i>    action do-scan {</i>
<i>        filter = &quot;^button-pressed.*&quot;</i>
<i>        desc   = &quot;hp5590: Scan button pressed&quot;</i>
<i>        script = &quot;scan_action.script&quot;</i>
<i>        string-trigger {</i>
<i>            from-value  = &quot;none&quot;</i>
<i>            to-value    = &quot;scan&quot;</i>
<i>        }</i>
<i>    }</i>
<i>}</i>
<i></i></pre> </dd> 
<dt>•</dt> 
<dd><b>scan_action.script</b></dd> 
 
<dd> <pre><i></i>
<i>#!/bin/bash</i>
<i>echo device = $SCANBD_DEVICE</i>
<i>echo action = $SCANBD_ACTION</i>
<i>echo counter = $SCANBD_FUNCTION_LCD_COUNTER</i>
<i>scanfile=&quot;$HOME/tmp/scans/scan-$(date +%s).pnm&quot;</i>
<i>case $SCANBD_ACTION in</i>
<i>do-scan)</i>
<i>    scanimage -d &quot;$SCANBD_DEVICE&quot; &gt; &quot;$scanfile&quot;</i>
<i>    ;;</i>
<i>*)</i>
<i>    echo Warning: Unknown scanbd action: &quot;$SCANBD_ACTION&quot;</i>
<i>    ;;</i>
<i>esac</i>
<i></i></pre> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b><i>@LIBDIR@/libsane-hp5590.a</i></b></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><b><i>@LIBDIR@/libsane-hp5590.so</i></b></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend.</p>
<p><b>SANE_DEBUG_HP5590</b></p>
<p>Higher debug levels increase the verbosity of the output:</p>
<dl> 
 
<dd> <pre><i></i>
<i>10 - generic processing</i>
<i>20 - verbose backend messages</i>
<i>40 - HP5590 high-level commands</i>
<i>50 - HP5590 low-level (USB-in-USB) commands</i>
<i></i></pre> </dd>
</dl>
<dl> 
<dt><b>Example:</b></dt> 
<dd>export SANE_DEBUG_HP5590=50</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/5-sane-usb/">sane-usb</a></b>(5) <b>scanbd</b>(8), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1), <b>xscanimage</b>(1), <b><a href="/docs/linux/man/1-xsane/">xsane</a></b>(1)</p>
 <h2>AUTHORS</h2>
<p>Ilia Sotnikov &lt;<i>hostcc@gmail.com</i>&gt;.</p>
