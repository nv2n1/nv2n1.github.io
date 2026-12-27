---
title: "sd-json(3)"
name: "sd-json"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd-json/"
description: "sd-json – APIs for Dealing with JSON Objects"
---

<p>sd-json – APIs for Dealing with JSON Objects</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-json.h&gt;</code></pre><p>pkg-config --cflags --libs libsystemd</p><h2>DESCRIPTION</h2>
<p>sd-json.h is part of <b>libsystemd</b>(3) and provides APIs to parse, generate, format and otherwise operate with JSON objects.</p>
<p>The API's central data structure is <b>JsonVariant</b> which encapsulates a JSON object, array, string, boolean, number or null value. These data structures are mostly considered immutable after construction (i.e. their contents will not change, but some meta-data might, such as reference counters).</p>
<p>The APIs broadly fall into five categories:</p>

<p>•APIs to directly operate with <b>JsonVariant</b> objects, in the <b>sd_json_variant*</b> namespace.</p>

<p>•APIs to construct complex JSON objects, in the <b>sd_json_build*</b> namespace.</p>

<p>•APIs to map <b>JsonVariant</b> objects and their fields to matching fields in C structures, in the <b>sd_json_dispatch*</b> namespace.</p>

<p>•APIs to convert a string representation of a JSON object into a <b>JsonVariant</b> object, in the <b>sd_json_parse*</b> namespace.</p>

<p>•APIs to convert an <b>JsonVariant</b> object into its string representation, in the <b>sd_json_format*</b> namespace.</p>
<p>This JSON library will internally encode JSON integer numbers in the range <b>INT64_MIN</b>...<b>UINT64_MAX</b> into native 64bit signed or unsigned integers, and will reproduce them without loss of precision. Non-integer numbers are stored in 64bit IEEE floating point numbers.</p>
<p>If the functions return string arrays, these are generally <b>NULL</b> terminated and need to be freed by the caller with the libc <b><a href="/docs/linux/man/3-free/">free</a></b>(3) call after use, including the strings referenced therein. Similarly, individual strings returned need to be freed, as well.</p>
<p>As a special exception, instead of an empty string array <b>NULL</b> may be returned, which should be treated equivalent to an empty string array.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-varlink</b>(3), <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1)</p>
