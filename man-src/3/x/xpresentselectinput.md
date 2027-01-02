---
title: "XPresentSelectInput(3)"
name: "xpresentselectinput"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpresentselectinput/"
description: "XPresentSelectInput – select X Present Extension events to receive"
---

<p>XPresentSelectInput – select X Present Extension events to receive</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/extensions/Xpresent.h&gt;</p>
<pre>XID XPresentSelectInput (Display *<i>display</i>,
	Window <i>window</i>,
	unsigned int <i>event_mask</i>);

void XPresentFreeInput (Display *<i>display</i>,
        Window <i>window</i>,
        XID <i>event_id</i>);</pre> <h2>DESCRIPTION</h2>
<p><b>XPresentSelectInput</b> selects a set of Present events to be delivered for the specified <i>window</i> on the X server specified by <i>display</i>.</p>
<p><b>XPresentSelectInput</b> returns an XID which may be passed to <b>XPresentFreeInput</b> to stop receiving the requested events.</p> <h2>SEE ALSO</h2>
<p><b>Xpresent</b>(3), <b>XPresentNotifyMSC</b>(3), <b>XPresentPixmap</b>(3), <b>XPresentQueryCapabilities</b>(3)</p> <h2>AUTHORS</h2>
<p>Keith Packard, Intel</p>
