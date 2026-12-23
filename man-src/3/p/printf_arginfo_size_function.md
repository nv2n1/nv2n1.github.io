---
title: "printf_arginfo_size_function(3)"
name: "printf_arginfo_size_function"
section: "3"
letter: "p"
url: "/docs/linux/man/3-printf_arginfo_size_function/"
description: "printf.h, register_printf_specifier, register_printf_modifier, register_printf_type, printf_function, printf_arginfo_size_function, printf_va_arg_function, printf_info, PA_INT, PA_CHAR, PA_WCHAR, PA_STRING, PA_WSTRING, PA_POINTER, PA_FLOAT, PA_DOUBLE, PA_LAST, PA_FLAG_LONG_LONG, PA_FLAG_LONG_DOUBLE, PA_FLAG_LONG, PA_FLAG_SHORT, PA_FLAG_PTR – define custom behavior for printf-like functions"
---

<p>printf.h, register_printf_specifier, register_printf_modifier, register_printf_type, printf_function, printf_arginfo_size_function, printf_va_arg_function, printf_info, PA_INT, PA_CHAR, PA_WCHAR, PA_STRING, PA_WSTRING, PA_POINTER, PA_FLOAT, PA_DOUBLE, PA_LAST, PA_FLAG_LONG_LONG, PA_FLAG_LONG_DOUBLE, PA_FLAG_LONG, PA_FLAG_SHORT, PA_FLAG_PTR - define custom behavior for printf-like functions</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;printf.h&gt;
int register_printf_specifier(int spec, printf_function func,
                              printf_arginfo_size_function arginfo);
int register_printf_modifier(const wchar_t *str);
int register_printf_type(printf_va_arg_function fct);</code></pre><h3>Callbacks</h3><pre><code>typedef int printf_function(FILE *stream, const struct printf_info *info,
                              const void *const args[]);
typedef int printf_arginfo_size_function(const struct printf_info *info,
                              size_t n, int argtypes[n], int size[n]);
typedef void printf_va_arg_function(void *mem, va_list *ap);</code></pre><h3>Types</h3><pre><code>struct printf_info {
    int            prec;            // Precision
    int            width;           // Width
    wchar_t        spec;            // Format letter
    unsigned int   is_long_double:1;// L or ll flag
    unsigned int   is_short:1;      // h flag
    unsigned int   is_long:1;       // l flag
    unsigned int   alt:1;           // # flag
    unsigned int   space:1;         // Space flag
    unsigned int   left:1;          // - flag
    unsigned int   showsign:1;      // + flag
    unsigned int   group:1;         // ' flag
    unsigned int   extra:1;         // For special use
    unsigned int   is_char:1;       // hh flag
    unsigned int   wide:1;          // True for wide character streams
    unsigned int   i18n:1;          // I flag
    unsigned int   is_binary128:1;  /* Floating-point argument is
                                       ABI-compatible with
                                       IEC 60559 binary128 */
    unsigned short user;            // Bits for user-installed modifiers
    wchar_t        pad;             // Padding character
};</code></pre><h3>Constants</h3><pre><code>#define PA_FLAG_LONG_LONG    /* ... */
#define PA_FLAG_LONG_DOUBLE  /* ... */
#define PA_FLAG_LONG         /* ... */
#define PA_FLAG_SHORT        /* ... */
#define PA_FLAG_PTR          /* ... */</code></pre><h2>DESCRIPTION</h2>
<p>These functions serve to extend and/or modify the behavior of the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) family of functions.</p> <h3>register_printf_specifier()</h3>
<p>This function registers a custom conversion specifier for the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) family of functions.</p>
<dl> 
<dt><i>spec</i></dt> 
<dd>The character which will be used as a conversion specifier in the format string.</dd> 
<dt><i>func</i></dt> 
<dd>Callback function that will be executed by the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) family of functions to format the input arguments into the output <i>stream</i>.</dd>
</dl> <dl> 
<dt><i>stream</i></dt> 
<dd>Output stream where the formatted output should be printed. This stream transparently represents the output, even in the case of functions that write to a string.</dd> 
<dt><i>info</i></dt> 
<dd>Structure that holds context information, including the modifiers specified in the format string. This holds the same contents as in <i>arginfo</i>.</dd> 
<dt><i>args</i></dt> 
<dd>Array of pointers to the arguments to the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)-like function.</dd>
</dl> <dl> 
<dt><i>arginfo</i></dt> 
<dd>Callback function that will be executed by the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) family of functions to know how many arguments should be parsed for the custom specifier and also their types.</dd>
</dl> <dl> 
<dt><i>info</i></dt> 
<dd>Structure that holds context information, including the modifiers specified in the format string. This holds the same contents as in <i>func</i>.</dd> 
<dt><i>n</i></dt> 
<dd>Number of arguments remaining to be parsed.</dd> 
<dt><i>argtypes</i></dt> 
<dd>This array should be set to define the type of each of the arguments that will be parsed. Each element in the array represents one of the arguments to be parsed, in the same order that they are passed to the <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)-like function. Each element should be set to a base type (<b>PA_</b>*) from the enum above, or a custom one, and optionally ORed with an appropriate length modifier (<b>PA_FLAG_</b>*).</dd>
</dl> <p>The type is determined by using one of the following constants:</p>
<dl> 
<dt><b>PA_INT</b></dt> 
<dd><i>int</i>.</dd> 
<dt><b>PA_CHAR</b></dt> 
<dd><i>int</i>, cast to <i>char</i>.</dd> 
<dt><b>PA_WCHAR</b></dt> 
<dd><i>wchar_t</i>.</dd> 
<dt><b>PA_STRING</b></dt> 
<dd><i>const char *</i>, a '\0'-terminated string.</dd> 
<dt><b>PA_WSTRING</b></dt> 
<dd><i>const wchar_t *</i>, a wide character L'\0'-terminated string.</dd> 
<dt><b>PA_POINTER</b></dt> 
<dd><i>void *</i>.</dd> 
<dt><b>PA_FLOAT</b></dt> 
<dd><i>float</i>.</dd> 
<dt><b>PA_DOUBLE</b></dt> 
<dd><i>double</i>.</dd> 
<dt><b>PA_LAST</b></dt> 
<dd>TODO.</dd>
</dl> <dl> 
<dt><i>size</i></dt> 
<dd>For user-defined types, the size of the type (in bytes) should also be specified through this array. Otherwise, leave it unused.</dd>
</dl> <p><i>arginfo</i> is called before <i>func</i>, and prepares some information needed to call <i>func</i>.</p> <h3>register_printf_modifier()</h3>
<p>TODO</p> <h3>register_printf_type()</h3>
<p>TODO</p> <h2>RETURN VALUE</h2>
<p><b>register_printf_specifier</b>(), <b>register_printf_modifier</b>(), and <b>register_printf_type</b>() return zero on success, or -1 on error.</p> <h3>Callbacks</h3>
<p>The callback of type <i>printf_function</i> should return the number of characters written, or -1 on error.</p>
<p>The callback of type <i>printf_arginfo_size_function</i> should return the number of arguments to be parsed by this specifier. It also passes information about the type of those arguments to the caller through <i>argtypes</i>. On error, it should return -1.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The specifier was not a valid character.</dd>
</dl> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p><b>register_printf_function</b>(3) is an older function similar to <b>register_printf_specifier</b>(), and is now deprecated. That function can't handle user-defined types.</p>
<p><b>register_printf_specifier</b>() supersedes <b>register_printf_function</b>(3).</p> <h2>EXAMPLES</h2>
<p>The following example program registers the 'b' and 'B' specifiers to print integers in binary format, mirroring rules for other unsigned conversion specifiers like 'x' and 'u'. This can be used to print in binary prior to C23.</p>

<pre>/* This code is in the public domain */
#include &lt;err.h&gt;
#include &lt;limits.h&gt;
#include &lt;stddef.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/param.h&gt;
#include &lt;printf.h&gt;
#define GROUP_SEP  '\''
struct Printf_Pad {
    char    ch;
    size_t  len;
};
static int b_printf(FILE *stream, const struct printf_info *info,
                    const void *const args[]);
static int b_arginf_sz(const struct printf_info *info,
                    size_t n, int argtypes[n], int size[n]);
static uintmax_t b_value(const struct printf_info *info,
                    const void *arg);
static size_t b_bin_repr(char bin[UINTMAX_WIDTH],
                    const struct printf_info *info, const void *arg);
static size_t b_bin_len(const struct printf_info *info,
                    ptrdiff_t min_len);
static size_t b_pad_len(const struct printf_info *info,
                    ptrdiff_t bin_len);
static ssize_t b_print_prefix(FILE *stream,
                    const struct printf_info *info);
static ssize_t b_pad_zeros(FILE *stream, const struct printf_info *info,
                    ptrdiff_t min_len);
static ssize_t b_print_number(FILE *stream,
                    const struct printf_info *info,
                    const char bin[UINTMAX_WIDTH],
                    size_t min_len, size_t bin_len);
static char pad_ch(const struct printf_info *info);
static ssize_t pad_spaces(FILE *stream, size_t pad_len);
int
main(void)
{
    if (register_printf_specifier('b', b_printf, b_arginf_sz) == -1)
        err(EXIT_FAILURE, &quot;register_printf_specifier('b', ...)&quot;);
    if (register_printf_specifier('B', b_printf, b_arginf_sz) == -1)
        err(EXIT_FAILURE, &quot;register_printf_specifier('B', ...)&quot;);
    printf(&quot;....----....----....----....----\n&quot;);
    printf(&quot;%llb;\n&quot;, 0x5Ellu);
    printf(&quot;%lB;\n&quot;, 0x5Elu);
    printf(&quot;%b;\n&quot;, 0x5Eu);
    printf(&quot;%hB;\n&quot;, 0x5Eu);
    printf(&quot;%hhb;\n&quot;, 0x5Eu);
    printf(&quot;%jb;\n&quot;, (uintmax_t)0x5E);
    printf(&quot;%zb;\n&quot;, (size_t)0x5E);
    printf(&quot;....----....----....----....----\n&quot;);
    printf(&quot;%#b;\n&quot;, 0x5Eu);
    printf(&quot;%#B;\n&quot;, 0x5Eu);
    printf(&quot;....----....----....----....----\n&quot;);
    printf(&quot;%10b;\n&quot;, 0x5Eu);
    printf(&quot;%010b;\n&quot;, 0x5Eu);
    printf(&quot;%.10b;\n&quot;, 0x5Eu);
    printf(&quot;....----....----....----....----\n&quot;);
    printf(&quot;%-10B;\n&quot;, 0x5Eu);
    printf(&quot;....----....----....----....----\n&quot;);
    printf(&quot;%'B;\n&quot;, 0x5Eu);
    printf(&quot;....----....----....----....----\n&quot;);
    printf(&quot;....----....----....----....----\n&quot;);
    printf(&quot;%#16.12b;\n&quot;, 0xAB);
    printf(&quot;%-#'20.12b;\n&quot;, 0xAB);
    printf(&quot;%#'020B;\n&quot;, 0xAB);
    printf(&quot;....----....----....----....----\n&quot;);
    printf(&quot;%#020B;\n&quot;, 0xAB);
    printf(&quot;%'020B;\n&quot;, 0xAB);
    printf(&quot;%020B;\n&quot;, 0xAB);
    printf(&quot;....----....----....----....----\n&quot;);
    printf(&quot;%#021B;\n&quot;, 0xAB);
    printf(&quot;%'021B;\n&quot;, 0xAB);
    printf(&quot;%021B;\n&quot;, 0xAB);
    printf(&quot;....----....----....----....----\n&quot;);
    printf(&quot;%#022B;\n&quot;, 0xAB);
    printf(&quot;%'022B;\n&quot;, 0xAB);
    printf(&quot;%022B;\n&quot;, 0xAB);
    printf(&quot;....----....----....----....----\n&quot;);
    printf(&quot;%#023B;\n&quot;, 0xAB);
    printf(&quot;%'023B;\n&quot;, 0xAB);
    printf(&quot;%023B;\n&quot;, 0xAB);
    printf(&quot;....----....----....----....----\n&quot;);
    printf(&quot;%-#'19.11b;\n&quot;, 0xAB);
    printf(&quot;%#'019B;\n&quot;, 0xAB);
    printf(&quot;%#019B;\n&quot;, 0xAB);
    printf(&quot;....----....----....----....----\n&quot;);
    printf(&quot;%'019B;\n&quot;, 0xAB);
    printf(&quot;%019B;\n&quot;, 0xAB);
    printf(&quot;%#016b;\n&quot;, 0xAB);
    printf(&quot;....----....----....----....----\n&quot;);
    return 0;
}
static int
b_printf(FILE *stream, const struct printf_info *info,
         const void *const args[])
{
    char               bin[UINTMAX_WIDTH];
    size_t             min_len, bin_len;
    ssize_t            len, tmp;
    struct Printf_Pad  pad = {0};
    len = 0;
    min_len = b_bin_repr(bin, info, args[0]);
    bin_len = b_bin_len(info, min_len);
    pad.ch = pad_ch(info);
    if (pad.ch == ' ')
        pad.len = b_pad_len(info, bin_len);
    /* Padding with ' ' (right aligned) */
    if ((pad.ch == ' ') &amp;&amp; !info-&gt;left) {
        tmp = pad_spaces(stream, pad.len);
        if (tmp == EOF)
            return EOF;
        len += tmp;
    }
    /* &quot;0b&quot;/&quot;0B&quot; prefix */
    if (info-&gt;alt) {
        tmp = b_print_prefix(stream, info);
        if (tmp == EOF)
            return EOF;
        len += tmp;
    }
    /* Padding with '0' */
    if (pad.ch == '0') {
        tmp = b_pad_zeros(stream, info, min_len);
        if (tmp == EOF)
            return EOF;
        len += tmp;
    }
    /* Print number (including leading 0s to fill precision) */
    tmp = b_print_number(stream, info, bin, min_len, bin_len);
    if (tmp == EOF)
        return EOF;
    len += tmp;
    /* Padding with ' ' (left aligned) */
    if (info-&gt;left) {
        tmp = pad_spaces(stream, pad.len);
        if (tmp == EOF)
            return EOF;
        len += tmp;
    }
    return len;
}
static int
b_arginf_sz(const struct printf_info *info, size_t n, int argtypes[n],
            [[maybe_unused]] int size[n])
{
    if (n &lt; 1)
        return -1;
    if (info-&gt;is_long_double)
        argtypes[0] = PA_INT | PA_FLAG_LONG_LONG;
    else if (info-&gt;is_long)
        argtypes[0] = PA_INT | PA_FLAG_LONG;
    else
        argtypes[0] = PA_INT;
    return 1;
}
static uintmax_t
b_value(const struct printf_info *info, const void *arg)
{
    if (info-&gt;is_long_double)
        return *(const unsigned long long *)arg;
    if (info-&gt;is_long)
        return *(const unsigned long *)arg;
    /* short and char are both promoted to int */
    return *(const unsigned int *)arg;
}
static size_t
b_bin_repr(char bin[UINTMAX_WIDTH],
           const struct printf_info *info, const void *arg)
{
    size_t     min_len;
    uintmax_t  val;
    val = b_value(info, arg);
    bin[0] = '0';
    for (min_len = 0; val; min_len++) {
        bin[min_len] = '0' + (val % 2);
        val &gt;&gt;= 1;
    }
    return MAX(min_len, 1);
}
static size_t
b_bin_len(const struct printf_info *info, ptrdiff_t min_len)
{
    return MAX(info-&gt;prec, min_len);
}
static size_t
b_pad_len(const struct printf_info *info, ptrdiff_t bin_len)
{
    ptrdiff_t  pad_len;
    pad_len = info-&gt;width - bin_len;
    if (info-&gt;alt)
        pad_len -= 2;
    if (info-&gt;group)
        pad_len -= (bin_len - 1) / 4;
    return MAX(pad_len, 0);
}
static ssize_t
b_print_prefix(FILE *stream, const struct printf_info *info)
{
    ssize_t len;
    len = 0;
    if (fputc('0', stream) == EOF)
        return EOF;
    len++;
    if (fputc(info-&gt;spec, stream) == EOF)
        return EOF;
    len++;
    return len;
}
static ssize_t
b_pad_zeros(FILE *stream, const struct printf_info *info,
            ptrdiff_t min_len)
{
    ssize_t    len;
    ptrdiff_t  tmp;
    len = 0;
    tmp = info-&gt;width - (info-&gt;alt * 2);
    if (info-&gt;group)
        tmp -= tmp / 5 - !(tmp % 5);
    for (ptrdiff_t i = tmp - 1; i &gt; min_len - 1; i--) {
        if (fputc('0', stream) == EOF)
            return EOF;
        len++;
        if (!info-&gt;group || (i % 4))
            continue;
        if (fputc(GROUP_SEP, stream) == EOF)
            return EOF;
        len++;
    }
    return len;
}
static ssize_t
b_print_number(FILE *stream, const struct printf_info *info,
               const char bin[UINTMAX_WIDTH],
               size_t min_len, size_t bin_len)
{
    ssize_t  len;
    len = 0;
    /* Print leading zeros to fill precision */
    for (size_t i = bin_len - 1; i &gt; min_len - 1; i--) {
        if (fputc('0', stream) == EOF)
            return EOF;
        len++;
        if (!info-&gt;group || (i % 4))
            continue;
        if (fputc(GROUP_SEP, stream) == EOF)
            return EOF;
        len++;
    }
    /* Print number */
    for (size_t i = min_len - 1; i &lt; min_len; i--) {
        if (fputc(bin[i], stream) == EOF)
            return EOF;
        len++;
        if (!info-&gt;group || (i % 4) || !i)
            continue;
        if (fputc(GROUP_SEP, stream) == EOF)
            return EOF;
        len++;
    }
    return len;
}
static char
pad_ch(const struct printf_info *info)
{
    if ((info-&gt;prec != -1) || (info-&gt;pad == ' ') || info-&gt;left)
        return ' ';
    return '0';
}
static ssize_t
pad_spaces(FILE *stream, size_t pad_len)
{
    ssize_t  len;
    len = 0;
    for (size_t i = pad_len - 1; i &lt; pad_len; i--) {
        if (fputc(' ', stream) == EOF)
            return EOF;
        len++;
    }
    return len;
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-asprintf/">asprintf</a></b>(3), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), <b><a href="/docs/linux/man/3-wprintf/">wprintf</a></b>(3)</p>
