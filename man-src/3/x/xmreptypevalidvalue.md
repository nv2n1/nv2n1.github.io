---
title: "xmreptypevalidvalue(3)"
name: "xmreptypevalidvalue"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmreptypevalidvalue/"
description: "XmRepTypeValidValue – A representation type manager function that tests the validity of a numerical value of a representation type resource \"XmRepTypeValidValue\" \"representation type manager functions\"..."
---

<p><b>XmRepTypeValidValue</b> – A representation type manager function that tests the validity of a numerical value of a representation type resource &quot;XmRepTypeValidValue&quot; &quot;representation type manager functions&quot; &quot;XmRepTypeValidValue&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RepType.h&gt;
Boolean XmRepTypeValidValue(
XmRepTypeId rep_type_id,
unsigned char test_value,
Widget enable_default_warning);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRepTypeValidValue</b> tests the validity of a numerical value for a given representation type resource. The function generates a default warning message if the value is invalid and the <i>enable_default_warning</i> argument is non-NULL.</p>
<dl> 
<dt><i>rep_type_id</i></dt> 
<dd>Specifies the identification number of the representation type.</dd> 
<dt><i>test_value</i></dt> 
<dd>Specifies the numerical value to test.</dd> 
<dt><i>enable_default_warning</i></dt> 
<dd>Specifies the ID of the widget that contains a default warning message. If this parameter is NULL, no default warning message is generated and the application must provide its own error handling.</dd>
</dl> <h2>RETURN</h2>
<p>Returns True if the specified value is valid; otherwise, returns False.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmreptypegetid/">XmRepTypeGetId</a></b>(3) and <b><a href="/docs/linux/man/3-xmreptyperegister/">XmRepTypeRegister</a></b>(3).</p>
