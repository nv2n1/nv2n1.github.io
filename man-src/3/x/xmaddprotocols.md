---
title: "xmaddprotocols(3)"
name: "xmaddprotocols"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmaddprotocols/"
description: "XmAddProtocols – A VendorShell function that adds the protocols to the protocol manager and allocates the internal tables \"XmAddProtocols\" \"VendorShell functions\" \"XmAddProtocols\" \"protocols\""
---

<p><b>XmAddProtocols</b> – A VendorShell function that adds the protocols to the protocol manager and allocates the internal tables &quot;XmAddProtocols&quot; &quot;VendorShell functions&quot; &quot;XmAddProtocols&quot; &quot;protocols&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Protocols.h&gt;
void XmAddProtocols(
Widget shell,
Atom property,
Atom *protocols,
Cardinal num_protocols);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmAddProtocols</b> adds the protocols to the protocol manager and allocates the internal tables.</p>
<p><b>XmAddWMProtocols</b> is a convenience interface. It calls <b>XmAddProtocols</b> with the property value set to the atom returned by interning <b>WM_PROTOCOLS</b>.</p>
<dl> 
<dt><i>shell</i></dt> 
<dd>Specifies the widget with which the protocol property is associated</dd> 
<dt><i>property</i></dt> 
<dd>Specifies the protocol property</dd> 
<dt><i>protocols</i></dt> 
<dd>Specifies the protocol <b>Atoms</b></dd> 
<dt><i>num_protocols</i></dt> 
<dd>Specifies the number of elements in <i>protocols</i></dd>
</dl>
<p>For a complete definition of VendorShell and its associated resources, see <b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3), <b><a href="/docs/linux/man/3-xmaddwmprotocols/">XmAddWMProtocols</a></b>(3), <b><a href="/docs/linux/man/3-xminternatom/">XmInternAtom</a></b>(3), and <b><a href="/docs/linux/man/3-xmremoveprotocols/">XmRemoveProtocols</a></b>(3).</p>
