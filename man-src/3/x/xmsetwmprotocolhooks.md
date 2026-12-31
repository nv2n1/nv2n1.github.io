---
title: "xmsetwmprotocolhooks(3)"
name: "xmsetwmprotocolhooks"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmsetwmprotocolhooks/"
description: "XmSetWMProtocolHooks – A VendorShell convenience interface that allows preactions and postactions to be executed when a protocol message is received from the window manager \"XmSetWMProtocolHooks\" \"VendorShell..."
---

<p><b>XmSetWMProtocolHooks</b> – A VendorShell convenience interface that allows preactions and postactions to be executed when a protocol message is received from the window manager &quot;XmSetWMProtocolHooks&quot; &quot;VendorShell functions&quot; &quot;XmSetWMProtocolHooks&quot; &quot;protocols&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
#include &lt;Xm/Protocols.h&gt;
void XmSetWMProtocolHooks(
Widget shell,
Atom protocol,
XtCallbackProc prehook,
XtPointer pre_closure,
XtCallbackProc posthook,
XtPointer post_closure);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmSetWMProtocolHooks</b> is a convenience interface. It calls <b>XmSetProtocolHooks</b> with the property value set to the atom returned by interning <b>WM_PROTOCOLS</b>.</p>
<dl> 
<dt><i>shell</i></dt> 
<dd>Specifies the widget with which the protocol property is associated</dd> 
<dt><i>protocol</i></dt> 
<dd>Specifies the protocol atom (or an <i>int</i> cast to <b>Atom</b>)</dd> 
<dt><i>prehook</i></dt> 
<dd>Specifies the procedure to call before calling entries on the client callback list</dd> 
<dt><i>pre_closure</i></dt> 
<dd>Specifies the client data to be passed to the prehook when it is invoked</dd> 
<dt><i>posthook</i></dt> 
<dd>Specifies the procedure to call after calling entries on the client callback list</dd> 
<dt><i>post_closure</i></dt> 
<dd>Specifies the client data to be passed to the posthook when it is invoked</dd>
</dl>
<p>For a complete definition of VendorShell and its associated resources, see <b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-vendorshell/">VendorShell</a></b>(3), <b><a href="/docs/linux/man/3-xminternatom/">XmInternAtom</a></b>(3), and <b><a href="/docs/linux/man/3-xmsetprotocolhooks/">XmSetProtocolHooks</a></b>(3).</p>
