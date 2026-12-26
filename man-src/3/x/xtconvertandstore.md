---
title: "xtconvertandstore(3)"
name: "xtconvertandstore"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtconvertandstore/"
description: "XtConvertAndStore, XtCallConverter – invoke resource converters"
---

<p>XtConvertAndStore, XtCallConverter – invoke resource converters</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>Boolean XtConvertAndStore(Widget <i>widget</i>, const char *<i>from_type</i>, XrmValuePtr <i>from</i>, const char *<i>to_type</i>, XrmValuePtr <i>to_in_out</i>);</p>
<p>Boolean XtCallConverter(Display* <i>dpy</i>, XtTypeConverter <i>converter</i>, XrmValuePtr <i>args</i>, Cardinal <i>num_args</i>, XrmValuePtr <i>from</i>, XrmValuePtr <i>to_in_out</i>, XtCacheRef* <i>cache_ref_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>args</i></dt> 
<dd>Specifies the argument list that contains the additional arguments needed to perform the conversion, or NULL.</dd> 
<dt><i>converter</i></dt> 
<dd>Specifies the conversion procedure that is to be called.</dd> 
<dt><i>from</i></dt> 
<dd>Specifies the value to be converted.</dd> 
<dt><i>from_type</i></dt> 
<dd>Specifies the source type.</dd> 
<dt><i>num_args</i></dt> 
<dd>Specifies the number of additional arguments (often zero).</dd> 
<dt><i>to_type</i></dt> 
<dd>Specifies the destination type.</dd> 
<dt><i>to_in_out</i></dt> 
<dd>Returns the converted value.</dd> 
<dt><i>widget</i></dt> 
<dd>Specifies the widget to use for additional arguments, if any are needed, and the destroy callback list.</dd> 
<dt><i>dpy</i></dt> 
<dd>Specifies the display with which the conversion is to be associated.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtConvertAndStore</b> function looks up the type converter registered to convert from_type to to_type, computes any additional arguments needed, and then calls <b>XtCallConverter</b>. (or <b>XtDirectConvert</b> if an old-style converter was registered with <b>XtAddConverter</b> or <b>XtAppAddConverter</b>. ) with the from and to_in_out arguments.</p>
<p>The <b>XtCallConverter</b> function looks up the specified type converter in the application context associated with the display and, if the converter was not registered or was registered with cache type <b>XtCacheAll</b> or <b>XtCacheByDisplay</b> looks in the conversion cache to see if this conversion procedure has been called with the specified conversion arguments. If so, it checks the success status of the prior call, and if the conversion failed, <b>XtCallConverter</b> returns <b>False</b> immediately; otherwise it checks the size specified in the <i>to</i> argument and, if it is greater than or equal to the size stored in the cache, copies the information stored in the cache into the location specified by <i>to-&gt;addr</i>, stores the cache size into <i>to-&gt;size</i>, and returns <b>True</b>. If the size specified in the <i>to</i> argument is smaller than the size stored in the cache, <b>XtCallConverter</b> copies the cache size into the <i>to-&gt;size</i> and returns <b>False</b>. If the converter was registered with cache type <b>XtCacheNone</b> or no value was found in the conversion cache, <b>XtCallConverter</b> calls the converter and, if it was not registered with cache type <b>XtCacheNone</b>, enters the result into the cache. <b>XtCallConverter</b> then returns what the converter returned.</p>
<p>The <i>cache_ref_return</i> field specifies storage allocated by the caller in which an opaque value will be stored. If the type converter has been registered with the <b>XtCacheRefCount</b> modifier and if the value returned in in <i>cache_ref_return</i> is non-NULL, then the call should store the <i>cache_ref_return</i> value in order to decrement the reference count when the converted value is no longer required. The <i>cache_ref_return</i> argument should be NULL if the caller is unwilling or unable to store the value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtappreleasecacherefs/">XtAppReleaseCacheRefs</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
