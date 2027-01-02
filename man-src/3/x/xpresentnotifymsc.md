---
title: "XPresentNotifyMSC(3)"
name: "xpresentnotifymsc"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpresentnotifymsc/"
description: "XPresentNotifyMSC – X Present Extension"
---

<p>XPresentNotifyMSC – X Present Extension</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/extensions/Xpresent.h&gt;</p>
<pre>void XPresentNotifyMSC (Display *<i>display</i>,
	Window <i>window</i>,
	uint32_t <i>serial</i>,
	uint64_t <i>target_msc</i>,
	uint64_t <i>divisor</i>,
	uint64_t <i>remainder</i>);</pre> <h2>DESCRIPTION</h2>
<p><b>XPresentNotifyMSC</b> requests that the X server specified by <i>display</i> deliver a <b>PresentCompleteNotifyEvent</b> with kind <b>PresentCompleteKindNotifyMSC</b> after the time specified by <i>target-msc</i>, <i>divisor</i> and <i>remainder</i>.</p>
<p><i>serial</i> is an arbitrary client-specified value which will be returned in the event so that the client can associate the event and request.</p>
<p>If <i>target-msc</i> is greater than the current Media Stream Counter (msc) for <i>window</i>, the event will be delivered at (or after) the <i>target-msc</i> field. Otherwise, the event delivery will occur after the next field where msc % <i>divisor</i> == <i>remainder</i>.</p>
<p>If <i>window</i> is destroyed before the event is delivered, then the event delivery will not be completed.</p> <h2>SEE ALSO</h2>
<p><b>Xpresent</b>(3), <b>XPresentPixmap</b>(3), <b>XPresentQueryCapabilities</b>(3), <b>XPresentSelectInput</b> (3)</p> <h2>AUTHORS</h2>
<p>Keith Packard, Intel</p>
