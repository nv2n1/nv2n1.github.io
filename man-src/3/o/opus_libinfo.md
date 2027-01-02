---
title: "opus_libinfo(3)"
name: "opus_libinfo"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opus_libinfo/"
description: "opus_libinfo – Opus library information functions"
---

<p>opus_libinfo – Opus library information functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>const char * opus_strerror (int error) Converts an opus error code into a human readable string. const char * opus_get_version_string (void) Gets the libopus version string.</p> <h2>Function Documentation</h2> <h3>const char * opus_get_version_string (void )</h3>
<p>Gets the libopus version string. Applications may look for the substring &quot;-fixed&quot; in the version string to determine whether they have a fixed-point or floating-point build at runtime.</p>

<p><b>Returns</b></p>
<p>Version string</p> <h3>const char * opus_strerror (int error)</h3>
<p>Converts an opus error code into a human readable string.</p>
<p><b>Parameters</b></p>
<p><i>error</i> int: Error number</p>
<p><b>Returns</b></p>
<p>Error string</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Opus from the source code.</p>
