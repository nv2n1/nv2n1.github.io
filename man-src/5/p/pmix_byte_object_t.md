---
title: "pmix_byte_object_t(5)"
name: "pmix_byte_object_t"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pmix_byte_object_t/"
description: "pmix_byte_object_t – a structure containing a raw byte sequence"
---

<p><i>pmix_byte_object_t</i> – a structure containing a raw byte sequence</p> <h2>SYNTAX</h2> <h3>C Syntax</h3> 
<pre>#include &lt;pmix_common.h&gt;
typedef struct pmix_byte_object {
   char *bytes;
   size_t size;
} pmix_byte_object_t;
</pre>
<h3>Python Syntax</h3> 
<pre>from pmix import *
foo = {'bytes': bts, 'size': sz}
</pre>
<p>where <b>bts</b> is a Python byte array and <b>sz</b> is the integer number of bytes in that array.</p> <h2>DESCRIPTION</h2>
<p>The <i>pmix_byte_object_t</i> structure is used to contain and transfer a sequence of bytes across APIs and between processes.</p>
<p><b>See also:</b></p> <p><a href="/docs/linux/man/3-pmix_initialized/">PMIx_Initialized</a>(3)</p><h2>Copyright</h2>
<p>2014-2026, OpenPMIx Community</p>
