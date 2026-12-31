---
title: "xmremoveprotocolcallback(3)"
name: "xmremoveprotocolcallback"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmremoveprotocolcallback/"
description: "XmRemoveProtocolCallback – A VendorShell function that removes a callback from the internal list \"XmRemoveProtocol\\%Callback\" \"VendorShell functions\" \"XmRemoveProtocol\\%Callback\" \"protocols\""
---

<p><b>XmRemoveProtocolCallback</b> – A VendorShell function that removes a callback from the internal list &quot;XmRemoveProtocol\%Callback&quot; &quot;VendorShell functions&quot; &quot;XmRemoveProtocol\%Callback&quot; &quot;protocols&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
#include &lt;Xm/Protocols.h&gt;
void XmRemoveProtocolCallback(
Widget shell,
Atom property,
Atom protocol,
XtCallbackProc callback,
XtPointer closure);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRemoveProtocolCallback</b> removes a callback from the internal list.</p>
<p><b>XmRemoveWMProtocolCallback</b> is a convenience interface. It calls <b>XmRemoveProtocolCallback</b> with the property value set to the atom returned by interning <b>WM_PROTOCOLS</b>.</p>
<dl> 
<dt><i>shell</i></dt> 
<dd>Specifies the widget with which the protocol property is associated</dd> 
<dt><i>property</i></dt> 
<dd>Specifies the protocol property</dd> 
<dt><i>protocol</i></dt> 
<dd>Specifies the protocol atom</dd> 
<dt><i>callback</i></dt> 
<dd>Specifies the procedure to call when a protocol message is received</dd> 
<dt><i>closure</i></dt> 
<dd>Specifies the client data to be passed to the callback when it is invoked</dd>
</dl>
<p>For a complete definition of VendorShell and its associated resources, see <b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3), <b><a href="/docs/linux/man/3-xmaddprotocolcallback/">XmAddProtocolCallback</a></b>(3), <b><a href="/docs/linux/man/3-xminternatom/">XmInternAtom</a></b>(3), and <b><a href="/docs/linux/man/3-xmremovewmprotocolcallback/">XmRemoveWMProtocolCallback</a></b>(3).</p>
