---
title: "xmreptypegetid(3)"
name: "xmreptypegetid"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmreptypegetid/"
description: "XmRepTypeGetId – A representation type manager function that retrieves the identification number of a representation type \"XmRepTypeGetId\" \"representation type manager functions\" \"XmRepTypeGetId\""
---

<p><b>XmRepTypeGetId</b> – A representation type manager function that retrieves the identification number of a representation type &quot;XmRepTypeGetId&quot; &quot;representation type manager functions&quot; &quot;XmRepTypeGetId&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RepType.h&gt;
XmRepTypeId XmRepTypeGetId(
String rep_type);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRepTypeGetId</b> searches the registration list for the specified representation type and returns the associated identification number.</p>
<dl> 
<dt><i>rep_type</i></dt> 
<dd>Specifies the representation type for which an identification number is requested</dd>
</dl> <h2>RETURN</h2>
<p>Returns the identification number of the specified representation type. If the representation type is not registered, the function returns <b>XmREP_TYPE_INVALID</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmreptypegetregistered/">XmRepTypeGetRegistered</a></b>(3) and <b><a href="/docs/linux/man/3-xmreptyperegister/">XmRepTypeRegister</a></b>(3).</p>
