---

title: "unicode_convert_tocbuf_fromutf8_init(3)"
name: "unicode_convert_tocbuf_fromutf8_init"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode_convert_tocbuf_fromutf8_init/"
description: "unicode_convert_tocbuf_fromutf8_init – unicode character set conversion"
---

<p>unicode_u_ucs4_native, unicode_u_ucs2_native, unicode_convert_init, unicode_convert, unicode_convert_deinit, unicode_convert_tocbuf_init, unicode_convert_tou_init, unicode_convert_fromu_init, unicode_convert_uc, unicode_convert_tocbuf_toutf8_init, unicode_convert_tocbuf_fromutf8_init, unicode_convert_toutf8, unicode_convert_fromutf8, unicode_convert_tobuf, unicode_convert_tou_tobuf, unicode_convert_fromu_tobuf - unicode character set conversion</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;courier-unicode.h&gt;
	    extern const char unicode_u_ucs4_native[];
	    extern const char unicode_u_ucs2_native[];
unicode_convert_handle_t unicode_convert_init(const char *src_chset, const char *dst_chset, void *cb_arg);
int unicode_convert(unicode_convert_handle_t handle, const char *text, size_t cnt);
int unicode_convert_deinit(unicode_convert_handle_t handle, int *errptr);
unicode_convert_handle_t unicode_convert_tocbuf_init(const char *src_chset, const char *dst_chset, char **cbufptr_ret, size_t *cbufsize_ret, int nullterminate);
unicode_convert_handle_t unicode_convert_tocbuf_toutf8_init(const char *src_chset, char **cbufptr_ret, size_t *cbufsize_ret, int nullterminate);
unicode_convert_handle_t unicode_convert_tocbuf_fromutf8_init(const char *dst_chset, char **cbufptr_ret, size_t *cbufsize_ret, int nullterminate);
unicode_convert_handle_t unicode_convert_tou_init(const char *src_chset, char32_t **ucptr_ret, size_t *ucsize_ret, int nullterminate);
unicode_convert_handle_t unicode_convert_fromu_init(const char *dst_chset, char **cbufptr_ret, size_t *cbufsize_ret, int nullterminate);
int unicode_convert_uc(unicode_convert_handle_t handle, const char32_t *text, size_t cnt);
char *unicode_convert_toutf8(const char *text, const char *charset, int *error);
char *unicode_convert_fromutf8(const char *text, const char *charset, int *error);
char *unicode_convert_tobuf(const char *text, const char *charset, const char *dstcharset, int *error);
int unicode_convert_toubuf(const char *text, size_t text_l, const char *charset, char32_t **uc, size_t *ucsize, int *error);
int unicode_convert_fromu_tobuf(const char32_t *utext, size_t utext_l, const char *charset, char **c, size_t *csize, int *error);</code></pre><h2>DESCRIPTION</h2>
<p><i>unicode_u_ucs4_native</i>[] contains the string “UCS-4BE” or “UCS-4LE”, matching the native char32_t endianness.</p>
<p><i>unicode_u_ucs2_native</i>[] contains the string “UCS-2BE” or “UCS-2LE”, matching the native char32_t endianness.</p>
<p><b>unicode_convert_init</b>(), <b>unicode_convert</b>(), and <b>unicode_convert_deinit</b>() are an adaption of th <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3) API that uses the same calling convention as the other algorithms in this unicode library, with some value-added features. These functions use <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3) to effect the actual character set conversion.</p>
<p><b>unicode_convert_init</b>() returns a non-NULL handle for the requested conversion, or NULL if the requested conversion is not available. <b>unicode_convert_init</b>() takes a pointer to the output function that receives receives converted character text. The output function receives a pointer to the converted character text, and the number of characters in the converted text. The output function gets repeatedly called, until it receives the entire converted text.</p>
<p>The character text to convert gets passed, repeatedly, to <b>unicode_convert</b>(). Each call to <b>unicode_convert</b>() results in the output function getting invoked, zero or more times, with each successive part of the converted text. Finally, <b>unicode_convert_deinit</b>() stops the conversion and deallocates the conversion handle.</p>
<p>It's possible that a call to <b>unicode_convert_deinit</b>() results in some additional calls to the output function, passing the remaining, final parts, of the converted text, before <b>unicode_convert_deinit</b>() deallocates the handle, and returns.</p>
<p>The output function should return 0 normally. A non-0 return indicates n error condition. <b>unicode_convert_deinit</b>() returns non-zero if any previous invocation of the output function returned non-zero (this includes any invocations of the output function resulting from this call, or prior <b>unicode_convert</b>() calls), or 0 if all invocations of the output function returned 0.</p>
<p>If the <i>errptr</i> is not NULL, *<i>errptr</i> gets set to non-zero if there were any conversion errors -- if there was any text that could not be converted to the destination character text.</p>
<p><b>unicode_convert</b>() also returns non-zero if it calls the output function and it returns non-zero, however the conversion handle remains allocated, so <b>unicode_convert_deinit</b>() must still be called, to clean that up.</p> <h3>Collecting converted text into a buffer</h3>
<p>Call <b>unicode_convert_tocbuf_init</b>() instead of <b>unicode_convert_init</b>(), then call <b>unicode_convert</b>() and <b>unicode_convert_deinit</b>() normally. The parameters to <b>unicode_convert_init</b>() specify the source and the destination character sets. <b>unicode_convert_tocbuf_toutf8_init</b>() is just an alias that specifies UTF-8 as the destination character set. <b>unicode_convert_tocbuf_fromutf8_init</b>() is just an alias that specifies UTF-8 as the source character st.</p>
<p>These functions supply an output function that collects the converted text into a malloc()ed buffer. If <b>unicode_convert_deinit</b>() returns 0, *<i>cbufptr_ret</i> gets initialized to a malloc()ed buffer, and the number of converted characters, the size of the malloc()ed buffer, get placed into *<i>cbufsize_ret</i>.</p>

<p><br/>
<b>Note</b>
</p><p>If the converted string is an empty string, *<i>cbufsize_ret</i> gets set to 0, but *<i>cbufptr_ret</i> still gets initialized (to a dummy malloced buffer).</p>
 <p>A non-zero <i>nullterminate</i> places a trailing \0 character after the converted string (this is included in *<i>cbufsize_ret</i>).</p> <h3>Converting between character sets and unicode</h3>
<p><b>unicode_convert_tou_init</b>() converts character text into a char32_t buffer. It works just like <b>unicode_convert_tocbuf_init</b>(), except that only the source character set gets specified and the output buffer is a char32_t buffer. <i>nullterminate</i> terminates the converted unicode characters with a U+0000.</p>
<p><b>unicode_convert_fromu_init</b>() converts char32_ts to the output character set, and also works like <b>unicode_convert_tocbuf_init</b>(). Additionally, in this case, <b>unicode_convert_uc</b>() works just like <b>unicode_convert</b>() except that the input sequence is a char32_t sequence, and the count parameter is th enumber of unicode characters.</p> <h3>One-shot conversions</h3>
<p><b>unicode_convert_toutf8</b>() converts the specified text in the specified text into a UTF-8 string, returning a malloced buffer. If <i>error</i> is not NULL, even if <b>unicode_convert_toutf8</b>() returns a non NULL value *<i>error</i> gets set to a non-zero value if a character conversion error has occurred, and some characters could not be converted.</p>
<p><b>unicode_convert_fromutf8</b>() does a similar conversion from UTF-8 <i>text</i> to the specified character set.</p>
<p><b>unicode_convert_tobuf</b>() does a similar conversion between two different character sets.</p>
<p><b>unicode_convert_tou_tobuf</b>() calls <b>unicode_convert_tou_init</b>(), feeds the character string through <b>unicode_convert</b>(), then calls <b>unicode_convert_deinit</b>(). If this function returns 0, *<i>uc</i> and *<i>ucsize</i> are set to a malloced buffer+size holding the unicode char array.</p>
<p><b>unicode_convert_fromu_tobuf</b>() calls <b>unicode_convert_fromu_init</b>(), feeds the unicode array through <b>unicode_convert_uc</b>(), then calls unicode_convert_deinit(). If this function returns 0, *<i>c</i> and *<i>csize</i> are set to a malloced buffer+size holding the char array.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-courier-unicode/">courier-unicode</a></b>(7), <b><a href="/docs/linux/man/3-unicode_convert_tocase/">unicode_convert_tocase</a></b>(3), <b><a href="/docs/linux/man/3-unicode_default_chset/">unicode_default_chset</a></b>(3).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p>
