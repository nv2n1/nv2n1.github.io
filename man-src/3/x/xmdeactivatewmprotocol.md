---
title: "xmdeactivatewmprotocol(3)"
name: "xmdeactivatewmprotocol"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmdeactivatewmprotocol/"
description: "XmDeactivateWMProtocol – A VendorShell convenience interface that deactivates a protocol without removing it \"protocols\" \"XmDeactivateWMProtocol\" \"VendorShell functions\" \"XmDeactivateWMProtocol\""
---

<p><b>XmDeactivateWMProtocol</b> – A VendorShell convenience interface that deactivates a protocol without removing it &quot;protocols&quot; &quot;XmDeactivateWMProtocol&quot; &quot;VendorShell functions&quot; &quot;XmDeactivateWMProtocol&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
#include &lt;Xm/Protocols.h&gt;
void XmDeactivateWMProtocol(
Widget shell,
Atom protocol);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmDeactivateWMProtocol</b> is a convenience interface. It calls <b>XmDeactivateProtocol</b> with the property value set to the atom returned by interning <b>WM_PROTOCOLS</b>.</p>
<dl> 
<dt><i>shell</i></dt> 
<dd>Specifies the widget with which the protocol property is associated</dd> 
<dt><i>protocol</i></dt> 
<dd>Specifies the protocol atom</dd>
</dl>
<p>For a complete definition of VendorShell and its associated resources, see <b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3), <b><a href="/docs/linux/man/3-xmactivatewmprotocol/">XmActivateWMProtocol</a></b>(3), <b><a href="/docs/linux/man/3-xmdeactivateprotocol/">XmDeactivateProtocol</a></b>(3), and <b><a href="/docs/linux/man/3-xminternatom/">XmInternAtom</a></b>(3).</p>
