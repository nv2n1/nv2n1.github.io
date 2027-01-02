---
title: "XPresentQueryCapabilities(3)"
name: "xpresentquerycapabilities"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpresentquerycapabilities/"
description: "XPresentQueryCapabilities – query capabilities of a CRTC"
---

<p>XPresentQueryCapabilities – query capabilities of a CRTC</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/extensions/Xpresent.h&gt;</p>
<pre>uint32_t XPresentQueryCapabilities (Display *<i>display</i>,	XID <i>target</i>);</pre> <h2>DESCRIPTION</h2>
<p><b>XPresentQueryCapabilities</b> returns a bitmask of the supported capabilities for the target CRTC. If <i>target</i> is a CRTC, then it is used as the target CRTC. If <i>target</i> is a WINDOW, then the target CRTC is selected by the X server from among the CRTCs on the screen specified by the window.</p>
<p><b>PresentCapabilityAsync</b> means that the target device can flip the scanout buffer mid-frame instead of waiting for a vertical blank interval. The precise latency between the flip request and the actual scanout transition is not defined by this specification, but is intended to be no more than a few scanlines.</p>
<p><b>PresentCapabilityFence</b> means that the target device can take advantage of SyncFences in the <b>Present</b> operations to improve GPU throughput. The driver must operate correctly in the absence of fences, but may have reduced performance. Using fences for drivers not advertising this capability should have no performance impact.</p>
<p><b>PresentCapabilityUST</b> means that the target device can scanout the image at an arbitrary UST time value, and is not driven by a periodic scanout timer. Applications specifying UST times for <b>XPresentPixmap</b>(3) can expect that their image will appear to the user within a short amount of time from that specified in the request. The precise accuracy of the scanout time is not defined by the extension, but is expected to be on the order of milliseconds or less.</p> <h2>SEE ALSO</h2>
<p><b>Xpresent</b>(3), <b>XPresentNotifyMSC</b>(3), <b>XPresentPixmap</b>(3), <b>XPresentSelectInput</b>(3)</p> <h2>AUTHORS</h2>
<p>Keith Packard, Intel</p>
