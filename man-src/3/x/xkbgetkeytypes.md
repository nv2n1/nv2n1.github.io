---
title: "xkbgetkeytypes(3)"
name: "xkbgetkeytypes"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetkeytypes/"
description: "XkbGetKeyTypes – Obtain the list of available key types in the server's keyboard mapping"
---

<p>XkbGetKeyTypes – Obtain the list of available key types in the server's keyboard mapping</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbGetKeyTypes (Display
    *dpy, unsigned int first, unsigned
    int num, XkbDescPtr xkb);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to X server</dd> 
<dt><i>first</i></dt> 
<dd>index to first type to get, 0 =&gt; 1st type</dd> 
<dt><i>num</i></dt> 
<dd>number of key types to be returned</dd> 
<dt><i>xkb</i></dt> 
<dd>keyboard description containing client map to update</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>XkbGetKeyTypes</i> queries the server for the desired types, waits for a reply, and returns the desired types in the <i>xkb-&gt;map-&gt;types.</i> If successful, it returns Success.</p>
<p><i>XkbGetKeyTypes</i> returns BadAccess if the Xkb extension has not been properly initialized and BadValue if the combination of <i>first</i> and <i>num</i> results in numbers out of valid range.</p>
<p><b>NOTE:</b> <i>XkbGetKeyTypes</i> is used to obtain descriptions of the key types themselves, not the key types bound to individual keys. To obtain the key types bound to an individual key, refer to the <i>key_sym_map</i> field of the client map.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAccess</b></dt> 
<dd>The Xkb extension has not been properly initialized</dd> 
<dt><b>BadValue</b></dt> 
<dd>An argument is out of range</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>XkbKeyKeyType</b>(3), <b>XkbKeyKeyTypeIndex</b>(3)</p>
