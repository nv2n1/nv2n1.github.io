---
title: "v4l2-compliance(1)"
name: "v4l2-compliance"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v4l2-compliance/"
description: "v4l2-compliance – An application to test video4linux drivers"
---

<p>v4l2-compliance – An application to test video4linux drivers</p> <h2>SYNOPSIS</h2>
<pre><code>v4l2-compliance [-h] [-d &lt;dev&gt;] [many other options]</code></pre><h2>DESCRIPTION</h2>
<p>The v4l2-compliance tool is used to test video4linux devices, either video, vbi, radio or swradio, both input and output. It attempts to test almost all aspects of a V4L2 device and it covers almost all V4L2 ioctls. It has very good support for video capture and output, VBI capture and output and (software) radio tuning and transmitting.</p>
<p>The support for memory-to-memory devices is limited at the moment.</p>
<p>If you have questions about v4l2-compliance then mail those to the linux-media@vger.kernel.org mailinglist.</p>
<p>When testing a driver always compile the utility from the latest source code from the git repository (http://git.linuxtv.org/cgit.cgi/v4l-utils.git/). The version supplied by linux distributions is almost certainly too old.</p>
<p>In addition, if a test fails then it will output the source and line where the failure occurred, so you often need access to the source code to see what that test is all about.</p>
<p>Note that v4l2-compliance not only tests for compliance against the V4L2 API, but also whether the driver is using all the correct frameworks. These frameworks often automatically provide ioctls that are strictly speaking optional, but that come for free if you use those frameworks. By requiring their presence the v4l2-compliance utility will enforce their use.</p>
<p>If you want to submit a new V4L2 driver, then that driver must pass the v4l2-compliance tests without fails. The best method of using this tool to test your driver is to first test without any streaming options and fix any failures from the first reported failure to the last. Sometimes earlier failures can generate later failures, so just start fixing them in order and test again after each fix.</p>
<p>Next test your driver with the <b>-s</b> option to do the basic streaming tests. This requires that there is a valid input or output.</p>
<p>Whenever you run v4l2-compliance it will save the current driver state and restore it after all tests are done (including when you press Ctrl-C). All the streaming tests are performed using the saved configuration. This makes it possible to prepare for the streaming tests by configuring the device before calling v4l2-compliance.</p>
<p>Finally you should test your driver using the <b>-f</b> and <b>-c</b> options to verify that all video pixel formats are correctly supported. You need to perform all three streaming tests for all inputs and outputs. You can use the <b>-a</b> option to automate that if that is possible for your hardware.</p>
<p>If your driver passes all tests, then your can be confident that your driver is in very good shape!</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--device</b> <i>&lt;dev&gt;</i></dt> 
<dd>Use device <i>&lt;dev&gt;</i> as the video device. If <i>&lt;dev&gt;</i> is a number, then /dev/video<i>&lt;dev&gt;</i> is used. Otherwise if <b>-z</b> was specified earlier, then <i>&lt;dev&gt;</i> is the entity name or interface ID (if prefixed with 0x) as found in the topology of the media device with the bus info string as specified by the <b>-z</b> option.</dd> 
<dt><b>-V</b>, <b>--vbi-device</b> <i>&lt;dev&gt;</i></dt> 
<dd>Use device <i>&lt;dev&gt;</i> as the vbi device. If <i>&lt;dev&gt;</i> is a number, then /dev/vbi<i>&lt;dev&gt;</i> is used. Otherwise if <b>-z</b> was specified earlier, then <i>&lt;dev&gt;</i> is the entity name or interface ID (if prefixed with 0x) as found in the topology of the media device with the bus info string as specified by the <b>-z</b> option.</dd> 
<dt><b>-r</b>, <b>--radio-device</b> <i>&lt;dev&gt;</i></dt> 
<dd>Use device <i>&lt;dev&gt;</i> as the radio device. If <i>&lt;dev&gt;</i> is a number, then /dev/radio<i>&lt;dev&gt;</i> is used. Otherwise if <b>-z</b> was specified earlier, then <i>&lt;dev&gt;</i> is the entity name or interface ID (if prefixed with 0x) as found in the topology of the media device with the bus info string as specified by the <b>-z</b> option.</dd> 
<dt><b>-S</b>, <b>--sdr-device</b> <i>&lt;dev&gt;</i></dt> 
<dd>Use device <i>&lt;dev&gt;</i> as the SDR device. If <i>&lt;dev&gt;</i> is a number, then /dev/swradio<i>&lt;dev&gt;</i> is used. Otherwise if <b>-z</b> was specified earlier, then <i>&lt;dev&gt;</i> is the entity name or interface ID (if prefixed with 0x) as found in the topology of the media device with the bus info string as specified by the <b>-z</b> option.</dd> 
<dt><b>-t</b>, <b>--touch-device</b> <i>&lt;dev&gt;</i></dt> 
<dd>Use device <i>&lt;dev&gt;</i> as the touch device. If <i>&lt;dev&gt;</i> is a number, then /dev/v4l-touch<i>&lt;dev&gt;</i> is used. Otherwise if <b>-z</b> was specified earlier, then <i>&lt;dev&gt;</i> is the entity name or interface ID (if prefixed with 0x) as found in the topology of the media device with the bus info string as specified by the <b>-z</b> option.</dd> 
<dt><b>-u</b>, <b>--subdev-device</b> <i>&lt;dev&gt;</i></dt> 
<dd>Use device <i>&lt;dev&gt;</i> as the v4l-subdevX device. If <i>&lt;dev&gt;</i> is a number, then /dev/v4l-subdev<i>&lt;dev&gt;</i> is used. Otherwise if <b>-z</b> was specified earlier, then <i>&lt;dev&gt;</i> is the entity name <b>-e</b>, <b>--exp-buf-device</b> <i>&lt;dev&gt;</i> Use device <i>&lt;dev&gt;</i> as the video device used to export DMABUFfers for doing DMABUF streaming tests. If <i>&lt;dev&gt;</i> is a number, then /dev/video<i>&lt;dev&gt;</i> is used. Otherwise if <b>-z</b> was specified earlier, then <i>&lt;dev&gt;</i> is the entity name or interface ID (if prefixed with 0x) as found in the topology of the media device with the bus info string as specified by the <b>-z</b> option. If this option is not specified, then the DMABUF streaming tests will be skipped.</dd> 
<dt><b>-z</b>, <b>--media-bus-info</b> <i>&lt;bus-info&gt;</i></dt> 
<dd>Find the media device with the given bus info string. If set, then the options above can use the entity name or interface ID to refer to the device nodes. Example: v4l2-compliance -z platform:vivid-000 -d vivid-000-vid-cap</dd> 
<dt><b>-m</b>, <b>--media-device</b> <i>&lt;dev&gt;</i></dt> 
<dd>Use device <i>&lt;dev&gt;</i> as the media controller device. Besides this device it also tests all interfaces it finds. If <i>&lt;dev&gt;</i> starts with a digit, then /dev/media<i>&lt;dev&gt;</i> is used. If <i>&lt;dev&gt;</i> doesn't exist, then attempt to find a media device with a bus info string equal to <i>&lt;dev&gt;</i>. Example: v4l2-compliance -m platform:vivid-000</dd> 
<dt><b>-M</b>, <b>--media-device-only</b> <i>&lt;dev&gt;</i></dt> 
<dd>Use device <i>&lt;dev&gt;</i> as the media controller device. Only test this device, don't walk over all the interfaces. If <i>&lt;dev&gt;</i> starts with a digit, then /dev/media<i>&lt;dev&gt;</i> is used. If <i>&lt;dev&gt;</i> doesn't exist, then attempt to find a media device with a bus info string equal to <i>&lt;dev&gt;</i>. Example: v4l2-compliance -M platform:vivid-000</dd> 
<dt><b>--stream-from</b> <i>[&lt;pixelformat&gt;=]&lt;file&gt;</i>, <b>--stream-from-hdr</b> <i>[&lt;pixelformat&gt;=]&lt;file&gt;</i></dt> 
<dd>Use the contents of the file to fill in output buffers. If the fourcc of the pixelformat is given, then use the file for output buffers using that pixelformat only. The --stream-from-hdr variant uses the format written by v4l2-ctl --stream-to-hdr where the payload sizes for each buffer are stored in a header. Useful for compressed formats.</dd> 
<dt><b>-s</b>, <b>--streaming</b> <i>&lt;count&gt;</i></dt> 
<dd>Enable the streaming tests. Set &lt;count&gt; to the number of frames to stream (default 60). This requires that before v4l2-compliance is called the device has been configured with a valid input (or output) and frequency (when the device has a tuner). For DMABUF testing --expbuf-device needs to be set as well. <p>The configuration of the driver at the time v4l2-compliance was called will be used for the streaming tests.</p> </dd> 
<dt><b>-f</b>, <b>--stream-all-formats</b> <i>[&lt;count&gt;]</i></dt> 
<dd>Test whether all available formats can be streamed. This attempts to stream using MMAP mode or read/write (if V4L2_MEMORY_MMAP is not available) for one second for all formats, at all sizes, at all intervals and with all field values. In addition, if the driver supports scaling, cropping or composing it will test that as well in various combinations. If the driver supports a lot of combinations then this test can take a long time. If <i>&lt;count&gt;</i> is given, then stream for that many frames instead of for one second. <p>The configuration of the driver at the time v4l2-compliance was called will be used for the streaming tests.</p> </dd> 
<dt><b>-c</b>, <b>--stream-all-color</b> <b>color</b>=<i>red|green|blue</i>,<b>skip</b>=<i>&lt;skip&gt;</i>,<b>perc</b>=<i>&lt;perc&gt;</i></dt> 
<dd>For all supported, non-compressed formats stream &lt;skip + 1&gt; frames. For the last frame go over all pixels and calculate which of the R, G and B color components of a pixel has the highest value and count that as a red, green or blue pixel. The test succeeds if at least <i>perc</i> percent of the frame has the given <i>color</i>. This requires that a valid and predominantly red, green or blue video signal is present on the input(s). If <i>skip</i> is not specified, then just capture the first frame. A non-zero <i>skip</i> value is useful if it takes a few frames for the device to calibrate. If <i>perc</i> is not specified, then this defaults to 90%. <p>Most signal generators are able to generate pure red, blue or green video. For cameras you can print a completely red, green or blue picture and hold it before the camera.</p> <p>The goal of this test is to determine if all pixel formats will interpret the red, green and blue colors correctly and that no color components are swapped.</p> <p>The configuration of the driver at the time v4l2-compliance was called will be used for the streaming tests.</p> </dd> 
<dt><b>-a</b>, <b>--stream-all-io</b></dt> 
<dd>Do the <b>-s</b>, <b>-c</b> and <b>-f</b> streaming tests for all inputs or outputs instead of just the current input or output. This requires that a valid video signal is present on all inputs or that all outputs are hooked up.</dd> 
<dt><b>-E</b>, <b>--exit-on-fail</b></dt> 
<dd>Exit this application when the first failure occurs instead of continuing with a possible inconsistent state.</dd> 
<dt><b>-C</b>, <b>--color</b> <i>&lt;when&gt;</i></dt> 
<dd>Highlight OK/warn/fail/FAIL strings with colors. OK is marked green, warn is marked bold, and fail/FAIL are marked bright red if enabled. <i>&lt;when&gt;</i> can be <i>always</i>, <i>never</i>, or <i>auto</i> (the default).</dd> 
<dt><b>-n</b>, <b>--no-warnings</b></dt> 
<dd>Turn off warning messages. They are still counted in the summary, but you won't see them.</dd> 
<dt><b>-P</b>, <b>--no-progress</b></dt> 
<dd>Turn off progress messages. Useful when redirecting the output to a file.</dd> 
<dt><b>-T</b>, <b>--trace</b></dt> 
<dd>Trace all called ioctls.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Turn on verbose reporting.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-w</b>, <b>--wrapper</b></dt> 
<dd>Use the libv4l2 wrapper library for all V4L2 device accesses. Note that doing this will cause some tests to fail because the libv4l2 library isn't fully V4L2 compliant. By default v4l2-compliance will bypass libv4l2 and access the V4L2 devices directly.</dd> 
<dt><b>-W</b>, <b>--exit-on-warn</b></dt> 
<dd>Exit this application when the first warning occurs instead of continuing.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Prints the help message.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, it returns 0. Otherwise, it will return the error code.</p> <h2>BUGS</h2>
<p>This is a work in progress, and every so often it turns out that some tests done by v4l2-compliance are too strict or plain wrong. If you suspect that might be the case, then report such bugs to the linux-media@vger.kernel.org mailinglist.</p>
