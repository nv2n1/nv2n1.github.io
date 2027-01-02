---
title: "ZyanArgParseDefinition_(3)"
name: "zyanargparsedefinition_"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zyanargparsedefinition_/"
description: "ZyanArgParseDefinition_"
---

<p>ZyanArgParseDefinition_</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ArgParse.h&gt;</code></pre><h3>Public Attributes</h3><p>const char * name ZyanBool boolean ZyanBool required</p><h2>Detailed Description</h2>
<p>Definition of a single argument.</p> <h2>Member Data Documentation</h2> <h3><b>ZyanBool</b> ZyanArgParseDefinition_::boolean</h3>
<p>Whether the argument is boolean or expects a value.</p> <h3>const char* ZyanArgParseDefinition_::name</h3>
<p>The argument name, e.g. --help.</p>

<p>Must start with either one or two dashes. Single dash arguments must consist of a single character, (e.g. -n), double-dash arguments can be of arbitrary length.</p> <h3><b>ZyanBool</b> ZyanArgParseDefinition_::required</h3>
<p>Whether this argument is required (error if missing).</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
