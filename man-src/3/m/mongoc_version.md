---
title: "mongoc_version(3)"
name: "mongoc_version"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_version/"
description: "Conditional compilation based on mongoc version"
---

<p>Conditional compilation based on mongoc version</p> <h2>DESCRIPTION</h2>
<p>The following preprocessor macros can be used to perform various checks based on the version of the library you are compiling against. This may be useful if you only want to enable a feature on a certain version of the library.</p> 
<pre>#include &lt;mongoc/mongoc.h&gt;
#define MONGOC_MAJOR_VERSION (x)
#define MONGOC_MINOR_VERSION (y)
#define MONGOC_MICRO_VERSION (z)
#define MONGOC_VERSION_S     &quot;x.y.z&quot;
#define MONGOC_VERSION_HEX   ((1 &lt;&lt; 24) | (0 &lt;&lt; 16) | (0 &lt;&lt; 8) | 0)
#define MONGOC_CHECK_VERSION(major, minor, micro)
</pre>
<p>Only compile a block on MongoDB C Driver 1.1.0 and newer.</p> 
<pre>#if MONGOC_CHECK_VERSION(1, 1, 0)
static void
do_something (void)
{
}
#endif
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
