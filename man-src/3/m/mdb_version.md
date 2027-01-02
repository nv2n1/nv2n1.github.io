---
title: "mdb_Version(3)"
name: "mdb_version"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdb_version/"
description: "Version – Version Macros"
---

<p>Version – Version Macros</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define MDB_VERSION_MAJOR 0
#define MDB_VERSION_MINOR 9
#define MDB_VERSION_PATCH 35
#define MDB_VERINT(a, b, c)
#define MDB_VERSION_FULL MDB_VERINT(MDB_VERSION_MAJOR,MDB_VERSION_MINOR,MDB_VERSION_PATCH)
#define MDB_VERSION_DATE 'Jan 27, 2026'
#define MDB_VERSTR(a, b, c, d)
#define MDB_VERFOO(a, b, c, d)
#define MDB_VERSION_STRING MDB_VERFOO(MDB_VERSION_MAJOR,MDB_VERSION_MINOR,MDB_VERSION_PATCH,MDB_VERSION_DATE)</code></pre> <h2>Macro Definition Documentation</h2> <h3>#define MDB_VERSION_MAJOR 0</h3>
<p>Library major version</p> <h3>#define MDB_VERSION_MINOR 9</h3>
<p>Library minor version</p> <h3>#define MDB_VERSION_PATCH 35</h3>
<p>Library patch version</p> <h3>#define MDB_VERINT( a, b, c)</h3>
<p><b>Value:</b></p>
<pre>(((a) &lt;&lt; 24) | ((b) &lt;&lt; 16) | (c))</pre>

<p>Combine args a,b,c into a single integer for easy version comparisons</p> <h3>#define MDB_VERSION_FULL <b>MDB_VERINT</b>(<b>MDB_VERSION_MAJOR</b>,<b>MDB_VERSION_MINOR</b>,<b>MDB_VERSION_PATCH</b>)</h3>
<p>The full library version as a single integer</p> <h3>#define MDB_VERSION_DATE 'Jan 27, 2026'</h3>
<p>The release date of this library version</p> <h3>#define MDB_VERSTR( a, b, c, d)</h3>
<p><b>Value:</b></p>
<pre>&quot;LMDB &quot; #a &quot;.&quot; #b &quot;.&quot; #c &quot;: (&quot; d &quot;)&quot;</pre>

<p>A stringifier for the version info</p> <h3>#define MDB_VERFOO( a, b, c, d)</h3>
<p><b>Value:</b></p>
<pre>MDB_VERSTR(a,b,c,d)</pre>

<p>A helper for the stringifier macro</p> <h3>#define MDB_VERSION_STRING <b>MDB_VERFOO</b>(<b>MDB_VERSION_MAJOR</b>,<b>MDB_VERSION_MINOR</b>,<b>MDB_VERSION_PATCH</b>,<b>MDB_VERSION_DATE</b>)</h3>
<p>The full library version as a C string</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LMDB from the source code.</p>
