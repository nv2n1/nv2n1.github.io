---
title: "xv(3)"
name: "xv"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xv/"
description: "Xv – X Window System video extension"
---

<p>Xv – X Window System video extension</p> <h2>DESCRIPTION</h2>
<p>The X Video Extension (Xv) extension provides support for video adaptors attached to an X display. It takes the approach that a display may have one or more video adaptors, each of which has one or more ports through which independent video streams pass.</p>
<p>An adaptor may be able to display video in a drawable, capture video from a drawable, or both. It translates between video encoding (NTSC, PAL, SECAM, etc...) and drawable format (depth and visual-id pair). An adaptor may support multiple video encodings and/or multiple drawable formats.</p>
<p>Clients use <b><a href="/docs/linux/man/3-xv/">Xv</a></b>(3) to gain access and manage sharing of a display's video resources. Typically, a client will use <b><a href="/docs/linux/man/3-xvqueryextension/">XvQueryExtension</a></b>(3) to determine the status of the extension, <b><a href="/docs/linux/man/3-xvqueryadaptors/">XvQueryAdaptors</a></b>(3) to get a description of what video adaptors exist, and <b><a href="/docs/linux/man/3-xvqueryencodings/">XvQueryEncodings</a></b>(3) to get a description of what video encodings an adaptor supports.</p>
<p>Once a client has determined what video resources are available, it is free to put video into a drawable or get video from a drawable, according the capabilities supported. Clients can select to receive events when video activity changes in a drawable and when port attributes have changed.</p>
<p>The Xv protocol version 2.2 and later is extended to support client images in alternate colorspaces (XvImages). Xv adaptors which are capable of displaying XvImages will have the XvImageMask field set in the type field of the XvAdaptorInfo. XvImage formats supported by the port may be queried with <b><a href="/docs/linux/man/3-xvlistimageformats/">XvListImageFormats</a></b>(3). XvImages may be created with the help of <b><a href="/docs/linux/man/3-xvcreateimage/">XvCreateImage</a></b>(3) or <b><a href="/docs/linux/man/3-xvshmcreateimage/">XvShmCreateImage</a></b>(3); XvImages may be displayed with <b><a href="/docs/linux/man/3-xvputimage/">XvPutImage</a></b>(3) or <b><a href="/docs/linux/man/3-xvshmputimage/">XvShmPutImage</a></b>(3). The Port attributes of the port specified in the Xv(Shm)PutImage command will be valid for the image operation when applicable. There will be a port encoding with the name &quot;XV_IMAGE&quot;. The width and height of that encoding will indicate the maximum source image size.</p> <h2>SUMMARY OF LIBRARY FUNCTIONS</h2>
<p>The following is a summary of Xv library functions and events:</p>
<p><b><a href="/docs/linux/man/3-xvcreateimage/">XvCreateImage</a></b>(3) - create an XvImage</p>
<p><b><a href="/docs/linux/man/3-xvgetportattribute/">XvGetPortAttribute</a></b>(3) - return current port attribute value</p>
<p><b><a href="/docs/linux/man/3-xvgetstill/">XvGetStill</a></b>(3) - capture a single frame of video from a drawable</p>
<p><b><a href="/docs/linux/man/3-xvgetvideo/">XvGetVideo</a></b>(3) - capture video from a drawable</p>
<p><b><a href="/docs/linux/man/3-xvgrabport/">XvGrabPort</a></b>(3) - lock port for exclusive use by client</p>
<p><b><a href="/docs/linux/man/3-xvlistimageformats/">XvListImageFormats</a></b>(3) - return list of image formats for a port</p>
<p><b><a href="/docs/linux/man/3-xvportnotify/">XvPortNotify</a></b>(3) - event generated when port attributes change</p>
<p><b><a href="/docs/linux/man/3-xvputimage/">XvPutImage</a></b>(3) - write a XvImage to a drawable</p>
<p><b><a href="/docs/linux/man/3-xvputstill/">XvPutStill</a></b>(3) - write a single frame of video to a drawable</p>
<p><b><a href="/docs/linux/man/3-xvputvideo/">XvPutVideo</a></b>(3) - write video into a drawable</p>
<p><b><a href="/docs/linux/man/3-xvqueryadaptors/">XvQueryAdaptors</a></b>(3) - return adaptor information for a screen</p>
<p><b><a href="/docs/linux/man/3-xvquerybestsize/">XvQueryBestSize</a></b>(3) - determine the optimum drawable region size</p>
<p><b><a href="/docs/linux/man/3-xvqueryencodings/">XvQueryEncodings</a></b>(3) - return list of encodings for an adaptor</p>
<p><b><a href="/docs/linux/man/3-xvqueryextension/">XvQueryExtension</a></b>(3) - return version and revision of extension</p>
<p><b><a href="/docs/linux/man/3-xvqueryportattributes/">XvQueryPortAttributes</a></b>(3) - return list of attributes of a port</p>
<p><b><a href="/docs/linux/man/3-xvselectportnotify/">XvSelectPortNotify</a></b>(3) - enable or disable XvPortNotify events</p>
<p><b><a href="/docs/linux/man/3-xvselectvideonotify/">XvSelectVideoNotify</a></b>(3) - enable or disable XvVideoNotify events</p>
<p><b><a href="/docs/linux/man/3-xvsetportattribute/">XvSetPortAttribute</a></b>(3) - set an attribute for a port</p>
<p><b><a href="/docs/linux/man/3-xvshmcreateimage/">XvShmCreateImage</a></b>(3) - create an XvImage in shared memory</p>
<p><b><a href="/docs/linux/man/3-xvshmputimage/">XvShmPutImage</a></b>(3) - write a XvImage in shared memory to a drawable</p>
<p><b><a href="/docs/linux/man/3-xvstopvideo/">XvStopVideo</a></b>(3) - stop active video</p>
<p><b><a href="/docs/linux/man/3-xvungrabport/">XvUngrabPort</a></b>(3) - release a grabbed port</p>
<p><b><a href="/docs/linux/man/3-xvvideonotify/">XvVideoNotify</a></b>(3) - event generated for video processing</p>

<p>Each of these functions and events is described in its own Xv man page.</p>
