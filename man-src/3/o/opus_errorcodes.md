---
title: "opus_errorcodes(3)"
name: "opus_errorcodes"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opus_errorcodes/"
description: "opus_errorcodes – Error codes"
---

<p>opus_errorcodes – Error codes</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define OPUS_OK
No error. #define OPUS_BAD_ARG
One or more invalid/out of range arguments. #define OPUS_BUFFER_TOO_SMALL
Not enough bytes allocated in the buffer. #define OPUS_INTERNAL_ERROR
An internal error was detected. #define OPUS_INVALID_PACKET
The compressed data passed is corrupted. #define OPUS_UNIMPLEMENTED
Invalid/unsupported request number. #define OPUS_INVALID_STATE
An encoder or decoder structure is invalid or already freed. #define OPUS_ALLOC_FAIL
Memory allocation has failed.</code></pre> <h2>Macro Definition Documentation</h2> <h3>#define OPUS_ALLOC_FAIL</h3>
<p>Memory allocation has failed.</p> <h3>#define OPUS_BAD_ARG</h3>
<p>One or more invalid/out of range arguments.</p> <h3>#define OPUS_BUFFER_TOO_SMALL</h3>
<p>Not enough bytes allocated in the buffer.</p> <h3>#define OPUS_INTERNAL_ERROR</h3>
<p>An internal error was detected.</p> <h3>#define OPUS_INVALID_PACKET</h3>
<p>The compressed data passed is corrupted.</p> <h3>#define OPUS_INVALID_STATE</h3>
<p>An encoder or decoder structure is invalid or already freed.</p> <h3>#define OPUS_OK</h3>
<p>No error.</p> <h3>#define OPUS_UNIMPLEMENTED</h3>
<p>Invalid/unsupported request number.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Opus from the source code.</p>
