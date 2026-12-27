---
title: "globus_success(3)"
name: "globus_success"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_success/"
description: "globus_types.h – Common Primitive Types."
---

<p>globus_types.h – Common Primitive Types.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'globus_config.h'
#include &lt;stdlib.h&gt;
#include &lt;stdint.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;</code></pre><h3>Macros</h3><pre><code>#define GLOBUS_TRUE 1
True value for globus_bool_t. #define GLOBUS_FALSE 0
False value for globus_bool_t. #define GLOBUS_NULL NULL
NULL value. #define GLOBUS_SUCCESS 0
Generic success result
Most Globus API functions return this value to indicate success, or some error constant or globus_result_t to indicate an error. " #define GLOBUS_FAILURE -1
Generic failure result</code></pre><p>Some Globus API functions without good error handling return this value to indicate some undetermined error occurred. "</p><h3>Typedefs</h3><pre><code>typedef size_t globus_size_t
Standard size of memory object
The globus_size_t is the size of a memory object. It is identical to size_t in all cases and doesn't need to be used ever. " typedef socklen_t globus_socklen_t
Size of a socket length parameter. typedef unsigned char globus_byte_t
Unsigned byte datatype
This is used for byte-addressable arrays of arbitrary data which is not subject to sign extension. " typedef int globus_bool_t
Boolean type. typedef uint32_t globus_result_t</code></pre><h2>Detailed Description</h2>
<p>Common Primitive Types.</p>
<p>Defines the macros and typedefs common to all globus_common components.</p> <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_NULL NULL</h3>
<p>NULL value. From back long ago before NULL was standardized? No reason to use this on any modern system.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
