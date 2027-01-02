---
title: "Status.h(3)"
name: "status-h"
section: "3"
letter: "s"
url: "/docs/linux/man/3-status-h/"
description: "include/Zycore/Status.h"
---

<p>include/Zycore/Status.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Zycore/Types.h&gt;</code></pre><h3>Macros</h3><pre><code>#define ZYAN_MAKE_STATUS(error, module, code)
#define ZYAN_SUCCESS(status)
#define ZYAN_FAILED(status)
#define ZYAN_CHECK(status)
#define ZYAN_STATUS_MODULE(status)
#define ZYAN_STATUS_CODE(status)
#define ZYAN_MODULE_ZYCORE 0x001u
#define ZYAN_MODULE_ARGPARSE 0x003u
#define ZYAN_MODULE_USER 0x3FFu
#define ZYAN_STATUS_SUCCESS ZYAN_MAKE_STATUS(0u, ZYAN_MODULE_ZYCORE, 0x00u)
#define ZYAN_STATUS_FAILED ZYAN_MAKE_STATUS(1u, ZYAN_MODULE_ZYCORE, 0x01u)
#define ZYAN_STATUS_TRUE ZYAN_MAKE_STATUS(0u, ZYAN_MODULE_ZYCORE, 0x02u)
#define ZYAN_STATUS_FALSE ZYAN_MAKE_STATUS(0u, ZYAN_MODULE_ZYCORE, 0x03u)
#define ZYAN_STATUS_INVALID_ARGUMENT ZYAN_MAKE_STATUS(1u, ZYAN_MODULE_ZYCORE, 0x04u)
#define ZYAN_STATUS_INVALID_OPERATION ZYAN_MAKE_STATUS(1u, ZYAN_MODULE_ZYCORE, 0x05u)
#define ZYAN_STATUS_ACCESS_DENIED ZYAN_MAKE_STATUS(1u, ZYAN_MODULE_ZYCORE, 0x06u)
#define ZYAN_STATUS_NOT_FOUND ZYAN_MAKE_STATUS(1u, ZYAN_MODULE_ZYCORE, 0x07u)
#define ZYAN_STATUS_OUT_OF_RANGE ZYAN_MAKE_STATUS(1u, ZYAN_MODULE_ZYCORE, 0x08u)
#define ZYAN_STATUS_INSUFFICIENT_BUFFER_SIZE ZYAN_MAKE_STATUS(1u, ZYAN_MODULE_ZYCORE, 0x09u)
#define ZYAN_STATUS_NOT_ENOUGH_MEMORY ZYAN_MAKE_STATUS(1u, ZYAN_MODULE_ZYCORE, 0x0Au)
#define ZYAN_STATUS_BAD_SYSTEMCALL ZYAN_MAKE_STATUS(1u, ZYAN_MODULE_ZYCORE, 0x0Bu)
#define ZYAN_STATUS_OUT_OF_RESOURCES ZYAN_MAKE_STATUS(1u, ZYAN_MODULE_ZYCORE, 0x0Cu)
#define ZYAN_STATUS_MISSING_DEPENDENCY ZYAN_MAKE_STATUS(1u, ZYAN_MODULE_ZYCORE, 0x0Du)
#define ZYAN_STATUS_ARG_NOT_UNDERSTOOD ZYAN_MAKE_STATUS(1u, ZYAN_MODULE_ARGPARSE, 0x00u)
#define ZYAN_STATUS_TOO_FEW_ARGS ZYAN_MAKE_STATUS(1u, ZYAN_MODULE_ARGPARSE, 0x01u)
#define ZYAN_STATUS_TOO_MANY_ARGS ZYAN_MAKE_STATUS(1u, ZYAN_MODULE_ARGPARSE, 0x02u)
#define ZYAN_STATUS_ARG_MISSES_VALUE ZYAN_MAKE_STATUS(1u, ZYAN_MODULE_ARGPARSE, 0x03u)
#define ZYAN_STATUS_REQUIRED_ARG_MISSING ZYAN_MAKE_STATUS(1u, ZYAN_MODULE_ARGPARSE, 0x04u)</code></pre><h3>Typedefs</h3><pre><code>typedef ZyanU32 ZyanStatus</code></pre><h2>Detailed Description</h2>
<p>Status code definitions and check macros.</p> <h2>Macro Definition Documentation</h2> <h3>#define ZYAN_CHECK( status)</h3>
<p><b>Value:</b></p>
<pre>    do \
    { \
        const ZyanStatus status_047620348 = (status); \
        if (!ZYAN_SUCCESS(status_047620348)) \
        { \
            return status_047620348; \
        } \
    } while (0)</pre>

<p>Checks if a zyan operation was successful and returns with the status-code, if not.</p>

<p><b>Parameters</b></p>
<p><i>status</i> The zyan status-code to check.</p> <h3>#define ZYAN_FAILED( status)</h3>
<p><b>Value:</b></p>
<pre>    ((status) &amp; 0x80000000u)</pre>

<p>Checks if a zyan operation failed.</p>

<p><b>Parameters</b></p>
<p><i>status</i> The zyan status-code to check.</p>
<p><b>Returns</b></p>
<p>ZYAN_TRUE, if the operation failed or ZYAN_FALSE, if not.</p> <h3>#define ZYAN_MAKE_STATUS( error, module, code)</h3>
<p><b>Value:</b></p>
<pre>    (ZyanStatus)((((error) &amp; 0x01u) &lt;&lt; 31u) | (((module) &amp; 0x7FFu) &lt;&lt; 20u) | ((code) &amp; 0xFFFFFu))</pre>

<p>Defines a zyan status code.</p>

<p><b>Parameters</b></p>
<p><i>error</i> 1, if the status code signals an error or 0, if not.
<br/>
<i>module</i> The module id.
<br/>
<i>code</i> The actual code.</p>
<p><b>Returns</b></p>
<p>The zyan status code.</p> <h3>#define ZYAN_MODULE_ARGPARSE 0x003u</h3>
<p>The zycore arg-parse submodule id.</p> <h3>#define ZYAN_MODULE_USER 0x3FFu</h3>
<p>The base module id for user-defined status codes.</p> <h3>#define ZYAN_MODULE_ZYCORE 0x001u</h3>
<p>The zycore generic module id.</p> <h3>#define ZYAN_STATUS_ACCESS_DENIED <b>ZYAN_MAKE_STATUS</b>(1u, <b>ZYAN_MODULE_ZYCORE</b>, 0x06u)</h3>
<p>Insufficient privileges to perform the requested operation.</p> <h3>#define ZYAN_STATUS_ARG_MISSES_VALUE <b>ZYAN_MAKE_STATUS</b>(1u, <b>ZYAN_MODULE_ARGPARSE</b>, 0x03u)</h3>
<p>An argument that expected a value misses its value.</p> <h3>#define ZYAN_STATUS_ARG_NOT_UNDERSTOOD <b>ZYAN_MAKE_STATUS</b>(1u, <b>ZYAN_MODULE_ARGPARSE</b>, 0x00u)</h3>
<p>Argument was not expected.</p> <h3>#define ZYAN_STATUS_BAD_SYSTEMCALL <b>ZYAN_MAKE_STATUS</b>(1u, <b>ZYAN_MODULE_ZYCORE</b>, 0x0Bu)</h3>
<p>An unknown error occurred during a system function call.</p> <h3>#define ZYAN_STATUS_CODE( status)</h3>
<p><b>Value:</b></p>
<pre>    ((status) &amp; 0xFFFFFu)</pre>

<p>Returns the code of a zyan status-code.</p>

<p><b>Parameters</b></p>
<p><i>status</i> The zyan status-code.</p>
<p><b>Returns</b></p>
<p>The code of the zyan status-code.</p> <h3>#define ZYAN_STATUS_FAILED <b>ZYAN_MAKE_STATUS</b>(1u, <b>ZYAN_MODULE_ZYCORE</b>, 0x01u)</h3>
<p>The operation failed with an generic error.</p> <h3>#define ZYAN_STATUS_FALSE <b>ZYAN_MAKE_STATUS</b>(0u, <b>ZYAN_MODULE_ZYCORE</b>, 0x03u)</h3>
<p>The operation completed successfully and returned ZYAN_FALSE.</p> <h3>#define ZYAN_STATUS_INSUFFICIENT_BUFFER_SIZE <b>ZYAN_MAKE_STATUS</b>(1u, <b>ZYAN_MODULE_ZYCORE</b>, 0x09u)</h3>
<p>A buffer passed to a function was too small to complete the requested operation.</p> <h3>#define ZYAN_STATUS_INVALID_ARGUMENT <b>ZYAN_MAKE_STATUS</b>(1u, <b>ZYAN_MODULE_ZYCORE</b>, 0x04u)</h3>
<p>An invalid argument was passed to a function.</p> <h3>#define ZYAN_STATUS_INVALID_OPERATION <b>ZYAN_MAKE_STATUS</b>(1u, <b>ZYAN_MODULE_ZYCORE</b>, 0x05u)</h3>
<p>An attempt was made to perform an invalid operation.</p> <h3>#define ZYAN_STATUS_MISSING_DEPENDENCY <b>ZYAN_MAKE_STATUS</b>(1u, <b>ZYAN_MODULE_ZYCORE</b>, 0x0Du)</h3>
<p>A dependency library was not found or does have an unexpected version number or feature-set.</p> <h3>#define ZYAN_STATUS_MODULE( status)</h3>
<p><b>Value:</b></p>
<pre>    (((status) &gt;&gt; 20) &amp; 0x7FFu)</pre>

<p>Returns the module id of a zyan status-code.</p>

<p><b>Parameters</b></p>
<p><i>status</i> The zyan status-code.</p>
<p><b>Returns</b></p>
<p>The module id of the zyan status-code.</p> <h3>#define ZYAN_STATUS_NOT_ENOUGH_MEMORY <b>ZYAN_MAKE_STATUS</b>(1u, <b>ZYAN_MODULE_ZYCORE</b>, 0x0Au)</h3>
<p>Insufficient memory to perform the operation.</p> <h3>#define ZYAN_STATUS_NOT_FOUND <b>ZYAN_MAKE_STATUS</b>(1u, <b>ZYAN_MODULE_ZYCORE</b>, 0x07u)</h3>
<p>The requested entity was not found.</p> <h3>#define ZYAN_STATUS_OUT_OF_RANGE <b>ZYAN_MAKE_STATUS</b>(1u, <b>ZYAN_MODULE_ZYCORE</b>, 0x08u)</h3>
<p>An index passed to a function was out of bounds.</p> <h3>#define ZYAN_STATUS_OUT_OF_RESOURCES <b>ZYAN_MAKE_STATUS</b>(1u, <b>ZYAN_MODULE_ZYCORE</b>, 0x0Cu)</h3>
<p>The process ran out of resources while performing an operation.</p> <h3>#define ZYAN_STATUS_REQUIRED_ARG_MISSING <b>ZYAN_MAKE_STATUS</b>(1u, <b>ZYAN_MODULE_ARGPARSE</b>, 0x04u)</h3>
<p>A required argument is missing.</p> <h3>#define ZYAN_STATUS_SUCCESS <b>ZYAN_MAKE_STATUS</b>(0u, <b>ZYAN_MODULE_ZYCORE</b>, 0x00u)</h3>
<p>The operation completed successfully.</p> <h3>#define ZYAN_STATUS_TOO_FEW_ARGS <b>ZYAN_MAKE_STATUS</b>(1u, <b>ZYAN_MODULE_ARGPARSE</b>, 0x01u)</h3>
<p>Too few arguments were provided.</p> <h3>#define ZYAN_STATUS_TOO_MANY_ARGS <b>ZYAN_MAKE_STATUS</b>(1u, <b>ZYAN_MODULE_ARGPARSE</b>, 0x02u)</h3>
<p>Too many arguments were provided.</p> <h3>#define ZYAN_STATUS_TRUE <b>ZYAN_MAKE_STATUS</b>(0u, <b>ZYAN_MODULE_ZYCORE</b>, 0x02u)</h3>
<p>The operation completed successfully and returned ZYAN_TRUE.</p> <h3>#define ZYAN_SUCCESS( status)</h3>
<p><b>Value:</b></p>
<pre>    (!((status) &amp; 0x80000000u))</pre>

<p>Checks if a zyan operation was successful.</p>

<p><b>Parameters</b></p>
<p><i>status</i> The zyan status-code to check.</p>
<p><b>Returns</b></p>
<p>ZYAN_TRUE, if the operation succeeded or ZYAN_FALSE, if not.</p> <h2>Typedef Documentation</h2> <h3>typedef ZyanU32 <b>ZyanStatus</b></h3>
<p>Defines the <b>ZyanStatus</b><b> data type.</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
