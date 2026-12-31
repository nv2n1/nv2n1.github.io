---
title: "xmcreatebulletinboard(3)"
name: "xmcreatebulletinboard"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatebulletinboard/"
description: "XmCreateBulletinBoard – The BulletinBoard widget creation function \"XmCreateBulletinBoard\" \"creation functions\" \"XmCreateBulletinBoard\""
---

<p><b>XmCreateBulletinBoard</b> – The BulletinBoard widget creation function &quot;XmCreateBulletinBoard&quot; &quot;creation functions&quot; &quot;XmCreateBulletinBoard&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/BulletinB.h&gt;
Widget XmCreateBulletinBoard(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateBulletinBoard</b> creates an instance of a BulletinBoard widget and returns the associated widget ID.</p>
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
