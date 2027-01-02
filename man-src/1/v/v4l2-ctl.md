---
title: "v4l2-ctl(1)"
name: "v4l2-ctl"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v4l2-ctl/"
description: "v4l2-ctl – An application to control video4linux drivers"
---

<p>v4l2-ctl – An application to control video4linux drivers</p> <h2>SYNOPSIS</h2>
<pre><code>v4l2-ctl [-h] [-d &lt;dev&gt;] [many other options]</code></pre><h2>DESCRIPTION</h2>
<p>The v4l2-ctl tool is used to control video4linux devices, either video, vbi, radio or swradio, both input and output. It is able to control almost any aspect of such devices covering the full V4L2 API.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b>, <b>--list-devices</b></dt> 
<dd>List all v4l devices. If <b>-z</b> was given, then list just the devices of the media device with the bus info string as specified by the <b>-z</b> option.</dd> 
<dt><b>-d</b>, <b>--device</b> <i>&lt;dev&gt;</i></dt> 
<dd>Use device <i>&lt;dev&gt;</i> as the V4L2 device. if <i>&lt;dev&gt;</i> starts with a digit, then /dev/video<i>&lt;dev&gt;</i> is used Otherwise if <b>-z</b> was specified earlier, then <i>&lt;dev&gt;</i> is the entity name or interface ID (if prefixed with 0x) as found in the topology of the media device with the bus info string as specified by the <b>-z</b> option.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Turn on verbose reporting.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>-w</b>, <b>--wrapper</b></dt> 
<dd>Use the libv4l2 wrapper library for all V4L2 device accesses. By default v4l2-ctl will directly access the V4L2 device, but with this option all access will go via this wrapper library.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Prints the help message.</dd> 
<dt><b>--help-io</b></dt> 
<dd>Prints the help message for all options that get/set/list inputs and outputs, both video and audio.</dd> 
<dt><b>--help-meta</b></dt> 
<dd>Prints the help message for all options that get/set/list metadata formats.</dd> 
<dt><b>--help-misc</b></dt> 
<dd>Prints the help message for miscellaneous options.</dd> 
<dt><b>--help-overlay</b></dt> 
<dd>Prints the help message for all options that get/set/list overlay and framebuffer formats.</dd> 
<dt><b>--help-sdr</b></dt> 
<dd>Prints the help message for all options that get/set/list software defined radio formats.</dd> 
<dt><b>--help-selection</b></dt> 
<dd>Prints the help message for all options that deal with selections (cropping and composing).</dd> 
<dt><b>--help-stds</b></dt> 
<dd>Prints the help message for all options that deal with SDTV standards and Digital Video timings.</dd> 
<dt><b>--help-streaming</b></dt> 
<dd>Prints the help message for all options that deal with streaming.</dd> 
<dt><b>--help-subdev</b></dt> 
<dd>Prints the help message for all options that deal with v4l-subdevX devices.</dd> 
<dt><b>--help-tuner</b></dt> 
<dd>Prints the help message for all options that deal with tuners and modulators.</dd> 
<dt><b>--help-vbi</b></dt> 
<dd>Prints the help message for all options that get/set/list VBI formats.</dd> 
<dt><b>--help-vidcap</b></dt> 
<dd>Prints the help message for all options that get/set/list video capture formats.</dd> 
<dt><b>--help-vidout</b></dt> 
<dd>Prints the help message for all options that get/set/list video output formats.</dd> 
<dt><b>--help-edid</b></dt> 
<dd>Prints the help message for all options that get/set EDIDs.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Prints the help message for all options.</dd> 
<dt><b>--all</b></dt> 
<dd>Display all information available.</dd> 
<dt><b>-C</b>, <b>--get-ctrl</b> <i>&lt;ctrl&gt;</i>[,<i>&lt;ctrl&gt;</i>...]</dt> 
<dd>Get the value of the controls [VIDIOC_G_EXT_CTRLS].</dd> 
<dt><b>-c</b>, <b>--set-ctrl</b> <i>&lt;ctrl&gt;</i>=<i>&lt;val&gt;</i>[,<i>&lt;ctrl&gt;</i>=<i>&lt;val&gt;</i>...]</dt> 
<dd>Set the value of the controls [VIDIOC_S_EXT_CTRLS].</dd> 
<dt><b>-D</b>, <b>--info</b></dt> 
<dd>Show driver info [VIDIOC_QUERYCAP].</dd> 
<dt><b>-e</b>, <b>--out-device</b> <i>&lt;dev&gt;</i></dt> 
<dd>Use device <i>&lt;dev&gt;</i> for output streams instead of the default device as set with <b>--device</b>. If <i>&lt;dev&gt;</i> starts with a digit, then /dev/video<i>&lt;dev&gt;</i> is used. Otherwise if <b>-z</b> was specified earlier, then <i>&lt;dev&gt;</i> is the entity name or interface ID (if prefixed with 0x) as found in the topology of the media device with the bus info string as specified by the <b>-z</b> option.</dd> 
<dt><b>-E</b>, <b>--export-device</b> <i>&lt;dev&gt;</i></dt> 
<dd>Use device <i>&lt;dev&gt;</i> for exporting DMA buffers. If <i>&lt;dev&gt;</i> starts with a digit, then /dev/video<i>&lt;dev&gt;</i> is used. Otherwise if <b>-z</b> was specified earlier, then <i>&lt;dev&gt;</i> is the entity name or interface ID (if prefixed with 0x) as found in the topology of the media device with the bus info string as specified by the <b>-z</b> option.</dd> 
<dt><b>-z</b>, <b>--media-bus-info</b> <i>&lt;bus-info&gt;</i></dt> 
<dd>Find the media device with the given <i>&lt;bus-info&gt;</i> string. If set, then <b>-d</b>, <b>-e</b> and <b>-E</b> options can use the entity name or interface ID to refer to the device nodes. Example: v4l2-ctl -z platform:vivid-000 -d vivid-000-vid-cap</dd> 
<dt><b>-k</b>, <b>--concise</b></dt> 
<dd>Be more concise if possible.</dd> 
<dt><b>-l</b>, <b>--list-ctrls</b></dt> 
<dd>Display all controls and their values [VIDIOC_QUERYCTRL].</dd> 
<dt><b>-L</b>, <b>--list-ctrls-menus</b></dt> 
<dd>Display all controls and their menus [VIDIOC_QUERYMENU].</dd> 
<dt><b>-r</b>, <b>--subset</b> <i>&lt;ctrl&gt;</i>[,<i>&lt;offset&gt;</i>,<i>&lt;size&gt;</i>]+</dt> 
<dd>The subset of the N-dimensional array to get/set for control <i>&lt;ctrl&gt;</i>, for every dimension an (<i>&lt;offset&gt;</i>, <i>&lt;size&gt;</i>) tuple is given.</dd> 
<dt><b>--list-devices-input</b> <i>&lt;name&gt;</i></dt> 
<dd>Same as <b>--list-devices</b>, but only show devices with a current input name that matches <i>&lt;name&gt;</i>.</dd> 
<dt><b>--list-devices-output</b> <i>&lt;name&gt;</i></dt> 
<dd>Same as <b>--list-devices</b>, but only show devices with a current output name that matches <i>&lt;name&gt;</i>.</dd> 
<dt><b>--log-status</b></dt> 
<dd>Log the board status in the kernel log [VIDIOC_LOG_STATUS].</dd> 
<dt><b>--get-priority</b></dt> 
<dd>Query the current access priority [VIDIOC_G_PRIORITY].</dd> 
<dt><b>--set-priority</b> <i>&lt;prio&gt;</i></dt> 
<dd>Set the new access priority [VIDIOC_S_PRIORITY]. <i>&lt;prio&gt;</i> is 1 (background), 2 (interactive) or 3 (record).</dd> 
<dt><b>--silent</b></dt> 
<dd>Only set the result code, do not print any messages.</dd> 
<dt><b>--sleep</b> <i>&lt;secs&gt;</i></dt> 
<dd>Sleep <i>&lt;secs&gt;</i>, call QUERYCAP and close the file handle.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, it returns 0. Otherwise, it will return the error code.</p> <h2>EXAMPLES</h2>
<p>Query the device information of /dev/video1:</p>
<p>	v4l2-ctl -d1 -D</p>
<p>Stream video using MMAP stream I/O from /dev/video0:</p>
<p>	v4l2-ctl -d0 --stream-mmap</p>
<p>Stream one frame of video from /dev/video0 and store it in a file:</p>
<p>	v4l2-ctl --stream-mmap --stream-count=1 --stream-to=file.raw</p>
<p>Stream video from /dev/video0 and stream it over the network:</p>
<p>	v4l2-ctl --stream-mmap --stream-to-host &lt;hostname&gt;</p>
<p>Use 'qvidcap -p' on the host to view the video.</p>
<p>Stream video from /dev/video0 using DMABUFs exported from /dev/video2:</p>
<p>	v4l2-ctl --stream-dmabuf --export-device /dev/video2</p>
<p>Stream video from a memory-to-memory device:</p>
<p>	v4l2-ctl --stream-mmap --stream-out-mmap</p>
<p>Stream video from a capture video device (/dev/video1) to an output video device (/dev/video2):</p>
<p>	v4l2-ctl -d1 --stream-mmap --out-device /dev/video2 --stream-out-dmabuf</p>
 <h2>BUGS</h2>
<p>This manual page is a work in progress.</p>
<p>Bug reports or questions about this utility should be sent to the linux-media@vger.kernel.org mailinglist.</p>
