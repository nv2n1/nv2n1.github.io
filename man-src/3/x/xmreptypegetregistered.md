---
title: "xmreptypegetregistered(3)"
name: "xmreptypegetregistered"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmreptypegetregistered/"
description: "XmRepTypeGetRegistered – A representation type manager function that returns a copy of the registration list \"XmRepTypeGetRegistered\" \"representation type manager functions\" \"XmRepTypeGetRegistered\""
---

<p><b>XmRepTypeGetRegistered</b> – A representation type manager function that returns a copy of the registration list &quot;XmRepTypeGetRegistered&quot; &quot;representation type manager functions&quot; &quot;XmRepTypeGetRegistered&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/RepType.h&gt;
XmRepTypeList XmRepTypeGetRegistered(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmRepTypeGetRegistered</b> retrieves information about all representation types that are registered with the representation type manager. The registration list is an array of structures, each of which contains information for a representation type entry. The end of the registration list is marked with a representation type entry whose <i>rep_type_name</i> field has a NULL pointer. This routine allocates memory for the returned data. The application must free this memory using <b>XtFree</b>.</p>
<p>The representation type entry structure contains the following information:</p>

<pre>typedef struct
{
        String  <i>rep_type_name</i>;
        String  *<i>value_names</i>;
        unsigned char   *<i>values</i>;
        unsigned char   <i>num_values</i>;
        Boolean <i>reverse_installed</i>;
        XmRepTypeId     <i>rep_type_id</i>;
} XmRepTypeEntryRec, *XmRepTypeList;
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
<p>Returns a pointer to the registration list of representation types.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmreptyperegister/">XmRepTypeRegister</a></b>(3) and <b><a href="/docs/linux/man/3-xmreptypegetrecord/">XmRepTypeGetRecord</a></b>(3).</p>
