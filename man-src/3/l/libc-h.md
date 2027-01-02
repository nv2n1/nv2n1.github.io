---
title: "LibC.h(3)"
name: "libc-h"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libc-h/"
description: "include/Zycore/LibC.h"
---

<p>include/Zycore/LibC.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;errno.h&gt;
#include &lt;stdarg.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;</code></pre><h3>Macros</h3><pre><code>#define ZYAN_ERRNO errno
#define ZYAN_VA_START va_start
#define ZYAN_VA_ARG va_arg
#define ZYAN_VA_END va_end
#define ZYAN_VA_COPY(dest, source)
#define ZYAN_FPUTS fputs
#define ZYAN_FPUTC fputc
#define ZYAN_FPRINTF fprintf
#define ZYAN_PRINTF printf
#define ZYAN_PUTC putc
#define ZYAN_PUTS puts
#define ZYAN_SCANF scanf
#define ZYAN_SSCANF sscanf
#define ZYAN_VSNPRINTF vsnprintf
#define ZYAN_STDIN stdin
#define ZYAN_STDOUT stdout
#define ZYAN_STDERR stderr
#define ZYAN_CALLOC calloc
#define ZYAN_FREE free
#define ZYAN_GETENV getenv
#define ZYAN_MALLOC malloc
#define ZYAN_REALLOC realloc
#define ZYAN_MEMCHR memchr
#define ZYAN_MEMCMP memcmp
#define ZYAN_MEMCPY memcpy
#define ZYAN_MEMMOVE memmove
#define ZYAN_MEMSET memset
#define ZYAN_STRCAT strcat
#define ZYAN_STRCHR strchr
#define ZYAN_STRCMP strcmp
#define ZYAN_STRCOLL strcoll
#define ZYAN_STRCPY strcpy
#define ZYAN_STRCSPN strcspn
#define ZYAN_STRLEN strlen
#define ZYAN_STRNCAT strncat
#define ZYAN_STRNCMP strncmp
#define ZYAN_STRNCPY strncpy
#define ZYAN_STRPBRK strpbrk
#define ZYAN_STRRCHR strrchr
#define ZYAN_STRSPN strspn
#define ZYAN_STRSTR strstr
#define ZYAN_STRTOK strtok
#define ZYAN_STRXFRM strxfrm</code></pre><h3>Typedefs</h3><pre><code>typedef va_list ZyanVAList
typedef FILE ZyanFile</code></pre><h2>Detailed Description</h2>
<p>Provides a simple LibC abstraction and fallback routines.</p> <h2>Macro Definition Documentation</h2> <h3>#define ZYAN_VA_COPY( dest, source)</h3>
<p><b>Value:</b></p>
<pre>va_copy((dest), (source))</pre>

 <h2>Typedef Documentation</h2> <h3>typedef FILE <b>ZyanFile</b></h3>
<p>Defines the <b>ZyanFile</b><b> datatype.</b></p> <h3>typedef va_list <b>ZyanVAList</b></h3>
<p>Defines the <b>ZyanVAList</b><b> datatype.</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
