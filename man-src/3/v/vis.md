---
title: "vis(3)"
name: "vis"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vis/"
description: "vis, nvis, strvis, stravis, strnvis, strvisx, strnvisx, strenvisx, svis, snvis, strsvis, strsnvis, strsvisx, strsnvisx, strsenvisx – visually encode characters"
---

<p><code>vis</code>, <code>nvis</code>, <code>strvis</code>, <code>stravis</code>, <code>strnvis</code>, <code>strvisx</code>, <code>strnvisx</code>, <code>strenvisx</code>, <code>svis</code>, <code>snvis</code>, <code>strsvis</code>, <code>strsnvis</code>, <code>strsvisx</code>, <code>strsnvisx</code>, <code>strsenvisx</code> – visually encode characters</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vis.h&gt;
    (See libbsd(7) for include usage.)
  
  char *
  
  vis(char
    *dst, int c,
    int flag,
    int nextc);
char *
  
  nvis(char
    *dst, size_t dlen,
    int c,
    int flag,
    int nextc);
int
  
  strvis(char
    *dst, const char
    *src, int
  flag);
int
  
  stravis(char
    **dst, const char
    *src, int
  flag);
int
  
  strnvis(char
    *dst, size_t dlen,
    const char *src,
    int flag);
int
  
  strvisx(char
    *dst, const char
    *src, size_t len,
    int flag);
int
  
  strnvisx(char
    *dst, size_t dlen,
    const char *src,
    size_t len,
    int flag);
int
  
  strenvisx(char
    *dst, size_t dlen,
    const char *src,
    size_t len,
    int flag,
    int *cerr_ptr);
char *
  
  svis(char
    *dst, int c,
    int flag,
    int nextc,
    const char *extra);
char *
  
  snvis(char
    *dst, size_t dlen,
    int c,
    int flag,
    int nextc,
    const char *extra);
int
  
  strsvis(char
    *dst, const char
    *src, int flag,
    const char *extra);
int
  
  strsnvis(char
    *dst, size_t dlen,
    const char *src,
    int flag,
    const char *extra);
int
  
  strsvisx(char
    *dst, const char
    *src, size_t len,
    int flag,
    const char *extra);
int
  
  strsnvisx(char
    *dst, size_t dlen,
    const char *src,
    size_t len,
    int flag,
    const char *extra);
int
  
  strsenvisx(char
    *dst, size_t dlen,
    const char *src,
    size_t len,
    int flag,
    const char *extra,
    int *cerr_ptr);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>vis</code>() function copies into <var>dst</var> a string which represents the character <var>c</var>. If <var>c</var> needs no encoding, it is copied in unaltered. The string is null terminated, and a pointer to the end of the string is returned. The maximum length of any encoding is four bytes (not including the trailing <code>NUL</code>); thus, when encoding a set of characters into a buffer, the size of the buffer should be four times the number of bytes encoded, plus one for the trailing <code>NUL</code>. The flag parameter is used for altering the default range of characters considered for encoding and for altering the visual representation. The additional character, <var>nextc</var>, is only used when selecting the <code>VIS_CSTYLE</code> encoding format (explained below).</p>
<p>The <code>strvis</code>(), <code>stravis</code>(), <code>strnvis</code>(), <code>strvisx</code>(), and <code>strnvisx</code>() functions copy into <var>dst</var> a visual representation of the string <var>src</var>. The <code>strvis</code>() and <code>strnvis</code>() functions encode characters from <var>src</var> up to the first <code>NUL</code>. The <code>strvisx</code>() and <code>strnvisx</code>() functions encode exactly <var>len</var> characters from <var>src</var> (this is useful for encoding a block of data that may contain <code>NUL</code>'s). Both forms <code>NUL</code> terminate <var>dst</var>. The size of <var>dst</var> must be four times the number of bytes encoded from <var>src</var> (plus one for the <code>NUL</code>). Both forms return the number of characters in <var>dst</var> (not including the trailing <code>NUL</code>). The <code>stravis</code>() function allocates space dynamically to hold the string. The “<code>n</code>” versions of the functions also take an additional argument <var>dlen</var> that indicates the length of the <var>dst</var> buffer. If <var>dlen</var> is not large enough to fit the converted string then the <code>strnvis</code>() and <code>strnvisx</code>() functions return -1 and set <var>errno</var> to <code>ENOSPC</code>. The <code>strenvisx</code>() function takes an additional argument, <var>cerr_ptr</var>, that is used to pass in and out a multibyte conversion error flag. This is useful when processing single characters at a time when it is possible that the locale may be set to something other than the locale of the characters in the input data.</p>
<p>The functions <code>svis</code>(), <code>snvis</code>(), <code>strsvis</code>(), <code>strsnvis</code>(), <code>strsvisx</code>(), <code>strsnvisx</code>(), and <code>strsenvisx</code>() correspond to <code>vis</code>(), <code>nvis</code>(), <code>strvis</code>(), <code>strnvis</code>(), <code>strvisx</code>(), <code>strnvisx</code>(), and <code>strenvisx</code>() but have an additional argument <var>extra</var>, pointing to a <code>NUL</code> terminated list of characters. These characters will be copied encoded or backslash-escaped into <var>dst</var>. These functions are useful e.g. to remove the special meaning of certain characters to shells.</p>
<p>The encoding is a unique, invertible representation composed entirely of graphic characters; it can be decoded back into the original form using the <a href="/docs/linux/man/3-unvis/">unvis</a>(3bsd), strunvis(3bsd) or strnunvis(3bsd) functions.</p>
<p>There are two parameters that can be controlled: the range of characters that are encoded (applies only to <code>vis</code>(), <code>nvis</code>(), <code>strvis</code>(), <code>strnvis</code>(), <code>strvisx</code>(), and <code>strnvisx</code>()), and the type of representation used. By default, all non-graphic characters, except space, tab, and newline are encoded (see <a href="/docs/linux/man/3-isgraph/">isgraph</a>(3)). The following flags alter this:</p>
<dl> 
<dt><code>VIS_DQ</code></dt> 
<dd>Also encode double quotes</dd> 
<dt><code>VIS_GLOB</code></dt> 
<dd>Also encode the magic characters (‘<code>*</code>’, ‘<code>?</code>’, ‘<code>[</code>’, and ‘<code>#</code>’) recognized by <a href="/docs/linux/man/3-glob/">glob</a>(3).</dd> 
<dt><code>VIS_SHELL</code></dt> 
<dd>Also encode the meta characters used by shells (in addition to the glob characters): (‘<code>'</code>’, ‘<code>`</code>’, ‘<code>&quot;</code>’, ‘<code>;</code>’, ‘<code>&amp;</code>’, ‘<code>&lt;</code>’, ‘<code>&gt;</code>’, ‘<code>(</code>’, ‘<code>)</code>’, ‘<code>|</code>’, ‘<code>]</code>’, ‘<code>\</code>’, ‘<code>$</code>’, ‘<code>!</code>’, ‘<code>^</code>’, and ‘<code>~</code>’).</dd> 
<dt><code>VIS_SP</code></dt> 
<dd>Also encode space.</dd> 
<dt><code>VIS_TAB</code></dt> 
<dd>Also encode tab.</dd> 
<dt><code>VIS_NL</code></dt> 
<dd>Also encode newline.</dd> 
<dt><code>VIS_WHITE</code></dt> 
<dd>Synonym for <code>VIS_SP</code> | <code>VIS_TAB</code> | <code>VIS_NL</code>.</dd> 
<dt><code>VIS_META</code></dt> 
<dd>Synonym for <code>VIS_WHITE</code> | <code>VIS_GLOB</code> | <code>VIS_SHELL</code>.</dd> 
<dt><code>VIS_SAFE</code></dt> 
<dd>Only encode “unsafe” characters. Unsafe means control characters which may cause common terminals to perform unexpected functions. Currently this form allows space, tab, newline, backspace, bell, and return — in addition to all graphic characters — unencoded.</dd>
</dl>
<p>(The above flags have no effect for <code>svis</code>(), <code>snvis</code>(), <code>strsvis</code>(), <code>strsnvis</code>(), <code>strsvisx</code>(), and <code>strsnvisx</code>(). When using these functions, place all graphic characters to be encoded in an array pointed to by <var>extra</var>. In general, the backslash character should be included in this array, see the warning on the use of the <code>VIS_NOSLASH</code> flag below).</p>
<p>There are six forms of encoding. All forms use the backslash character ‘<code>\</code>’ to introduce a special sequence; two backslashes are used to represent a real backslash, except <code>VIS_HTTPSTYLE</code> that uses ‘<code>%</code>’, or <code>VIS_MIMESTYLE</code> that uses ‘<code>=</code>’. These are the visual formats:</p>
<dl> 
<dt>(default)</dt> 
<dd>Use an ‘<code>M</code>’ to represent meta characters (characters with the 8th bit set), and use caret ‘<code>^</code>’ to represent control characters (see <a href="/docs/linux/man/3-iscntrl/">iscntrl</a>(3)). The following formats are used: <dl> 
<dt><code>\^C</code></dt> 
<dd>Represents the control character ‘<code>C</code>’. Spans characters ‘<code>\000</code>’ through ‘<code>\037</code>’, and ‘<code>\177</code>’ (as ‘<code>\^?</code>’).</dd> 
<dt><code>\M-C</code></dt> 
<dd>Represents character ‘<code>C</code>’ with the 8th bit set. Spans characters ‘<code>\241</code>’ through ‘<code>\376</code>’.</dd> 
<dt><code>\M^C</code></dt> 
<dd>Represents control character ‘<code>C</code>’ with the 8th bit set. Spans characters ‘<code>\200</code>’ through ‘<code>\237</code>’, and ‘<code>\377</code>’ (as ‘<code>\M^?</code>’).</dd> 
<dt><code>\040</code></dt> 
<dd>Represents ASCII space.</dd> 
<dt><code>\240</code></dt> 
<dd>Represents Meta-space.</dd> </dl> </dd> 
<dt><code>VIS_CSTYLE</code></dt> 
<dd>Use C-style backslash sequences to represent standard non-printable characters. The following sequences are used to represent the indicated characters: <pre><code>\a</code> — BEL (007)
<code>\b</code> — BS (010)
<code>\f</code> — NP (014)
<code>\n</code> — NL (012)
<code>\r</code> — CR (015)
<code>\s</code> — SP (040)
<code>\t</code> — HT (011)
<code>\v</code> — VT (013)
<code>\0</code> — NUL (000)</pre> <p>When using this format, the <var>nextc</var> parameter is looked at to determine if a <code>NUL</code> character can be encoded as ‘<code>\0</code>’ instead of ‘<code>\000</code>’. If <var>nextc</var> is an octal digit, the latter representation is used to avoid ambiguity.</p> <p>Non-printable characters without C-style backslash sequences use the default representation.</p> </dd> 
<dt><code>VIS_OCTAL</code></dt> 
<dd>Use a three digit octal sequence. The form is ‘<code>\ddd</code>’ where <i>d</i> represents an octal digit.</dd> 
<dt><code>VIS_CSTYLE |</code> <code>VIS_OCTAL</code></dt> 
<dd>Same as <code>VIS_CSTYLE</code> except that non-printable characters without C-style backslash sequences use a three digit octal sequence.</dd> 
<dt><code>VIS_HTTPSTYLE</code></dt> 
<dd>Use URI encoding as described in RFC 1738. The form is ‘<code>%xx</code>’ where <i>x</i> represents a lower case hexadecimal digit.</dd> 
<dt><code>VIS_MIMESTYLE</code></dt> 
<dd>Use MIME Quoted-Printable encoding as described in RFC 2045, only don't break lines and don't handle CRLF. The form is ‘<code>=XX</code>’ where <i>X</i> represents an upper case hexadecimal digit.</dd>
</dl>
<p>There is one additional flag, <code>VIS_NOSLASH</code>, which inhibits the doubling of backslashes and the backslash before the default format (that is, control characters are represented by ‘<code>^C</code>’ and meta characters as ‘<code>M-C</code>’). With this flag set, the encoding is ambiguous and non-invertible.</p> <h2>MULTIBYTE CHARACTER SUPPORT</h2>
<p>These functions support multibyte character input. The encoding conversion is influenced by the setting of the <code>LC_CTYPE</code> environment variable which defines the set of characters that can be copied without encoding.</p>
<p>If <code>VIS_NOLOCALE</code> is set, processing is done assuming the C locale and overriding any other environment settings.</p>
<p>When 8-bit data is present in the input, <code>LC_CTYPE</code> must be set to the correct locale or to the C locale. If the locales of the data and the conversion are mismatched, multibyte character recognition may fail and encoding will be performed byte-by-byte instead.</p>
<p>As noted above, <var>dst</var> must be four times the number of bytes processed from <var>src</var>. But note that each multibyte character can be up to <code>MB_LEN_MAX</code> bytes so in terms of multibyte characters, <var>dst</var> must be four times <code>MB_LEN_MAX</code> times the number of characters processed from <var>src</var>.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>LC_CTYPE</code></dt> 
<dd>Specify the locale of the input data. Set to C if the input data locale is unknown.</dd>
</dl> <h2>ERRORS</h2>
<p>The functions <code>nvis</code>() and <code>snvis</code>() will return <code>NULL</code> and the functions <code>strnvis</code>(), <code>strnvisx</code>(), <code>strsnvis</code>(), and <code>strsnvisx</code>(), will return -1 when the <var>dlen</var> destination buffer size is not enough to perform the conversion while setting <var>errno</var> to:</p>
<dl> 
<dt>[<code>ENOSPC</code>]</dt> 
<dd>The destination buffer size is not large enough to perform the conversion.</dd>
</dl> <h2>SEE ALSO</h2>
<p>unvis(1), vis(1), <a href="/docs/linux/man/3-glob/">glob</a>(3), <a href="/docs/linux/man/3-unvis/">unvis</a>(3bsd)</p>
<p><cite>T. Berners-Lee, Uniform Resource Locators (URL), RFC 1738.</cite></p>
<p><cite>Multipurpose Internet Mail Extensions (MIME) Part One: Format of Internet Message Bodies, RFC 2045.</cite></p> <h2>HISTORY</h2>
<p>The <code>vis</code>(), <code>strvis</code>(), and <code>strvisx</code>() functions first appeared in 4.4BSD. The <code>svis</code>(), <code>strsvis</code>(), and <code>strsvisx</code>() functions appeared in NetBSD 1.5. The buffer size limited versions of the functions (<code>nvis</code>(), <code>strnvis</code>(), <code>strnvisx</code>(), <code>snvis</code>(), <code>strsnvis</code>(), and <code>strsnvisx</code>()) appeared in NetBSD 6.0 and FreeBSD 9.2. Multibyte character support was added in NetBSD 7.0 and FreeBSD 9.2.</p>
