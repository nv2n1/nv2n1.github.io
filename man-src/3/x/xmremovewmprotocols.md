---
title: "xmremovewmprotocols(3)"
name: "xmremovewmprotocols"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmremovewmprotocols/"
description: "XmRemoveWMProtocols – A VendorShell convenience interface that removes the protocols from the protocol manager and deallocates the internal tables \"XmRemoveWMProtocols\" \"VendorShell functions\" \"XmRemoveWMProtocols\"..."
---

<p><b>XmRemoveWMProtocols</b> – A VendorShell convenience interface that removes the protocols from the protocol manager and deallocates the internal tables &quot;XmRemoveWMProtocols&quot; &quot;VendorShell functions&quot; &quot;XmRemoveWMProtocols&quot; &quot;protocols&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
#include &lt;Xm/Protocols.h&gt;
void XmRemoveWMProtocols(
Widget shell,
Atom * protocols,
Cardinal num_protocols);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRemoveWMProtocols</b> is a convenience interface. It calls <b>XmRemoveProtocols</b> with the property value set to the atom returned by interning <b>WM_PROTOCOLS</b>.</p>
<dl> 
<dt><i>shell</i></dt> 
<dd>Specifies the widget with which the protocol property is associated</dd> 
<dt><i>protocols</i></dt> 
<dd>Specifies the protocol atoms</dd> 
<dt><i>num_protocols</i></dt> 
<dd>Specifies the number of elements in protocols</dd>
</dl>
<p>For a complete definition of VendorShell and its associated resources, see <b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3), <b><a href="/docs/linux/man/3-xmaddwmprotocols/">XmAddWMProtocols</a></b>(3), <b><a href="/docs/linux/man/3-xminternatom/">XmInternAtom</a></b>(3), and <b><a href="/docs/linux/man/3-xmremoveprotocols/">XmRemoveProtocols</a></b>(3).</p>
