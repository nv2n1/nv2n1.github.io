---
title: "xtappreleasecacherefs(3)"
name: "xtappreleasecacherefs"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtappreleasecacherefs/"
description: "XtAppReleaseCacheRefs – decrement reference counts for resources"
---

<p>XtAppReleaseCacheRefs – decrement reference counts for resources</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtAppReleaseCacheRefs(XtAppContext <i>app_context</i>, XtCacheRef* <i>refs</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>app_context</i></dt> 
<dd>Specifies the application context.</dd> 
<dt><i>refs</i></dt> 
<dd>Specifies the list of cache references to be released.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtAppReleaseCacheRefs</b> decrements the reference count for the conversion entries identified by the <i>refs</i> argument. This argument is a pointer to a NULL-terminated list of <b>XtCacheRef</b> values. If any reference count reaches zero, the destructor, if any, will be called and the resource removed from the conversion cache.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
