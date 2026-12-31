---
title: "xmremovewmprotocolcallback(3)"
name: "xmremovewmprotocolcallback"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmremovewmprotocolcallback/"
description: "XmRemoveWMProtocolCallback – A VendorShell convenience interface that removes a callback from the internal list \"XmRemoveWMProtocol\\%Callback\" \"VendorShell functions\" \"XmRemoveWMProtocol\\%Callback\" \"protocols\""
---

<p><b>XmRemoveWMProtocolCallback</b> – A VendorShell convenience interface that removes a callback from the internal list &quot;XmRemoveWMProtocol\%Callback&quot; &quot;VendorShell functions&quot; &quot;XmRemoveWMProtocol\%Callback&quot; &quot;protocols&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
#include &lt;Xm/Protocols.h&gt;
void XmRemoveWMProtocolCallback(
Widget shell,
Atom protocol,
XtCallbackProc callback,
XtPointer closure);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRemoveWMProtocolCallback</b> is a convenience interface. It calls <b>XmRemoveProtocolCallback</b> with the property value set to the atom returned by interning <b>WM_PROTOCOLS</b>.</p>
<dl> 
<dt><i>shell</i></dt> 
<dd>Specifies the widget with which the protocol property is associated</dd> 
<dt><i>protocol</i></dt> 
<dd>Specifies the protocol atom</dd> 
<dt><i>callback</i></dt> 
<dd>Specifies the procedure to call when a protocol message is received</dd> 
<dt><i>closure</i></dt> 
<dd>Specifies the client data to be passed to the callback when it is invoked</dd>
</dl>
<p>For a complete definition of VendorShell and its associated resources, see <b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3), <b><a href="/docs/linux/man/3-xmaddwmprotocolcallback/">XmAddWMProtocolCallback</a></b>(3), <b><a href="/docs/linux/man/3-xminternatom/">XmInternAtom</a></b>(3), and <b><a href="/docs/linux/man/3-xmremoveprotocolcallback/">XmRemoveProtocolCallback</a></b>(3).</p>
