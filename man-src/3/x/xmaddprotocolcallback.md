---
title: "xmaddprotocolcallback(3)"
name: "xmaddprotocolcallback"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmaddprotocolcallback/"
description: "XmAddProtocolCallback – A VendorShell function that adds client callbacks for a protocol \"XmAddProtocolCallback\" \"VendorShell functions\" \"XmAddProtocolCallback\" \"protocols\""
---

<p><b>XmAddProtocolCallback</b> – A VendorShell function that adds client callbacks for a protocol &quot;XmAddProtocolCallback&quot; &quot;VendorShell functions&quot; &quot;XmAddProtocolCallback&quot; &quot;protocols&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Protocols.h&gt;
void XmAddProtocolCallback(
Widget shell,
Atom property,
Atom protocol,
XtCallbackProc callback,
XtPointer closure);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmAddProtocolCallback</b> adds client callbacks for a protocol. It checks if the protocol is registered, and if it is not, calls <b>XmAddProtocols</b>. It then adds the callback to the internal list. These callbacks are called when the corresponding client message is received.</p>
<p><b>XmAddWMProtocolCallback</b> is a convenience interface. It calls <b>XmAddProtocolCallback</b> with the property value set to the atom returned by interning <b>WM_PROTOCOLS</b>.</p>
<dl> 
<dt><i>shell</i></dt> 
<dd>Specifies the widget with which the protocol property is associated</dd> 
<dt><i>property</i></dt> 
<dd>Specifies the protocol property</dd> 
<dt><i>protocol</i></dt> 
<dd>Specifies the protocol <b>Atom</b></dd> 
<dt><i>callback</i></dt> 
<dd>Specifies the procedure to call when a protocol message is received</dd> 
<dt><i>closure</i></dt> 
<dd>Specifies the client data to be passed to the callback when it is invoked</dd>
</dl>
<p>For a complete definition of VendorShell and its associated resources, see <b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3), <b><a href="/docs/linux/man/3-xmaddwmprotocolcallback/">XmAddWMProtocolCallback</a></b>(3), <b><a href="/docs/linux/man/3-xminternatom/">XmInternAtom</a></b>(3), and <b><a href="/docs/linux/man/3-xmremoveprotocolcallback/">XmRemoveProtocolCallback</a></b>(3).</p>
