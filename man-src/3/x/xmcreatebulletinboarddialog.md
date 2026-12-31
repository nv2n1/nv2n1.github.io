---
title: "xmcreatebulletinboarddialog(3)"
name: "xmcreatebulletinboarddialog"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatebulletinboarddialog/"
description: "XmCreateBulletinBoardDialog – The BulletinBoard BulletinBoardDialog convenience creation function \"XmCreateBulletinBoard\\%Dialog\" \"creation functions\" \"XmCreateBulletinBoard\\%Dialog\""
---

<p><b>XmCreateBulletinBoardDialog</b> – The BulletinBoard BulletinBoardDialog convenience creation function &quot;XmCreateBulletinBoard\%Dialog&quot; &quot;creation functions&quot; &quot;XmCreateBulletinBoard\%Dialog&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/BulletinB.h&gt;
Widget XmCreateBulletinBoardDialog(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateBulletinBoardDialog</b> is a convenience creation function that creates a DialogShell and an unmanaged BulletinBoard child of the DialogShell. A BulletinBoardDialog is used for interactions not supported by the standard dialog set. This function does not automatically create any labels, buttons, or other dialog components. Such components should be added by the application after the BulletinBoardDialog is created.</p>
<p>Use <b>XtManageChild</b> to pop up the BulletinBoardDialog (passing the BulletinBoard as the widget parameter); use <b>XtUnmanageChild</b> to pop it down.</p>
<p><b>XmCreateBulletinBoardDialog</b> forces the value of the Shell resource <b>XmNallowShellResize</b> to True.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>)</dd>
</dl>
<p>For a complete definition of BulletinBoard and its associated resources, see <b><a href="/docs/linux/man/3-xmbulletinboard/">XmBulletinBoard</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the BulletinBoard widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmbulletinboard/">XmBulletinBoard</a></b>(3).</p>
