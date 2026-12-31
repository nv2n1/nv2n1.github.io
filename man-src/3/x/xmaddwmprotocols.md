---
title: "xmaddwmprotocols(3)"
name: "xmaddwmprotocols"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmaddwmprotocols/"
description: "XmAddWMProtocols – A VendorShell convenience interface that adds the protocols to the protocol manager and allocates the internal tables \"XmAddWMProtocol\\%s\" \"VendorShell functions\" \"XmAddWMProtocol\\%s\" \"protocols\""
---

<p><b>XmAddWMProtocols</b> – A VendorShell convenience interface that adds the protocols to the protocol manager and allocates the internal tables &quot;XmAddWMProtocol\%s&quot; &quot;VendorShell functions&quot; &quot;XmAddWMProtocol\%s&quot; &quot;protocols&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Protocols.h&gt;
void XmAddWMProtocols(
Widget shell,
Atom *protocols,
Cardinal num_protocols);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmAddWMProtocols</b> is a convenience interface. It calls <b>XmAddProtocols</b> with the property value set to the atom returned by interning <b>WM_PROTOCOLS</b>.</p>
<dl> 
<dt><i>shell</i></dt> 
<dd>Specifies the widget with which the protocol property is associated</dd> 
<dt><i>protocols</i></dt> 
<dd>Specifies the protocol <b>Atoms</b></dd> 
<dt><i>num_protocols</i></dt> 
<dd>Specifies the number of elements in <i>protocols</i></dd>
</dl>
<p>For a complete definition of VendorShell and its associated resources, see <b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3), <b><a href="/docs/linux/man/3-xmaddprotocols/">XmAddProtocols</a></b>(3), <b><a href="/docs/linux/man/3-xminternatom/">XmInternAtom</a></b>(3), and <b>XmRemoveWMProtocols</b>.</p>
