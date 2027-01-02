---
title: "libwget-printf(3)"
name: "libwget-printf"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-printf/"
description: "libwget-printf – Libwget printf functions"
---

<p>libwget-printf – Libwget printf functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>size_t wget_vasprintf (char **strp, const char *fmt, va_list args)
size_t wget_asprintf (char **strp, const char *fmt,...)
char * wget_vaprintf (const char *fmt, va_list args)
char * wget_aprintf (const char *fmt,...)
size_t wget_vfprintf (FILE *fp, const char *fmt, va_list args)
size_t wget_fprintf (FILE *fp, const char *fmt,...)
size_t wget_printf (const char *fmt,...)
size_t wget_vsnprintf (char *str, size_t size, const char *fmt, va_list args)
size_t wget_snprintf (char *str, size_t size, const char *fmt,...)</code></pre><h2>Detailed Description</h2>
<p>This is a collection of printf-style functions that are used with libwget and/or Wget2 code. They may be useful to other developers that is why they are exported.</p> <h2>Function Documentation</h2> <h3>size_t wget_vasprintf (char ** strp, const char * fmt, va_list args)</h3>
<p><b>Parameters</b></p>
<p><i>strp</i> Pointer to hold the string output
<br/>
<i>fmt</i> Printf-like format specifier
<br/>
<i>args</i> va_list of arguments</p>
<p><b>Returns</b></p>
<p>Length of the string returned via strp or (size_t) -1 on error</p>
<p>Prints arguments to allocated memory and 0-terminates it. The string is returned via the first argument. It has to be free()'d by the caller when it is no longer needed.</p> <h3>size_t wget_asprintf (char ** strp, const char * fmt, ...)</h3>
<p><b>Parameters</b></p>
<p><i>strp</i> Pointer to hold the string output
<br/>
<i>fmt</i> Printf-like format specifier
<br/>
<i>...</i> List of arguments</p>
<p><b>Returns</b></p>
<p>Length of the string returned via strp</p>
<p>Prints arguments to allocated memory and 0-terminates it. The string is returned via the first argument. It has to be free()'d by the caller when it is no longer needed.</p> <h3>char * wget_vaprintf (const char * fmt, va_list args)</h3>
<p><b>Parameters</b></p>
<p><i>fmt</i> Printf-like format specifier
<br/>
<i>args</i> va_list of arguments</p>
<p><b>Returns</b></p>
<p>Pointer to 0-terminated string in memory</p>
<p>Prints arguments to memory and returns a pointer to allocated and 0-terminated chunk of memory. The return value has to be free()'d by the caller when it is no longer needed.</p> <h3>char * wget_aprintf (const char * fmt, ...)</h3>
<p><b>Parameters</b></p>
<p><i>fmt</i> Printf-like format specifier
<br/>
<i>...</i> List of arguments</p>
<p><b>Returns</b></p>
<p>Pointer to 0-terminated string in memory</p>
<p>Prints arguments to memory and returns a pointer to allocated and 0-terminated chunk of memory. The return value has to be free()'d by the caller when it is no longer needed.</p> <h3>size_t wget_vfprintf (FILE * fp, const char * fmt, va_list args)</h3>
<p><b>Parameters</b></p>
<p><i>fp</i> FILE pointer
<br/>
<i>fmt</i> Printf-like format specifier
<br/>
<i>args</i> List of arguments</p>
<p><b>Returns</b></p>
<p>Number of bytes written or -1 on error</p>
<p>Prints arguments to stream fp and returns number of bytes written.</p> <h3>size_t wget_fprintf (FILE * fp, const char * fmt, ...)</h3>
<p><b>Parameters</b></p>
<p><i>fp</i> FILE pointer
<br/>
<i>fmt</i> Printf-like format specifier
<br/>
<i>...</i> List of arguments</p>
<p><b>Returns</b></p>
<p>Number of bytes written or -1 on error</p>
<p>Prints arguments to stream fp and returns number of bytes written.</p> <h3>size_t wget_printf (const char * fmt, ...)</h3>
<p><b>Parameters</b></p>
<p><i>fmt</i> Printf-like format specifier
<br/>
<i>...</i> List of arguments</p>
<p><b>Returns</b></p>
<p>Number of bytes written or -1 on error</p>
<p>Prints arguments to stdout and returns number of bytes written.</p> <h3>size_t wget_vsnprintf (char * str, size_t size, const char * fmt, va_list args)</h3>
<p><b>Parameters</b></p>
<p><i>str</i> Destination buffer
<br/>
<i>size</i> Size of str
<br/>
<i>fmt</i> Printf-like format specifier
<br/>
<i>args</i> List of arguments</p>
<p><b>Returns</b></p>
<p>Number of bytes written, or, on truncation, that would have been written</p>
<p>Prints arguments to buffer str and returns number of bytes written, or on truncation: that would have been written.</p>

<p>If str is NULL the return value are the number of bytes that would have been written.</p> <h3>size_t wget_snprintf (char * str, size_t size, const char * fmt, ...)</h3>
<p><b>Parameters</b></p>
<p><i>str</i> Destination buffer
<br/>
<i>size</i> Size of str
<br/>
<i>fmt</i> Printf-like format specifier
<br/>
<i>...</i> List of arguments</p>
<p><b>Returns</b></p>
<p>Number of bytes written, or, on truncation, that would have been written</p>
<p>Prints arguments to buffer str and returns number of bytes written, or on truncation: that would have been written.</p>

<p>If str is NULL the return value are the number of bytes that would have been written.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
