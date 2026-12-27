---
title: "XpmAttributesSize(3)"
name: "xpmattributessize"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xpmattributessize/"
description: "XpmMisc – xpm misc functions to free used memory and handle errors"
---

<p>XpmMisc – xpm misc functions to free used memory and handle errors</p> <h2>SYNOPSIS</h2>
<pre><code>int XpmFreeXpmImage(XpmImage *image);
int XpmFreeXpmInfo(XpmInfo *info);
int XpmFreeAttributes(XpmAttributes *attributes);
int XpmAttributesSize(void);
int XpmFreeExtensions(XpmExtension *extensions,  int nextensions);
int XpmFree(char *ptr);
char *XpmGetErrorString(int errorcode);
int XpmLibraryVersion(void);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>image</i></dt> 
<dd>Specifies the structure to free</dd> 
<dt><i>info</i></dt> 
<dd>Specifies the structure to free</dd> 
<dt><i>ptr</i></dt> 
<dd>Specifies the data to free</dd> 
<dt><i>errorcode</i></dt> 
<dd>Specifies the XPM error</dd> 
<dt><i>extensions</i></dt> 
<dd>Specifies the array to free</dd> 
<dt><i>nextensions</i></dt> 
<dd>Specifies the number of extensions</dd> 
<dt><i>attributes</i></dt> 
<dd>Specifies the structure to free  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>To free possible data stored into an XpmImage structure use <b>XpmFreeXpmImage</b>(). The <b>XpmFreeXpmImage</b>() function frees the structure members which are not NULL, but not the structure itself.</p>
<p>To free possible data stored into an XpmInfo structure use <b>XpmFreeXpmInfo</b>().</p>
<p>To free data possibly stored into an array of XpmExtension use <b>XpmFreeExtensions</b>().</p>
<p>To free any data allocated by an XPM function use the <b>XpmFree</b>() function. The current distribution of the XPM library uses the standard memory allocation functions and thus <b>XpmFree</b>() is nothing else than a define to the standard <b><a href="/docs/linux/man/3-free/">free</a></b>(3). However since these functions may be redefined in specific environments it is wise to use <b>XpmFree</b>()</p>
<p>To free possible data stored into an XpmAttributes structure use <b>XpmFreeAttributes</b>(). The <b>XpmFreeAttributes</b>() function frees the structure members which have been malloc’ed such as the pixels list.</p>
<p>To dynamically allocate an XpmAttributes structure use the <b>XpmAttributesSize</b>() function. The <b>XpmAttributesSize</b>() function provides applications using dynamic libraries with a safe way to allocate and then refer to an XpmAttributes structure, disregarding whether the XpmAttributes structure size has changed or not since compiled.</p>
<p>To get data when building an error message, one can use <b>XpmGetErrorString</b>(). <b>XpmGetErrorString</b>() returns a string related to the given XPM error code.</p>
<p>The <b>XpmLibraryVersion</b>() function can be used when one needs to figure out which version of the library is in use. The value returned by <b>XpmLibraryVersion</b>() can be compared to the value of <b>XpmIncludeVersion</b> which is defined in the header file &quot;xpm.h&quot;. These numbers are computed with the following formula:</p>

<pre> (XpmFormat * 100 + XpmVersion) * 100 + XpmRevision</pre>
<p>where <b>XpmFormat</b> is the version number of the format, <b>XpmVersion</b> is the library version number (which changes only if the API changes), and <b>XpmRevision</b> is the library minor version number.</p>
<p>The <b>XpmFreeExtensions</b>() function frees all data stored in every extension and the array itself. Note that <b>XpmFreeAttributes</b>() calls this function and thus most of the time it should not need to be explicitly called.</p>
 <h2>SEE ALSO</h2>
<p><b>XpmCreateBuffer</b>(3), <b>XpmCreateData</b>(3), <b>XpmCreateImage</b>(3), <b>XpmCreatePixmap</b>(3), <b>XpmCreateXpmImage</b>(3), <b>XpmRead</b>(3), <b>XpmWrite</b>(3)</p>
