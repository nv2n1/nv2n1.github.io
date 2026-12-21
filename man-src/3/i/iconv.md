---

title: "iconv(3)"
name: "iconv"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iconv/"
description: "iconv – perform character set conversion"
---

<p>iconv – perform character set conversion</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;iconv.h&gt;
size_t iconv(iconv_t cd,
             char **restrict inbuf, size_t *restrict inbytesleft,
             char **restrict outbuf, size_t *restrict outbytesleft);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>iconv</b>() function converts a sequence of characters in one character encoding to a sequence of characters in another character encoding. The <i>cd</i> argument is a conversion descriptor, previously created by a call to <b><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></b>(3); the conversion descriptor defines the character encodings that <b>iconv</b>() uses for the conversion. The <i>inbuf</i> argument is the address of a variable that points to the first character of the input sequence; <i>inbytesleft</i> indicates the number of bytes in that buffer. The <i>outbuf</i> argument is the address of a variable that points to the first byte available in the output buffer; <i>outbytesleft</i> indicates the number of bytes available in the output buffer.</p>
<p>The main case is when <i>inbuf</i> is not NULL and <i>*inbuf</i> is not NULL. In this case, the <b>iconv</b>() function converts the multibyte sequence starting at <i>*inbuf</i> to a multibyte sequence starting at <i>*outbuf</i>. At most <i>*inbytesleft</i> bytes, starting at <i>*inbuf</i>, will be read. At most <i>*outbytesleft</i> bytes, starting at <i>*outbuf</i>, will be written.</p>
<p>The <b>iconv</b>() function converts one multibyte character at a time, and for each character conversion it increments <i>*inbuf</i> and decrements <i>*inbytesleft</i> by the number of converted input bytes, it increments <i>*outbuf</i> and decrements <i>*outbytesleft</i> by the number of converted output bytes, and it updates the conversion state contained in <i>cd</i>. If the character encoding of the input is stateful, the <b>iconv</b>() function can also convert a sequence of input bytes to an update to the conversion state without producing any output bytes; such input is called a <i>shift sequence</i>. The conversion can stop for five reasons:</p>
<dl> 
<dt>•</dt> 
<dd>An invalid multibyte sequence is encountered in the input. In this case, it sets <i>errno</i> to <b>EILSEQ</b> and returns <i>(size_t) -1</i>. <i>*inbuf</i> is left pointing to the beginning of the invalid multibyte sequence.</dd> 
<dt>•</dt> 
<dd>A multibyte sequence is encountered that is valid but that cannot be translated to the character encoding of the output. This condition depends on the implementation and on the conversion descriptor. In the GNU C library and GNU libiconv, if <i>cd</i> was created without the suffix <b>//TRANSLIT</b> or <b>//IGNORE</b>, the conversion is strict: lossy conversions produce this condition. If the suffix <b>//TRANSLIT</b> was specified, transliteration can avoid this condition in some cases. In the musl C library, this condition cannot occur because a conversion to <b>'*'</b> is used as a fallback. In the FreeBSD, NetBSD, and Solaris implementations of <b>iconv</b>(), this condition cannot occur either, because a conversion to <b>'?'</b> is used as a fallback. When this condition is met, <b>iconv</b>() sets <i>errno</i> to <b>EILSEQ</b> and returns <i>(size_t) -1</i>. <i>*inbuf</i> is left pointing to the beginning of the unconvertible multibyte sequence.</dd> 
<dt>•</dt> 
<dd>The input byte sequence has been entirely converted, that is, <i>*inbytesleft</i> has gone down to 0. In this case, <b>iconv</b>() returns the number of nonreversible conversions performed during this call.</dd> 
<dt>•</dt> 
<dd>An incomplete multibyte sequence is encountered in the input, and the input byte sequence terminates after it. In this case, it sets <i>errno</i> to <b>EINVAL</b> and returns <i>(size_t) -1</i>. <i>*inbuf</i> is left pointing to the beginning of the incomplete multibyte sequence.</dd> 
<dt>•</dt> 
<dd>The output buffer has no more room for the next converted character. In this case, it sets <i>errno</i> to <b>E2BIG</b> and returns <i>(size_t) -1</i>.</dd>
</dl>
<p>A different case is when <i>inbuf</i> is NULL or <i>*inbuf</i> is NULL, but <i>outbuf</i> is not NULL and <i>*outbuf</i> is not NULL. In this case, the <b>iconv</b>() function attempts to set <i>cd</i>'s conversion state to the initial state and store a corresponding shift sequence at <i>*outbuf</i>. At most <i>*outbytesleft</i> bytes, starting at <i>*outbuf</i>, will be written. If the output buffer has no more room for this reset sequence, it sets <i>errno</i> to <b>E2BIG</b> and returns <i>(size_t) -1</i>. Otherwise, it increments <i>*outbuf</i> and decrements <i>*outbytesleft</i> by the number of bytes written.</p>
<p>A third case is when <i>inbuf</i> is NULL or <i>*inbuf</i> is NULL, and <i>outbuf</i> is NULL or <i>*outbuf</i> is NULL. In this case, the <b>iconv</b>() function sets <i>cd</i>'s conversion state to the initial state.</p> <h2>RETURN VALUE</h2>
<p>The <b>iconv</b>() function returns the number of characters converted in a nonreversible way during this call; reversible conversions are not counted. In case of error, <b>iconv</b>() returns <i>(size_t) -1</i> and sets <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<p>The following errors can occur, among others:</p>
<dl> 
<dt><b>E2BIG</b></dt> 
<dd>There is not sufficient room at <i>*outbuf</i>.</dd> 
<dt><b>EILSEQ</b></dt> 
<dd>An invalid multibyte sequence has been encountered in the input.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>An incomplete multibyte sequence has been encountered in the input.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>iconv ()</td> <td>Thread safety</td> <td>MT-Safe race:cd</td> </tr>
</table>
<p>The <b>iconv</b>() function is MT-Safe, as long as callers arrange for mutual exclusion on the <i>cd</i> argument.</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. POSIX.1-2001.</p> <h2>NOTES</h2>
<p>In each series of calls to <b>iconv</b>(), the last should be one with <i>inbuf</i> or <i>*inbuf</i> equal to NULL, in order to flush out any partially converted input.</p>
<p>Although <i>inbuf</i> and <i>outbuf</i> are typed as <i>char **</i>, this does not mean that the objects they point can be interpreted as C strings or as arrays of characters: the interpretation of character byte sequences is handled internally by the conversion functions. In some encodings, a zero byte may be a valid part of a multibyte character.</p>
<p>The caller of <b>iconv</b>() must ensure that the pointers passed to the function are suitable for accessing characters in the appropriate character set. This includes ensuring correct alignment on platforms that have tight restrictions on alignment.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-iconv_close/">iconv_close</a></b>(3), <b><a href="/docs/linux/man/3-iconv_open/">iconv_open</a></b>(3), <b><a href="/docs/linux/man/8-iconvconfig/">iconvconfig</a></b>(8)</p>
