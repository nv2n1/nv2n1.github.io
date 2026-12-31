---
title: "xmactivatewmprotocol(3)"
name: "xmactivatewmprotocol"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmactivatewmprotocol/"
description: "XmActivateWMProtocol – A VendorShell convenience interface that activates a protocol \"XmActivateWMProtocol\" \"VendorShell functions\" \"XmActivateWMProtocol\" \"protocols\""
---

<p><b>XmActivateWMProtocol</b> – A VendorShell convenience interface that activates a protocol &quot;XmActivateWMProtocol&quot; &quot;VendorShell functions&quot; &quot;XmActivateWMProtocol&quot; &quot;protocols&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Protocols.h&gt;
void XmActivateWMProtocol(
Widget shell,
Atom protocol);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmActivateWMProtocol</b> is a convenience interface. It calls <b>XmActivateProtocol</b> with the property value set to the atom returned by interning <b>WM_PROTOCOLS</b>.</p>
<dl> 
<dt><i>shell</i></dt> 
<dd>Specifies the widget with which the protocol property is associated</dd> 
<dt><i>protocol</i></dt> 
<dd>Specifies the protocol <b>Atom</b></dd>
</dl>
<p>For a complete definition of VendorShell and its associated resources, see <b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3), <b><a href="/docs/linux/man/3-xmactivateprotocol/">XmActivateProtocol</a></b>(3), <b><a href="/docs/linux/man/3-xminternatom/">XmInternAtom</a></b>(3), and <b><a href="/docs/linux/man/3-xmremovewmprotocols/">XmRemoveWMProtocols</a></b>(3).</p>
