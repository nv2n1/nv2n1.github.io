---
title: "xmdeactivateprotocol(3)"
name: "xmdeactivateprotocol"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdeactivateprotocol/"
description: "XmDeactivateProtocol – A VendorShell function that deactivates a protocol without removing it \"XmDeactivateProtocol\" \"protocols\" \"VendorShell functions\" \"XmDeactivateProtocol\""
---

<p><b>XmDeactivateProtocol</b> – A VendorShell function that deactivates a protocol without removing it &quot;XmDeactivateProtocol&quot; &quot;protocols&quot; &quot;VendorShell functions&quot; &quot;XmDeactivateProtocol&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
#include &lt;Xm/Protocols.h&gt;
void XmDeactivateProtocol(
Widget shell,
Atom property,
Atom protocol);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDeactivateProtocol</b> deactivates a protocol without removing it. It updates the handlers and the <i>property</i> if the <i>shell</i> is realized. It is sometimes useful to allow a protocol's state information (callback lists, and so on) to persist, even though the client may choose to temporarily resign from the interaction. The main use of this capability is to gray/ungray <b>f.send_msg</b> entries in the MWM system menu. To support this capability, <i>protocol</i> is allowed to be in one of two states: active or inactive. If <i>protocol</i> is active and <i>shell</i> is realized, <i>property</i> contains the <i>protocol</i> <b>Atom</b>. If <i>protocol</i> is inactive, <b>Atom</b> is not present in the <i>property</i>.</p>
<p><b>XmDeactivateWMProtocol</b> is a convenience interface. It calls <b>XmDeactivateProtocol</b> with the property value set to the atom returned by interning <b>WM_PROTOCOLS</b>.</p>
<dl> 
<dt><i>shell</i></dt> 
<dd>Specifies the widget with which the protocol property is associated</dd> 
<dt><i>property</i></dt> 
<dd>Specifies the protocol property</dd> 
<dt><i>protocol</i></dt> 
<dd>Specifies the protocol atom</dd>
</dl>
<p>For a complete definition of VendorShell and its associated resources, see <b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/1-mwm/">mwm</a></b>(1), <b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3), <b><a href="/docs/linux/man/3-xmactivateprotocol/">XmActivateProtocol</a></b>(3), <b><a href="/docs/linux/man/3-xmdeactivatewmprotocol/">XmDeactivateWMProtocol</a></b>(3), and <b><a href="/docs/linux/man/3-xminternatom/">XmInternAtom</a></b>(3).</p>
