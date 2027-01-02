---
title: "ArgParse.h(3)"
name: "argparse-h"
section: "3"
letter: "a"
url: "/docs/linux/man/3-argparse-h/"
description: "include/Zycore/ArgParse.h"
---

<p>include/Zycore/ArgParse.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Zycore/Types.h&gt;
#include &lt;Zycore/Status.h&gt;
#include &lt;Zycore/Vector.h&gt;
#include &lt;Zycore/String.h&gt;</code></pre><h3>Classes</h3><p>struct ZyanArgParseDefinition_ struct ZyanArgParseConfig_ struct ZyanArgParseArg_</p><h3>Typedefs</h3><pre><code>typedef struct ZyanArgParseDefinition_ ZyanArgParseDefinition
typedef struct ZyanArgParseConfig_ ZyanArgParseConfig
typedef struct ZyanArgParseArg_ ZyanArgParseArg</code></pre><h3>Functions</h3><pre><code>ZYCORE_EXPORT ZyanStatus ZyanArgParse (const ZyanArgParseConfig *cfg, ZyanVector *parsed, const char **error_token)
ZYCORE_EXPORT ZyanStatus ZyanArgParseEx (const ZyanArgParseConfig *cfg, ZyanVector *parsed, const char **error_token, ZyanAllocator *allocator)</code></pre><h2>Detailed Description</h2>
<p>Implements command-line argument parsing.</p> <h2>Typedef Documentation</h2> <h3>typedef struct <b>ZyanArgParseArg_</b> <b>ZyanArgParseArg</b></h3>
<p>Information about a parsed argument.</p> <h3>typedef struct <b>ZyanArgParseConfig_</b> <b>ZyanArgParseConfig</b></h3>
<p>Configuration for argument parsing.</p> <h3>typedef struct <b>ZyanArgParseDefinition_</b> <b>ZyanArgParseDefinition</b></h3>
<p>Definition of a single argument.</p> <h2>Function Documentation</h2> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanArgParse (const <b>ZyanArgParseConfig</b> * cfg, <b>ZyanVector</b> * parsed, const char ** error_token)</h3>
<p>Parse arguments according to a <b>ZyanArgParseConfig</b><b> definition.</b></p>

<p><b>Parameters</b></p>
<p><i>cfg</i> Argument parser config to use.
<br/>
<i>parsed</i> Receives the parsed output. Vector of <b>ZyanArgParseArg</b><b>. Ownership is transferred to the user. Input is expected to be uninitialized. On error, the vector remains uninitialized.</b>
<br/>
<i>error_token</i> On error, if it makes sense, receives the argument fragment causing the error. Optional, may be ZYAN_NULL. The pointer borrows into the cfg struct and doesn't have to be freed by the user.</p>
<p><b>Returns</b></p>
<p>A <b>ZyanStatus</b><b> status determining whether the parsing succeeded.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanArgParseEx (const <b>ZyanArgParseConfig</b> * cfg, <b>ZyanVector</b> * parsed, const char ** error_token, <b>ZyanAllocator</b> * allocator)</h3>
<p>Parse arguments according to a <b>ZyanArgParseConfig</b><b> definition.</b></p>

<p>This version allows specification of a custom memory allocator and thus supports no-libc.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> Argument parser config to use.
<br/>
<i>parsed</i> Receives the parsed output. Vector of <b>ZyanArgParseArg</b><b>. Ownership is transferred to the user. Input is expected to be uninitialized. On error, the vector remains uninitialized.</b>
<br/>
<i>error_token</i> On error, if it makes sense, receives the argument fragment causing the error. Optional, may be ZYAN_NULL. The pointer borrows into the cfg struct and doesn't have to be freed by the user.
<br/>
<i>allocator</i> The <b>ZyanAllocator</b><b> to be used for allocating the output vector's data.</b></p>
<p><b>Returns</b></p>
<p>A <b>ZyanStatus</b><b> status determining whether the parsing succeeded.</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
