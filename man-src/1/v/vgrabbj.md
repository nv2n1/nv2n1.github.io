---
title: "vgrabbj(1)"
name: "vgrabbj"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vgrabbj/"
description: "vgrabbj – grab images from a v4l-compatible webcam"
---

<p>vgrabbj – grab images from a v4l-compatible webcam</p> <h2>SYNOPSIS</h2>
<pre><code>vgrabbj [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>vgrabbj</b> command.</p>
<p><b>vgrabbj</b> is a program that will grab images from any v4l-capable device which supports one of the rgb24, rgb32, yuv420, yuv420p, yuyv, uyvy, or yuv422 palettes and saves the image as a .jpg, .png, or .pnm file.</p>
<p>Optional, it can timestamp the resulting image, and/or upload it to a ftp-server. Additionally, a daemon-mode is available to do the above regularly.</p>
<p>On startup, the default configuration file <i>/etc/vgrabbj.conf</i> is read and evaluated. If a configuration file is specified via the <b>-c</b> parameter (see below), that file is read and parsed. Values which are present in the default config file keep their values. Finally, the commandline is evaluated. If an option is presented more than once, the last in the commandline is taken. If no options given, vgrabbj tries to open the default v4l-device <i>/dev/video0</i>, grab an image and return it on <i>/dev/stdout</i>. So be aware.</p> <h2>OPTIONS</h2>
<p>All options are either numeric values, strings, or booleans. If it is a boolean switch (e.g. no value/string shown after the switch), it plainly switches the current setting of that particular option. Remember, vgrabbj.conf is read first, so any option set to on or off there will be toggled by the commandline switch.</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show summary of options and version number. <b>-c</b> &lt;<i>filename</i>&gt; Specifies <i>filename</i> as alternative configuration file.</dd> 
<dt><b>-l</b> &lt;<i>seconds</i>&gt;</dt> 
<dd>Daemonize &amp; loop with <i>seconds</i> intervals (min. 1).</dd> 
<dt><b>-L</b> &lt;<i>microseconds</i>&gt;</dt> 
<dd>Daemonize &amp; loop <i>microseconds</i> intervals (min. 1). Same as <b>-l</b> except you can control it more precisely.</dd> 
<dt><b>-a</b></dt> 
<dd>Enable vgrabbj's brightness adjustment (default: disabled). To use <b>vgrabbj</b>'s brightness adjustment, RGB24 support of the device is necessary. You may have to provide it to your device via the <b>-F</b> parameter (see below). If your device does not support RGB24, this setting is silently ignored.</dd> 
<dt><b>-q</b> &lt;<i>quality</i>&gt;</dt> 
<dd>Sets the quality of a jpeg output to <i>quality</i> (1-100, default: 75).</dd> 
<dt><b>-i</b> &lt;<i>imagesize</i>&gt;</dt> 
<dd>Sets the imagesize of input device, where <i>imagesize</i> is one of:</dd>
<dd> <pre> sqcif= 128x96,     qsif = 160x120, 
 qcif = 176x144,    sif  = 320x240, 
 cif  = 352x288,    vga  = 640x480, 
 svga = 800x600,    xga  = 1024x768, 
 sxga = 1280x1024,  uxga = 1600x1200, </pre> </dd> 
 
<dd>(default: cif)</dd></dl>
<dl> 
<dt><b>-w</b> &lt;<i>width</i>&gt;</dt> 
<dd>Sets the width of the image to <i>width</i>. Needs <b>-H</b>. The v4l-device has to support the image width you set with this option.</dd> 
<dt><b>-H</b> &lt;<i>height</i>&gt;</dt> 
<dd>Sets the height of the image to <i>height</i>. Needs <b>-w</b>. The v4l-device has to support the image height you set with this option.</dd> 
<dt><b>-o</b> &lt;<i>format</i>&gt;</dt> 
<dd>Sets the output to <i>format</i> (either <b>jpeg</b>, <b>png</b>, or <b>pnm</b>, default: jpeg)</dd> 
<dt><b>-f</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Output is written to <i>filename</i> (default: <i>/dev/stdout</i>)</dd> 
<dt><b>-A</b> &lt;<i>path+filename</i>&gt;</dt> 
<dd>Additional to the output of <b>-f</b> another file is written to the named <i>path+filename</i>, whereas the whole may be formatted according to <b>strftime</b>(2). This enables the creation of an archive of images. Currently, the output is only supported on the same filesystem as the original output.</dd> 
<dt><b>-E</b> &lt;<i>value</i>&gt;</dt> 
<dd>Defines how many images shall be read until a copy for the archive is made. E.g. 1 means each image taken is also put in the archive. 5 would mean every fifth image taken is put in the archive.</dd> 
<dt><b>-M</b> &lt;<i>value</i>&gt;</dt> 
<dd>Sets the maximum number of images kept in the archive. If you defined 5 seconds for daemon mode, archive every image, you collect 720 images per hour. If you set this switch to 720 you would keep an hour of images in the archive.</dd> 
<dt><b>-d</b> &lt;<i>device</i>&gt;</dt> 
<dd>Sets the input device to <i>device</i> (default: <i>/dev/video0</i>)</dd> 
<dt><b>-s</b> &lt;<i>device</i>&gt;</dt> 
<dd>This flag causes vgrabbj to print the v4l capabilities of &lt;<i>device</i>&gt; and exit.</dd> 
<dt><b>-C</b></dt> 
<dd>Causes vgrabbj to open the device only while image data is grabbed. This is helpful if you need access to the device besides vgrabbj. It's use is discouraged due to possible problems with memory fragmentation. Default is to keep the v4l-device open while <b>vgrabbj</b> is running.</dd> 
<dt><b>-g</b></dt> 
<dd>Disables setting of the image size (see <b>-i</b>, <b>-H</b>, and <b>-w</b>. Necessary for certain v4l-devices which do not support to be set to a particular image size (e.g. IBM-usb-cam, QuickCam). For these devices you have to specify the size at module load time.</dd> 
<dt><b>-S</b></dt> 
<dd>Switches colormap from BGR to RGB (or vice versa). Use if you have odd colors.</dd> 
<dt><b>-R</b></dt> 
<dd>Swaps left and right of the image like a mirror.</dd> 
<dt><b>-U</b></dt> 
<dd>Swaps top and bottom of the image like a mirror (e.g. for upside-down montage of the cam).</dd> 
<dt><b>-G</b></dt> 
<dd>Turns off use of mmap'ed memory. see <i>vgrabbj.conf</i>(5) for details.</dd> 
<dt><b>-D</b> &lt;<i>value</i>&gt;</dt> 
<dd>Sets the loglevel of <b>vgrabbj</b>. Valid for <i>value</i> are 0, 2, 3, 4, 6, 7 (default: 4). 0 means no messages at all, 7 is debug. Don't use 7 if you are running <b>vgrabbj</b> in daemon mode, it'll surely fill your syslog. Be aware, that loglevel 7 will also write your ftp-password (if defined in <b>vgrabbj.conf</b>(5)) in the logfile!</dd> 
<dt><b>-n</b></dt> 
<dd>Disable the use of the temporary outputfile and write directly to the output-file specified with <b>-f</b>. Output to <i>/dev/stdout</i> is always written directly without the use of a temporary file. <p>If a <i>filename</i> different from <i>/dev/stdout</i> was given with the <b>-f</b> parameter, <b>vgrabbj</b> defaults to use a temporary file called <i>filename</i>.tmp to write the image. This file is then renamed to <i>filename</i> to shorten the time period corrupt data may be read from <i>filename</i>.</p> </dd> 
<dt><b>-Z</b> <i>'commands'</i></dt> 
<dd>Ask vgrabbj to launch an external program. May be used to pass the picture through ImageMagick or others filters. The first '%s' instance in the command line will be replaced with filename. If <b>UseTmpOut</b> is <i>On</i>, <i>'commands'</i> will be run before the file is renamed.</dd> 
<dt><b>-F</b> &lt;<i>palette</i>&gt;</dt> 
<dd>Force the usage of the specified <i>palette</i>. If <i>palette</i> is not supported by either <b>vgrabbj</b> or the v4l-device, fallback to a palette supported by both is provided. If no common denominator is available, <b>vgrabbj</b> exits. See <b>DESCRIPTION</b> for details on palettes supported by <b>vgrabbj</b>. Possible values are (copy from videodev.h):</dd>
<dd> <pre> 1  VIDEO_PALETTE_GREY      Linear greyscale
 2  VIDEO_PALETTE_HI240     High 240 cube (BT848)
 3  VIDEO_PALETTE_RGB565    565 16 bit RGB
 4  VIDEO_PALETTE_RGB24     24bit RGB
 5  VIDEO_PALETTE_RGB32     32bit RGB
 6  VIDEO_PALETTE_RGB555    555 15bit RGB
 7  VIDEO_PALETTE_YUV422    YUV422 capture
 8  VIDEO_PALETTE_YUYV
 9  VIDEO_PALETTE_UYVY
 10 VIDEO_PALETTE_YUV420
 10 VIDEO_PALETTE_YUV411    YUV411 capture
 11 VIDEO_PALETTE_RAW       RAW capture (BT848)
 12 VIDEO_PALETTE_YUV422P   YUV 4:2:2 Planar
 13 VIDEO_PALETTE_YUV411P   YUV 4:1:1 Planar
 14 VIDEO_PALETTE_YUV420P   YUV 4:2:0 Planar
 15 VIDEO_PALETTE_YUV410P   YUV 4:1:0 Planar
 16 VIDEO_PALETTE_PLANAR
 17 VIDEO_PALETTE_COMPONENT</pre> </dd> 
 
<dd>(no default, depends on v4l-device)</dd></dl>
<dl> 
<dt><b>-z</b> &lt;<i>value</i>&gt;</dt> 
<dd><i>value</i> images are grabbed and immediately discarded. Only the last image is written to the output. This might be helpful if your v4l-device needs to take a couple of images to auto-adjust to the current light.</dd> 
<dt><b>-X</b></dt> 
<dd>Does not fork daemon process and keeps vgrabbj in daemon mode in foreground, attached to the terminal. Useful for debugging purpose. Not available in config file.</dd>
</dl> <h2>HARDWARE CONTROL OPTIONS</h2>
<p>With the following options you can control the hardware settings of your cam - if it is supported by your cam. Be aware that these options might break your hardware, as there is no check on what values are available, allowed, and supported by your hardware.</p>
<dl> 
<dt><b>-W</b> &lt;<i>value</i>&gt;</dt> 
<dd>Whiteness definition.</dd> 
<dt><b>-r</b> &lt;<i>value</i>&gt;</dt> 
<dd>Color definition.</dd> 
<dt><b>-x</b> &lt;<i>value</i>&gt;</dt> 
<dd>Contrast definition.</dd> 
<dt><b>-b</b> &lt;<i>value</i>&gt;</dt> 
<dd>Brightness definition.</dd> 
<dt><b>-u</b> &lt;<i>value</i>&gt;</dt> 
<dd>Hue definition.</dd>
</dl> <h2>TIMESTAMP OPTIONS</h2>
<p>The following options are available only if <b>vgrabbj</b> was compiled with the freetype library available. If you set any one of these options on the commandline timestamp will be enabled with default values for all other options.</p>
<dl> 
<dt><b>-e</b></dt> 
<dd>Switches timestamp to be used or not. Default is off, but may be overridden by config-file, so just try to enable this switch if there is no timestamp in the resulting image.</dd> 
<dt><b>-t</b> &lt;<i>filename</i>&gt;</dt> 
<dd>The TrueType font to be used for the timestamp (default <i>/usr/X11R6/lib/X11/fonts/TrueType/Arialn.ttf</i>)</dd> 
<dt><b>-T</b> &lt;<i>size</i>&gt;</dt> 
<dd>Set the fontsize to <i>size</i> for timestamp (3-100, default: 12).</dd> 
<dt><b>-p</b> &quot;&lt;<i>format-str</i>&gt;&quot;</dt> 
<dd>Defines the timestamp. <i>format-str</i> can be plain text or any strftime format and has to be enclosed with '&quot;&quot;' (default: &quot;%a, %e. %B %Y - %T&quot; - see <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) for details)</dd> 
<dt><b>-P</b> &lt;<i>value</i>&gt;</dt> 
<dd>Alignment of the timestamp in the image. Possible <i>value</i>:</dd>
<dd> <pre>0 = upper left,    1 = upper right,
2 = lower left,    3 = lower right,
4 = upper center,  5 = lower center</pre> </dd> 
 
<dd>(default: 1).</dd></dl>
<dl> 
<dt><b>-m</b> &lt;<i>value</i>&gt;</dt> 
<dd>Defines the blend between font background and image (1-100, default: 60).</dd> 
<dt><b>-B</b> &lt;<i>value</i>&gt;</dt> 
<dd><i>value</i> pixels will be used as border around the timestamp string (1-255, default: 2).</dd>
</dl> <h2>FTP OPTIONS</h2>
<p>There are no options for ftp-upload on the command line. This is due to the need to provide a password which would be visible via the <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) command. See <b>vgrabbj.conf</b> for details on how to set-up the ftp-upload option. Additionally, vgrabbj has to be compiled with libftp support.</p> <h2>BUGS</h2>
<p>%F in the archive time-string (year with century) causes memory corruption at a pentium-machine running vgrabbj (not validated). No further bugs are known at this time.</p> <h2>SEE ALSO</h2>
<p><b>vgrabbj.conf</b>(4), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was originally written by Michael Janssen &lt;janssen@cns.uni.edu&gt;, for the Debian GNU/Linux system and enhanced by Jens Gecius &lt;devel@gecius.de&gt;.</p>
