---
title: "xmactivateprotocol(3)"
name: "xmactivateprotocol"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmactivateprotocol/"
description: "XmActivateProtocol – A VendorShell function that activates a protocol \"XmActivateProtocol\" \"VendorShell functions\" \"XmActivateProtocol\" \"protocols\""
---

<p><b>XmActivateProtocol</b> – A VendorShell function that activates a protocol &quot;XmActivateProtocol&quot; &quot;VendorShell functions&quot; &quot;XmActivateProtocol&quot; &quot;protocols&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Protocols.h&gt;
void XmActivateProtocol(
Widget shell,
Atom property,
Atom protocol);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmActivateProtocol</b> activates a protocol. It updates the handlers and the <i>property</i> if the <i>shell</i> is realized. It is sometimes useful to allow a protocol's state information (callback lists, and so on) to persist, even though the client may choose to temporarily resign from the interaction. This is supported by allowing a <i>protocol</i> to be in one of two states: active or inactive. If the <i>protocol</i> is active and the <i>shell</i> is realized, the <i>property</i> contains the <i>protocol</i> <b>Atom</b>. If the <i>protocol</i> is inactive, the <b>Atom</b> is not present in the <i>property</i>.</p>
<p><b>XmActivateWMProtocol</b> is a convenience interface. It calls <b>XmActivateProtocol</b> with the property value set to the atom returned by interning <b>WM_PROTOCOLS</b>.</p>
<dl> 
<dt><i>shell</i></dt> 
<dd>Specifies the widget with which the protocol property is associated</dd> 
<dt><i>property</i></dt> 
<dd>Specifies the protocol property</dd> 
<dt><i>protocol</i></dt> 
<dd>Specifies the protocol <b>Atom</b></dd>
</dl>
<p>For a complete definition of VendorShell and its associated resources, see <b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3), <b><a href="/docs/linux/man/3-xmactivatewmprotocol/">XmActivateWMProtocol</a></b>(3), <b><a href="/docs/linux/man/3-xmremoveprotocols/">XmRemoveProtocols</a></b>(3) and <b><a href="/docs/linux/man/3-xminternatom/">XmInternAtom</a></b>(3).</p>
