---
title: "xmremoveprotocols(3)"
name: "xmremoveprotocols"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmremoveprotocols/"
description: "XmRemoveProtocols – A VendorShell function that removes the protocols from the protocol manager and deallocates the internal tables \"XmRemoveProtocols\" \"VendorShell functions\" \"XmRemoveProtocols\" \"protocols\""
---

<p><b>XmRemoveProtocols</b> – A VendorShell function that removes the protocols from the protocol manager and deallocates the internal tables &quot;XmRemoveProtocols&quot; &quot;VendorShell functions&quot; &quot;XmRemoveProtocols&quot; &quot;protocols&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
#include &lt;Xm/Protocols.h&gt;
void XmRemoveProtocols(
Widget shell,
Atom property,
Atom * protocols,
Cardinal num_protocols);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRemoveProtocols</b> removes the protocols from the protocol manager and deallocates the internal tables. If any of the protocols are active, it will update the handlers and update the property if <i>shell</i> is realized.</p>
<p><b>XmRemoveWMProtocols</b> is a convenience interface. It calls <b>XmRemoveProtocols</b> with the property value set to the atom returned by interning <b>WM_PROTOCOLS</b>.</p>
<dl> 
<dt><i>shell</i></dt> 
<dd>Specifies the widget with which the protocol property is associated</dd> 
<dt><i>property</i></dt> 
<dd>Specifies the protocol property</dd> 
<dt><i>protocols</i></dt> 
<dd>Specifies the protocol atoms</dd> 
<dt><i>num_protocols</i></dt> 
<dd>Specifies the number of elements in protocols</dd>
</dl>
<p>For a complete definition of VendorShell and its associated resources, see <b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3), <b><a href="/docs/linux/man/3-xmaddprotocols/">XmAddProtocols</a></b>(3), <b><a href="/docs/linux/man/3-xminternatom/">XmInternAtom</a></b>(3), and <b><a href="/docs/linux/man/3-xmremovewmprotocols/">XmRemoveWMProtocols</a></b>(3).</p>
