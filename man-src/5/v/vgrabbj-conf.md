---
title: "vgrabbj.conf(5)"
name: "vgrabbj-conf"
section: "5"
letter: "v"
url: "/docs/linux/man/5-vgrabbj-conf/"
description: "vgrabbj.conf – configuration file for vgrabbj"
---

<p><b>vgrabbj.conf</b> - configuration file for vgrabbj</p> <h2>OVERVIEW</h2>
<p>vgrabbj purpose is to read data from a v4l-device and put it in a file, formatted as jpeg, png, or pnm. Except for the ftp-options described below everything can also handled on the commandline. Here the configuration statements are described.</p>
<p>Syntax is &lt;keyword&gt; &lt;value&gt;. Comments start with a ';' or '#'. Those lines are ignored by vgrabbj. Case of the keywords and named options doesn't matter except for the timestamp option as well as any filename.</p>
<p>The configuration file is parsed line by line. If any keyword appears twice or more often, the last one is the one used.</p>
<p>On startup, the pre-defined configuration file /etc/vgrabbj.conf is read. Then, commandline parameters are evaluated one by one, the last is the most significant, if one option is provide twice or more often. Same applies for the commandline parameter -c &lt;config-file&gt;.</p> <h2>GENERAL OPTIONS</h2>
<dl> 
<dt><b>DaemonSeconds</b> <i>seconds</i></dt> 
<dd>Daemonize &amp; loop with <i>seconds</i> intervals (min. 1).</dd> 
<dt><b>Daemon</b> <i>microseconds</i></dt> 
<dd>Daemonize &amp; loop <i>microseconds</i> intervals (min. 1). Same as <b>-l</b> except you can control it more precisely.</dd> 
<dt><b>AutoBrightness</b> <i>On</i>|<i>Off</i></dt> 
<dd>Defines if vgrabbj's brightness adjustment is used. This option works only if the device supports data fetch via read and RGB24 videopalette. See <b>ForcePalette</b> on how-to set RGB24. Some device do not support RGB24, hence, <b>Brightness</b> is ignored.</dd> 
<dt><b>ImageQuality</b> <i>quality</i></dt> 
<dd>Sets the quality of a jpeg output to <i>quality</i> (1-100, default: 75).</dd> 
<dt><b>ImageSize</b> <i>imagesize</i></dt> 
<dd>Sets the imagesize of input device, where <i>imagesize</i> is one of:</dd>
<dd> <pre> sqcif= 128x96,     qsif = 160x120, 
 qcif = 176x144,    sif  = 320x240, 
 cif  = 352x288,    vga  = 640x480, 
 svga = 800x600,    xga  = 1024x768, 
 sxga = 1280x1024,  uxga = 1600x1200, </pre> </dd> 
 
<dd>(default: cif)</dd></dl>
<dl> 
<dt><b>ImageWidth</b> <i>width</i></dt> 
<dd>Sets the width of the image to <i>width</i>. Needs <b>-H</b>. The v4l-device has to support the image width you set with this option.</dd> 
<dt><b>ImageHeight</b> <i>height</i></dt> 
<dd>Sets the height of the image to <i>height</i>. Needs <b>-w</b>. The v4l-device has to support the image height you set with this option.</dd> 
<dt><b>OutputFormat</b> <i>format</i></dt> 
<dd>Sets the output to <i>format</i> (either <b>jpeg</b>, <b>png</b>, or <b>pnm</b>, default: jpeg). Alternative, you may provide jpg for jpeg.</dd> 
<dt><b>OutputFile</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Output is written to <i>filename</i> (default: <i>/dev/stdout</i>)</dd> 
<dt><b>Archive</b> &lt;<i>path/filename</i>&gt;</dt> 
<dd>Additional output is written to <i>path/filename</i> (default: <i>not set</i>), whereas the path-filename can include any strftime component. The path- filename must not be on a different filesystem as the output defined above. Additionally, you need to take care of the number of files stored. There is no upper ceiling for archiving.</dd> 
<dt><b>VideoDevice</b> &lt;<i>device</i>&gt;</dt> 
<dd>Sets the input device to <i>device</i> (default: <i>/dev/video</i>)</dd> 
<dt><b>OpenOnce</b> <i>On</i>|<i>Off</i></dt> 
<dd>Defines if <b>vgrabbj</b> opens the device only while image data is grabbed (<i>Off</i>) or keeps it opened while it is running (<i>On</i>). Setting it to <i>Off</i> is helpful if you need access to the device besides vgrabbj. This use is discouraged though, due to possible problems with memory fragmentation. Default is <i>On</i>.</dd> 
<dt><b>SetImageSize</b> <i>On</i>|<i>Off</i></dt> 
<dd>Defines if the image size (see <b>-i</b>, <b>-H</b>, and <b>-w</b>) of the device is set by vgrabbj. Necessary for certain v4l-devices which do not support to be set to a particular image size (e.g. IBM-usb-cam, QuickCam). For these devices you have to specify the size at module load time. Default is <i>On</i>.</dd> 
<dt><b>SwitchColor</b> <i>On</i>|<i>Off</i></dt> 
<dd>Switches colormap from BGR to RGB (or vice versa) if set to <i>On</i>. Default is <i>Off</i>. Use if you have odd colors.</dd> 
<dt><b>SwapRL</b> <i>On</i>|<i>Off</i></dt> 
<dd>Swaps left and right of the image like a mirror. Default: Off. is <i>Off</i>.</dd> 
<dt><b>SwapTB</b> <i>On</i>|<i>Off</i></dt> 
<dd>Swaps top and bottom of the image like a mirror. Default: Off. is <i>Off</i>.</dd> 
<dt><b>NoUseMmap</b> <i>On</i>|<i>Off</i></dt> 
<dd>Turns off the use of mmap'ed (better) memory allocation for grabbing frames. Some (very rare) cams cannot use mmap'ed memory and have to use read. If you want to switch easily, use this switch. If you don't know what I'm talking about, leafe it like it is: Default is <i>Off</i>.</dd> 
<dt><b>DebugLevel</b> <i>value</i></dt> 
<dd>Sets the loglevel of vgrabbj. Valid for <i>value</i> are 0, 2, 3, 4, 6, 7 (default: 4). 0 means no messages at all, 7 is debug. Don't use 7 if you are running vgrabbj in daemon mode, it'll surely fill your syslog. Be aware, that loglevel 7 will also post you ftp-password (if defined) in the logfile!</dd> 
<dt><b>UseTmpOut</b> <i>On</i>|<i>Off</i></dt> 
<dd>Sets the use of the temporary outputfile. Default is <i>On</i>. Ignored in case the default output (<i>/dev/stdout</i>) is used. If set to <i>Off</i>, the data is written directly to the file defined by <b>OutputFile</b>. <p>If <i>filename</i> is different from <i>/dev/stdout</i> (given via <b>-f</b> parameter or <i>OutputFile</i>, vgrabbj defaults to use a temporary file called <i>filename</i>.tmp to write the image. This file is then renamed to <i>filename</i> to shorten the time period corrupt data may be read from <i>filename</i>.</p> </dd> 
<dt><b>Exec</b> <i>commands</i></dt> 
<dd>Ask vgrabbj to launch an external program. May be used to pass the picture through ImageMagick or others filters. The first '%s' instance in the command line will be replaced with filename. If <b>UseTmpOut</b> is <i>On</i>, <i>commands</i> will be run before the file is renamed.</dd> 
<dt><b>ForcePalette</b> <i>palette</i></dt> 
<dd>Force the usage of the specified <i>palette</i>. If <i>palette</i> is not supported by either <b>vgrabbj</b> or the v4l-device, fallback to a palette supported by both is provided. If no common denominator is available, vgrabbj exits. Supported palettes are marked with * below. Possible values are (copy from videodev.h):</dd>
<dd> <pre> 1  VIDEO_PALETTE_GREY      Linear greyscale
 2  VIDEO_PALETTE_HI240     High 240 cube (BT848)
 3  VIDEO_PALETTE_RGB565    565 16 bit RGB
 4 *VIDEO_PALETTE_RGB24     24bit RGB
 5 *VIDEO_PALETTE_RGB32     32bit RGB
 6  VIDEO_PALETTE_RGB555    555 15bit RGB
 7 *VIDEO_PALETTE_YUV422    YUV422 capture
 8 *VIDEO_PALETTE_YUYV
 9 *VIDEO_PALETTE_UYVY
 10*VIDEO_PALETTE_YUV420
 10 VIDEO_PALETTE_YUV411    YUV411 capture
 11 VIDEO_PALETTE_RAW       RAW capture (BT848)
 12 VIDEO_PALETTE_YUV422P   YUV 4:2:2 Planar
 13 VIDEO_PALETTE_YUV411P   YUV 4:1:1 Planar
 14*VIDEO_PALETTE_YUV420P   YUV 4:2:0 Planar
 15 VIDEO_PALETTE_YUV410P   YUV 4:1:0 Planar
 16 VIDEO_PALETTE_PLANAR
 17 VIDEO_PALETTE_COMPONENT</pre> </dd> 
 
<dd>(no default, depends on v4l-device).</dd></dl>
<dl> 
<dt><b>DiscardFrames</b> <i>value</i></dt> 
<dd><i>value</i> images are grabbed and immediately discarded. Only the last image is written to the output. This might be helpful if your v4l-device needs to take a couple of images to auto-adjust to the current light.</dd>
</dl> <h2>ARCHIVE OPTIONS</h2>
<p>The following options are useful if you want to keep a certain amount of images in an archive. Currently, the archive is only supported if kept on the same filesystem as the images taken.</p>
<dl> 
<dt><b>Archive</b> &lt;<i>archive-filename-pattern</i>&gt;</dt> 
<dd>The <i>archive-filename-pattern</i> is evaluated as a timestring, hence the same applies as to <b>TimeStamp</b> (see below, default: /tmp/arch/cam-%Y-%d-%m-%H-%M-%S.jpg)</dd> 
<dt><b>ArchiveEach</b> &lt;<i>value</i>&gt;</dt> 
<dd>Defines how many images have to be taken before a copy is made for the archive. E.g. if defined 1, each image is put in the archive; if defined 5 every fifth image is put in the archive.</dd> 
<dt><b>ArchiveMax</b> &lt;<i>value</i>&gt;</dt> 
<dd>Sets the maximum number of images to be put in the archive.</dd>
</dl> <h2>TIMESTAMP OPTIONS</h2>
<p>The following options are available only if vgrabbj was compiled with the freetype library available. The timestamp will only be enabled if all values evaluated (including defaults) lead to a valid configuration and UseTimestamp is set to On.</p>
<dl> 
<dt><b>UseTimestamp</b> <i>On</i>|<i>Off</i></dt> 
<dd>This is the essential setting to enable timestamps if defined in the config file. Without this being set to On, it just won't work (although, if there are options set to have an invalid configuration, it won't work either). This is different to the handling on the commandline.</dd> 
<dt><b>FontFile</b> <i>filename</i></dt> 
<dd>The TrueType font to be used for the timestamp (default <i>/usr/X11R6/lib/X11/fonts/TrueType/Arialn.ttf</i>).</dd> 
<dt><b>FontSize</b> <i>size</i></dt> 
<dd>Set the fontsize to <i>size</i> for timestamp (3-100, default: 12).</dd> 
<dt><b>TimeStamp</b> <i>format-str</i></dt> 
<dd>Defines the timestamp. <i>format-str</i> can be plain text or any strftime format. Any '&quot;&quot;' at the beginning or the end will be eliminated for compatibility reasons, i.e. they are not necessary (default: &quot;%a, %e. %B %Y - %T&quot; - see <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) for details).</dd> 
<dt><b>Position</b> <i>value</i></dt> 
<dd>Alignment of the timestamp in the image. Possible <i>value</i>:</dd>
<dd> <pre>ul = upper left,    ur = upper right,
ll = lower left,    lr = lower right,
uc = upper center,  lc = lower center</pre> </dd> 
 
<dd>(default: upper right). You can use either the short or the long version.</dd></dl>
<dl> 
<dt><b>Blend</b> <i>value</i></dt> 
<dd>Defines the blend between font background and image (1-100, default: 60).</dd> 
<dt><b>BorderSize</b> <i>value</i></dt> 
<dd><i>value</i> pixels will be used as border around the timestamp string (1-255, default: 2).</dd>
</dl> <h2>FTP OPTIONS</h2>
<p>There are no options for ftp-upload on the command line. This is due to the need to provide a password which would be visible via the <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) command.</p>
<dl> 
<dt><b>EnableFtp</b> <i>On</i>|<i>Off</i></dt> 
<dd>Ftp-Connection will only be opened if set to <i>On</i>. Be aware that this might bring up a dial-up connection. See also <b>KeepAlive</b>. (default: Off)</dd> 
<dt><b>RemoteHost</b> <i>hostname</i></dt> 
<dd>Host to which a ftp-connection will be established everytime an image has been written (see also: <b>Daemon</b>, <b>DaemonSeconds</b>, <b>KeepAlive</b>, default: camimage.jpg).</dd> 
<dt><b>RemoteDir</b> <i>path</i></dt> 
<dd>The <i>path</i> consists of the full path on the remote host defined by <b>RemoteHost</b> (default: /).</dd> 
<dt><b>RemoteImageName</b> <i>filename</i></dt> 
<dd>The <i>filename</i> consists of the full path and filename on the remote host defined by <b>RemoteHost</b> (default: foo.bar.com).</dd> 
<dt><b>Username</b> <i>username</i></dt> 
<dd>The name of the user to log on the remote ftp-server (default: foo).</dd> 
<dt><b>Password</b> <i>password</i></dt> 
<dd>The password of the user to log on the remote ftp-server (default: bar). Be aware, that the password is kept unencrypted in memory, it might be read by others.</dd> 
<dt><b>KeepAlive</b> <i>On</i>|<i>Off</i></dt> 
<dd>If set to <i>On</i>, the connection will be kept. This will cause a dial-up line to be up all the time, which in turn may cost a lot of money! If set to <i>Off</i>, the connection will be established after an image was written to the <b>OutputFile</b>. After transmission, the ftp-connection will be ended. This may also result in phone charges, for which Author takes no responsibility. See License.</dd> 
<dt><b>Passive</b> <i>On</i>|<i>Off</i></dt> 
<dd>If set to <i>On</i>, passive ftp will be used. This can help connecting to ftp servers from the inside of a NAT-ed network.</dd> 
<dt><b>TryHarder</b> <i>On</i>|<i>Off</i></dt> 
<dd>Not implemented, yet.</dd>
</dl> <h2>HARDWARE SETTINGS</h2>
<p>With the following options you may alter the settings of your hardware (the cam), if supported by the cam. Be aware, this might break your hardware, as there are no checks if the values supplied are valid, allowed, or supported!</p>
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
</dl> <h2>BUGS</h2>
<p>At my own machine running vgrabbj, the %F in a Archive-Filename causes memory corruption. This is not validated by any other machine. No further bugs are known at this time.</p> <h2>SEE ALSO</h2>
<p><b>vgrabbj</b>(1), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3), <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was originally written by Michael Janssen &lt;janssen@cns.uni.edu&gt;, for the Debian GNU/Linux system and enhanced by Jens Gecius &lt;devel@gecius.de&gt;.</p>
