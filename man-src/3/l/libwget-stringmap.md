---
title: "libwget-stringmap(3)"
name: "libwget-stringmap"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-stringmap/"
description: "libwget-stringmap – Stringmap functions"
---

<p>libwget-stringmap – Stringmap functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>wget_stringmap * wget_stringmap_create (int max)
wget_stringmap * wget_stringmap_create_nocase (int max)
typedef wget_hashmap wget_stringmap
Type of the stringmap.</code></pre><h2>Detailed Description</h2>
<p>Stringmaps are key/value stores that perform at O(1) for insertion, searching and removing. The key is a C string.</p>

<p>These functions are a wrapper around the Hashmap API.</p> <h2>Function Documentation</h2> <h3><b>wget_stringmap</b> * wget_stringmap_create (int max)</h3>
<p><b>Parameters</b></p>
<p><i>max</i> Initial number of pre-allocated entries</p>
<p><b>Returns</b></p>
<p>New stringmap instance</p>
<p>Create a new stringmap instance with initial size max. It should be free'd after use with wget_stringmap_free().</p>

<p>The hash function is an efficient string hash algorithm originally researched by Paul Larson.</p>

<p>The compare function is strcmp(). The key strings are compared case-sensitive.</p> <h3><b>wget_stringmap</b> * wget_stringmap_create_nocase (int max)</h3>
<p><b>Parameters</b></p>
<p><i>max</i> Initial number of pre-allocated entries</p>
<p><b>Returns</b></p>
<p>New stringmap instance</p>
<p>Create a new stringmap instance with initial size max. It should be free'd after use with wget_stringmap_free().</p>

<p>The hash function is an efficient string hash algorithm originally researched by Paul Larson, using lowercase'd keys.</p>

<p>The compare function is strcasecmp() (case-insensitive).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
