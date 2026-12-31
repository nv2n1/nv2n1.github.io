---
title: "xmaddwmprotocolcallback(3)"
name: "xmaddwmprotocolcallback"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmaddwmprotocolcallback/"
description: "XmAddWMProtocolCallback – A VendorShell convenience interface that adds client callbacks for a protocol \"XmAddWMProtocol\\%Callback\" \"VendorShell functions\" \"XmAddWMProtocol\\%Callback\" \"protocols\""
---

<p><b>XmAddWMProtocolCallback</b> – A VendorShell convenience interface that adds client callbacks for a protocol &quot;XmAddWMProtocol\%Callback&quot; &quot;VendorShell functions&quot; &quot;XmAddWMProtocol\%Callback&quot; &quot;protocols&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Protocols.h&gt;
void XmAddWMProtocolCallback(
Widget shell,
Atom protocol,
XtCallbackProc callback,
XtPointer closure);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmAddWMProtocolCallback</b> is a convenience interface. It calls <b>XmAddProtocolCallback</b> with the property value set to the atom returned by interning <b>WM_PROTOCOLS</b>.</p>
<dl> 
<dt><i>shell</i></dt> 
<dd>Specifies the widget with which the protocol property is associated</dd> 
<dt><i>protocol</i></dt> 
<dd>Specifies the protocol <b>Atom</b></dd> 
<dt><i>callback</i></dt> 
<dd>Specifies the procedure to call when a protocol message is received</dd> 
<dt><i>closure</i></dt> 
<dd>Specifies the client data to be passed to the callback when it is invoked</dd>
</dl>
<p>For a complete definition of VendorShell and its associated resources, see <b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3), <b><a href="/docs/linux/man/3-xmaddprotocolcallback/">XmAddProtocolCallback</a></b>(3), <b><a href="/docs/linux/man/3-xminternatom/">XmInternAtom</a></b>(3), and <b><a href="/docs/linux/man/3-xmremovewmprotocolcallback/">XmRemoveWMProtocolCallback</a></b>(3).</p>
