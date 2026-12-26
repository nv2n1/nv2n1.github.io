---
title: "xkbgetindicatormap(3)"
name: "xkbgetindicatormap"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbgetindicatormap/"
description: "XkbGetIndicatorMap – Gets the map for one or more indicators, using a mask to specify the indicators"
---

<p>XkbGetIndicatorMap – Gets the map for one or more indicators, using a mask to specify the indicators</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbGetIndicatorMap (Display
    *dpy, unsigned int which,
    XkbDescPtr desc);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to the X server</dd> 
<dt><i>which</i></dt> 
<dd>mask of indicators for which maps should be returned</dd> 
<dt><i>desc</i></dt> 
<dd>keyboard description to be updated</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Xkb allows applications to obtain information about indicators using two different methods. The first method, which is similar to the core X implementation, uses a mask to specify the indicators. The second method, which is more suitable for applications concerned with interoperability, uses indicator names. The correspondence between the indicator name and the bit position in masks is as follows: one of the parameters returned from <i>XkbGetNamedIndicators</i> is an index that is the bit position to use in any function call that requires a mask of indicator bits, as well as the indicator's index into the XkbIndicatorRec array of indicator maps.</p>

<p><i>XkbGetIndicatorMap</i> obtains the maps from the server for only those indicators specified by the <i>which</i> mask and copies the values into the keyboard description specified by <i>desc.</i> If the <i>indicators</i> field of the <i>desc</i> parameter is NULL, <i>XkbGetIndicatorMap</i> allocates and initializes it.</p>
<p>To free the indicator maps, use <i>XkbFreeIndicatorMaps.</i></p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd> 
<dt><b>BadMatch</b></dt> 
<dd>A compatible version of Xkb was not available in the server or an argument has correct type and range, but is otherwise invalid</dd> 
<dt><b>BadImplementation</b></dt> 
<dd>Invalid reply from server</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkbfreeindicatormaps/">XkbFreeIndicatorMaps</a></b>(3), <b>XkbGetNamedIndicators</b>(3)</p>
