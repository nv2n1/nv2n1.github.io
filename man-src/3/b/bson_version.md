---
title: "bson_version(3)"
name: "bson_version"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_version/"
description: "Versioning Macros and Functions"
---

<p>Versioning Macros and Functions</p> <h2>MACROS</h2>
<p>The following preprocessor macros can be used to perform various checks based on the version of the library you are compiling against. This may be useful if you only want to enable a feature on a certain version of the library.</p> <h2>SYNOPSIS</h2>
<pre><code>#define BSON_CHECK_VERSION(major, minor, micro)
#define BSON_MAJOR_VERSION (1)
#define BSON_MINOR_VERSION (4)
#define BSON_MICRO_VERSION (1)
#define BSON_VERSION_S "1.4.1"
#define BSON_VERSION_HEX                                  \
   (BSON_MAJOR_VERSION &lt;&lt; 24 | BSON_MINOR_VERSION &lt;&lt; 16 | \
    BSON_MICRO_VERSION &lt;&lt; 8)</code></pre><p>Only compile a block on Libbson 1.1.0 and newer.</p><pre><code>#if BSON_CHECK_VERSION(1, 1, 0)
static void
do_something (void)
{
}
#endif</code></pre><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
