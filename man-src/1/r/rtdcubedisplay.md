---
title: "rtdCubeDisplay(1)"
name: "rtdcubedisplay"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rtdcubedisplay/"
description: "rtdCubeDisplay – simple FITS cube display program"
---

<p>rtdCubeDisplay – simple FITS cube display program</p> <h2>SYNOPSIS</h2>
<pre><code>rtdCubeDisplay -f &lt;filename&gt; -c &lt;cameraname&gt; [-l] [-t msec] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>rtdCubeDisplay displays FITS cube images for the real-time display. By specifying a FITS cube file (option -f) and a camera name (option -c) the images are extracted from the file and an image event is sent to the rtdServer. In order to display the image a rtd widget application e.g. 'rtd' must register to the same camera name as specified above. For the 'rtd' application this is done by setting the RTD_CAMERA environment.</p>
<dl> 
<dt><b>-f &lt;filename&gt;</b></dt> 
<dd>FITS cube images</dd> 
<dt><b>-c &lt;cameraname&gt;</b></dt> 
<dd>Camera name to identify real time source</dd> 
<dt><b>-l</b></dt> 
<dd>Loop indefinetly</dd> 
<dt><b>-t msec</b></dt> 
<dd>Delay time between cube images (in msec) default 500 ms</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode</dd>
</dl> <h2>SEE ALSO</h2>
<p>rtd(1),rtdServer(1),rtcClient(1)</p>
