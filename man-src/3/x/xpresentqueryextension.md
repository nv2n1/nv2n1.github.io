---
title: "XPresentQueryExtension(3)"
name: "xpresentqueryextension"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpresentqueryextension/"
description: "Xpresent – X Present Extension"
---

<p>Xpresent – X Present Extension</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/extensions/Xpresent.h&gt;</p>
<pre>Bool XPresentQueryExtension (Display *<i>dpy</i>, int *<i>major_opcode_return</i>,
	int *<i>event_base_return</i>, int *<i>error_base_return</i>);

Status XPresentQueryVersion (Display *<i>dpy</i>,
	int *<i>major_version_return</i>,
	int *<i>minor_version_return</i>);

int XPresentVersion (void);</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>Specifies the connection to the X server.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Xpresent</b> is a library designed to interface the X Present Extension. The Present extension provides a way for applications to update their window contents from a pixmap in a well defined fashion, synchronizing with the display refresh and potentially using a more efficient mechanism than copying the contents of the source pixmap. The <b>XPresentQueryExtension</b> function checks if the X server specified by <i>dpy</i> supports the X Present extension. If the server does not support the extension, it returns False. If the server does support the extension, it returns True, and sets the values of <i>major_opcode_return</i>, <i>event_base_return</i>, and <i>error_base_return</i> if the pointers are not NULL.</p>
<p>Clients must call the <b>XPresentQueryExtension</b> function to verify the server supports the extension before calling any other function for this extension. The <b>XPresentQueryVersion</b> function sets the values pointed to by <i>major_version_return</i> and <i>minor_version_return</i> to the version of the extension supported by the X server specified by <i>dpy</i>. The <b>XPresentQueryVersion</b> function returns the version of the libXpresent library in use, as defined by the <b>PRESENT_VERSION</b> macro in &lt;X11/extensions/Xpresent.h&gt;.</p> <h2>SEE ALSO</h2>
<p><b>XPresentNotifyMSC</b>(3), <b>XPresentPixmap</b>(3), <b>XPresentQueryCapabilities</b>(3), <b>XPresentSelectInput</b>(3)</p> <h2>RESTRICTIONS</h2>
<p><b>Xpresent</b> will remain upward compatible after the 1.0 release.</p> <h2>AUTHORS</h2>
<p>Keith Packard, Intel</p>
