---
title: "ZyanArgParseArg_(3)"
name: "zyanargparsearg_"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zyanargparsearg_/"
description: "ZyanArgParseArg_"
---

<p>ZyanArgParseArg_</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ArgParse.h&gt;</code></pre><h3>Public Attributes</h3><p>const ZyanArgParseDefinition * def ZyanBool has_value ZyanStringView value</p><h2>Detailed Description</h2>
<p>Information about a parsed argument.</p> <h2>Member Data Documentation</h2> <h3>const <b>ZyanArgParseDefinition</b>* ZyanArgParseArg_::def</h3>
<p>Corresponding argument definition, or ZYAN_NULL for unnamed args.</p>

<p>This pointer is borrowed from the cfg pointer passed to <b>ZyanArgParse</b><b>.</b></p> <h3><b>ZyanBool</b> ZyanArgParseArg_::has_value</h3>
<p>Whether the argument has a value (is non-boolean).</p> <h3><b>ZyanStringView</b> ZyanArgParseArg_::value</h3>
<p>If <b>has_value</b> == true<b>, then the argument value.</b></p>

<p>This is a view into the argv string array passed to <b>ZyanArgParse</b><b> via the </b>cfg<b> argument.</b></p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
