---
title: "xmreptypegetrecord(3)"
name: "xmreptypegetrecord"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmreptypegetrecord/"
description: "XmRepTypeGetRecord – A representation type manager function that returns information about a representation type \"XmRepTypeGetRecord\" \"representation type manager functions\" \"XmRepTypeGetRecord\""
---

<p><b>XmRepTypeGetRecord</b> – A representation type manager function that returns information about a representation type &quot;XmRepTypeGetRecord&quot; &quot;representation type manager functions&quot; &quot;XmRepTypeGetRecord&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RepType.h&gt;
XmRepTypeEntry XmRepTypeGetRecord(
XmRepTypeId rep_type_id);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRepTypeGetRecord</b> retrieves information about a particular representation type that is registered with the representation type manager. This routine allocates memory for the returned data. The application must free this memory using <b>XtFree</b>.</p>
<dl> 
<dt><i>rep_type_id</i></dt> 
<dd>The identification number of the representation type</dd>
</dl>
<p>The representation type entry structure contains the following information:</p>

<pre>typedef struct
{
        String  <i>rep_type_name</i>;
        String  *<i>value_names</i>;
        unsigned char   *<i>values</i>;
        unsigned char   <i>num_values</i>;
        Boolean <i>reverse_installed</i>;
        XmRepTypeId     <i>rep_type_id</i>;
} XmRepTypeEntryRec, *XmRepTypeEntry;
<b></b>(<b>void</b>)</pre>
<dl> 
<dt><i>rep_type_name</i></dt> 
<dd>The name of the representation type</dd> 
<dt><i>value_names</i></dt> 
<dd>An array of representation type value names</dd> 
<dt><i>values</i></dt> 
<dd>An array of representation type numerical values</dd> 
<dt><i>num_values</i></dt> 
<dd>The number of values associated with the representation type</dd> 
<dt><i>reverse_installed</i></dt> 
<dd>A flag that indicates whether or not the reverse converter is installed</dd> 
<dt><i>rep_type_id</i></dt> 
<dd>The identification number of the representation type</dd>
</dl> <h2>RETURN</h2>
<p>Returns a pointer to the representation type entry structure that describes the representation type.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmreptypegetid/">XmRepTypeGetId</a></b>(3), <b><a href="/docs/linux/man/3-xmreptypegetregistered/">XmRepTypeGetRegistered</a></b>(3), and <b><a href="/docs/linux/man/3-xmreptyperegister/">XmRepTypeRegister</a></b>(3).</p>
