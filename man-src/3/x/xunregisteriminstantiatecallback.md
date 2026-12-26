---
title: "xunregisteriminstantiatecallback(3)"
name: "xunregisteriminstantiatecallback"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xunregisteriminstantiatecallback/"
description: "XOpenIM, XCloseIM, XSetIMValues, XGetIMValues, XDisplayOfIM, XLocaleOfIM, XRegisterIMInstantiateCallback, XUnregisterIMInstantiateCallback – open, close, and obtain input method information"
---

<p>XOpenIM, XCloseIM, XSetIMValues, XGetIMValues, XDisplayOfIM, XLocaleOfIM, XRegisterIMInstantiateCallback, XUnregisterIMInstantiateCallback – open, close, and obtain input method information</p> <h2>SYNTAX</h2>
<p>XIM XOpenIM(Display *<i>display</i>, XrmDatabase <i>db</i>, char *<i>res_name</i>, char *<i>res_class</i>);</p>
<p>Status XCloseIM(XIM <i>im</i>);</p>
<p>char *XSetIMValues(XIM <i>im</i>, ...);</p>
<p>char *XGetIMValues(XIM <i>im</i>, ...);</p>
<p>Display *XDisplayOfIM(XIM <i>im</i>);</p>
<p>char *XLocaleOfIM(XIM <i>im</i>);</p>
<p>Bool XRegisterIMInstantiateCallback(Display *<i>display</i>, XrmDatabase <i>db</i>, char *<i>res_name</i>, char *<i>res_class</i>, XIDProc <i>callback</i>, XPointer <i>client_data</i>);</p>
<p>Bool XUnregisterIMInstantiateCallback(Display *<i>display</i>, XrmDatabase <i>db</i>, char *<i>res_name</i>, char *<i>res_class</i>, XIDProc <i>callback</i>, XPointer <i>client_data</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>callback</i></dt> 
<dd>Specifies a pointer to the input method instantiate callback.</dd> 
<dt><i>client_data</i></dt> 
<dd>Specifies the additional client data.</dd> 
<dt><i>db</i></dt> 
<dd>Specifies a pointer to the resource database.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>im</i></dt> 
<dd>Specifies the input method.</dd> 
<dt><i>res_class</i></dt> 
<dd>Specifies the full class name of the application.</dd> 
<dt><i>res_name</i></dt> 
<dd>Specifies the full resource name of the application.</dd> 
<dt>...</dt> 
<dd>Specifies the variable length argument list to set or get XIM values.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XOpenIM</b> function opens an input method, matching the current locale and modifiers specification. Current locale and modifiers are bound to the input method at opening time. The locale associated with an input method cannot be changed dynamically. This implies that the strings returned by <b>XmbLookupString</b> or <b>XwcLookupString</b>, for any input context affiliated with a given input method will be encoded in the locale current at the time the input method is opened.</p>
<p>The specific input method to which this call will be routed is identified on the basis of the current locale. <b>XOpenIM</b> will identify a default input method corresponding to the current locale. That default can be modified using <b>XSetLocaleModifiers</b> for the input method modifier.</p>
<p>The db argument is the resource database to be used by the input method for looking up resources that are private to the input method. It is not intended that this database be used to look up values that can be set as IC values in an input context. If db is NULL, no database is passed to the input method.</p>
<p>The res_name and res_class arguments specify the resource name and class of the application. They are intended to be used as prefixes by the input method when looking up resources that are common to all input contexts that may be created for this input method. The characters used for resource names and classes must be in the X Portable Character Set. The resources looked up are not fully specified if res_name or res_class is NULL.</p>
<p>The res_name and res_class arguments are not assumed to exist beyond the call to <b>XOpenIM</b>. The specified resource database is assumed to exist for the lifetime of the input method.</p>
<p><b>XOpenIM</b> returns NULL if no input method could be opened.</p>
<p>The <b>XCloseIM</b> function closes the specified input method and frees the memory pointed to by the im argument.</p>
<p>The <b>XSetIMValues</b> function presents a variable argument list programming interface for setting attributes of the specified input method. It returns NULL if it succeeds; otherwise, it returns the name of the first argument that could not be set. Xlib does not attempt to set arguments from the supplied list that follow the failed argument; all arguments in the list preceding the failed argument have been set correctly.</p>
<p>The <b>XGetIMValues</b> function presents a variable argument list programming interface for querying properties or features of the specified input method. This function returns NULL if it succeeds; otherwise, it returns the name of the first argument that could not be obtained.</p>
<p>Each XIM value argument (following a name) must point to a location where the XIM value is to be stored. That is, if the XIM value is of type T, the argument must be of type T*. If T itself is a pointer type, then <b>XGetIMValues</b> allocates memory to store the actual data, and the client is responsible for freeing this data by calling <b>XFree</b> with the returned pointer.</p>
<p>The <b>XDisplayOfIM</b> function returns the display associated with the specified input method.</p>
<p>The <b>XLocaleOfIM</b> function returns the locale associated with the specified input method.</p>
<p>The <b>XRegisterIMInstantiateCallback</b> function registers a callback to be invoked whenever a new input method becomes available for the specified display that matches the current locale and modifiers.</p>
<p>The function returns <b>True</b> if it succeeds; otherwise, it returns <b>False</b>.</p>
<p>The <b>XUnregisterIMInstantiateCallback</b> function removes an input method instantiation callback previously registered. The function returns <b>True</b> if it succeeds; otherwise, it returns <b>False</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreateic/">XCreateIC</a></b>(3), <b><a href="/docs/linux/man/3-xseticfocus/">XSetICFocus</a></b>(3), <b><a href="/docs/linux/man/3-xseticvalues/">XSetICValues</a></b>(3), <b><a href="/docs/linux/man/3-xmbresetic/">XmbResetIC</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
