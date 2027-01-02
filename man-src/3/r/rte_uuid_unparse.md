---
title: "rte_uuid_unparse(3)"
name: "rte_uuid_unparse"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_uuid_unparse/"
description: "rte_uuid.h"
---

<p>rte_uuid.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdbool.h&gt;
#include &lt;stddef.h&gt;
#include &lt;string.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_UUID_INIT(a, b, c, d, e)
#define RTE_UUID_STRLEN (36 + 1)</code></pre><h3>Typedefs</h3><pre><code>typedef unsigned char rte_uuid_t[16]</code></pre><h3>Functions</h3><pre><code>bool rte_uuid_is_null (const rte_uuid_t uu)
static void rte_uuid_copy (rte_uuid_t dst, const rte_uuid_t src)
int rte_uuid_compare (const rte_uuid_t a, const rte_uuid_t b)
int rte_uuid_parse (const char *in, rte_uuid_t uu)
void rte_uuid_unparse (const rte_uuid_t uu, char *out, size_t len)</code></pre><h2>Detailed Description</h2>
<p>UUID related functions originally from libuuid</p>
<p>Definition in file <b>rte_uuid.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_UUID_INIT( a, b, c, d, e)</h3>
<p><b>Value:</b></p>
<pre>    {       \
    ((a) &gt;&gt; 24) &amp; 0xff, ((a) &gt;&gt; 16) &amp; 0xff, \
    ((a) &gt;&gt; 8) &amp; 0xff, (a) &amp; 0xff,      \
    ((b) &gt;&gt; 8) &amp; 0xff, (b) &amp; 0xff,      \
    ((c) &gt;&gt; 8) &amp; 0xff, (c) &amp; 0xff,      \
    ((d) &gt;&gt; 8) &amp; 0xff, (d) &amp; 0xff,      \
    ((e) &gt;&gt; 40) &amp; 0xff, ((e) &gt;&gt; 32) &amp; 0xff, \
    ((e) &gt;&gt; 24) &amp; 0xff, ((e) &gt;&gt; 16) &amp; 0xff, \
    ((e) &gt;&gt; 8) &amp; 0xff, (e) &amp; 0xff       \
}</pre>

<p>Helper for defining UUID values for id tables.</p>
<p>Definition at line <b>29</b> of file <b>rte_uuid.h</b>.</p> <h3>#define RTE_UUID_STRLEN (36 + 1)</h3>
<p>UUID string length</p>
<p>Definition at line <b>41</b> of file <b>rte_uuid.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> unsigned char rte_uuid_t[16]</h3>
<p>Struct describing a Universal Unique Identifier</p>
<p>Definition at line <b>24</b> of file <b>rte_uuid.h</b>.</p> <h2>Function Documentation</h2> <h3>bool rte_uuid_is_null (const <b>rte_uuid_t</b> uu)</h3>
<p>Test if UUID is all zeros.</p>

<p><b>Parameters</b></p>
<p><i>uu</i> The uuid to check.</p>
<p><b>Returns</b></p>
<p>true if uuid is NULL value, false otherwise</p> <h3>void rte_uuid_copy (<b>rte_uuid_t</b> dst, const <b>rte_uuid_t</b> src) [inline], [static]</h3>
<p>Copy uuid.</p>

<p><b>Parameters</b></p>
<p><i>dst</i> Destination uuid
<br/>
<i>src</i> Source uuid</p>
<p>Definition at line <b>61</b> of file <b>rte_uuid.h</b>.</p> <h3>int rte_uuid_compare (const <b>rte_uuid_t</b> a, const <b>rte_uuid_t</b> b)</h3>
<p>Compare two UUID's</p>

<p><b>Parameters</b></p>
<p><i>a</i> A UUID to compare
<br/>
<i>b</i> A UUID to compare</p>
<p><b>Returns</b></p>
<p>returns an integer less than, equal to, or greater than zero if UUID a is is less than, equal, or greater than UUID b.</p> <h3>int rte_uuid_parse (const char * in, <b>rte_uuid_t</b> uu)</h3>
<p>Extract UUID from string</p>

<p><b>Parameters</b></p>
<p><i>in</i> Pointer to string of characters to convert
<br/>
<i>uu</i> Destination UUID</p>
<p><b>Returns</b></p>
<p>Returns 0 on success, and -1 if string is not a valid UUID.</p> <h3>void rte_uuid_unparse (const <b>rte_uuid_t</b> uu, char * out, size_t len)</h3>
<p>Convert UUID to string</p>

<p><b>Parameters</b></p>
<p><i>uu</i> UUID to format
<br/>
<i>out</i> Resulting string buffer
<br/>
<i>len</i> Sizeof the available string buffer</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
