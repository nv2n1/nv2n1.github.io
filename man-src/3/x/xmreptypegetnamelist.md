---
title: "xmreptypegetnamelist(3)"
name: "xmreptypegetnamelist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmreptypegetnamelist/"
description: "XmRepTypeGetNameList – A representation type manager function that generates a list of values for a representation type \"XmRepTypeGetNameList\" \"representation type manager functions\" \"XmRepTypeGetNameList\""
---

<p><b>XmRepTypeGetNameList</b> – A representation type manager function that generates a list of values for a representation type &quot;XmRepTypeGetNameList&quot; &quot;representation type manager functions&quot; &quot;XmRepTypeGetNameList&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RepType.h&gt;
String * XmRepTypeGetNameList(
XmRepTypeId rep_type_id,
Boolean use_uppercase_format);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRepTypeGetNameList</b> generates a NULL-terminated list of the value names associated with the specified representation type. Each value name is a NULL-terminated string. This routine allocates memory for the returned data. The application must free this memory using <b>XtFree</b>.</p>
<dl> 
<dt><i>rep_type_id</i></dt> 
<dd>Specifies the identification number of the representation type.</dd> 
<dt><i>use_uppercase_format</i></dt> 
<dd>Specifies a Boolean value that controls the format of the name list. If the value is True, each value name is in uppercase characters prefixed by <b>Xm</b>; if it is False, the names are in lowercase characters.</dd>
</dl> <h2>RETURN</h2>
<p>Returns a pointer to an array of the value names.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmreptypegetid/">XmRepTypeGetId</a></b>(3), <b><a href="/docs/linux/man/3-xmreptypegetregistered/">XmRepTypeGetRegistered</a></b>(3), and <b><a href="/docs/linux/man/3-xmreptyperegister/">XmRepTypeRegister</a></b>(3).</p>
