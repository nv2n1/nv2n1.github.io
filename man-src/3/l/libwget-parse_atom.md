---
title: "libwget-parse_atom(3)"
name: "libwget-parse_atom"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-parse_atom/"
description: "libwget-parse_atom – Atom URL extraction routines"
---

<p>libwget-parse_atom – Atom URL extraction routines</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct atom_context</p><h3>Functions</h3><pre><code>void wget_atom_get_urls_inline (const char *atom, wget_vector **urls)</code></pre><h2>Detailed Description</h2>
<p>Routines for URL extraction from Atom feeds.</p> <h2>Function Documentation</h2> <h3>void wget_atom_get_urls_inline (const char * atom, wget_vector ** urls)</h3>
<p><b>Parameters</b></p>
<p><i>atom</i> Atom XML data
<br/>
<i>urls</i> Pointer to return vector of URLs</p>
<p>Finds all URLs within the Atom XML data atom and returns them as vector in urls.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
