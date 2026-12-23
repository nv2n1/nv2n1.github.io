---
title: "string_copying(7)"
name: "string_copying"
section: "7"
letter: "s"
url: "/docs/linux/man/7-string_copying/"
description: "stpcpy, strcpy, strcat, stpecpy, strtcpy, strlcpy, strlcat, stpncpy, strncpy, strncat – copying strings and character sequences"
---

<p>stpcpy, strcpy, strcat, stpecpy, strtcpy, strlcpy, strlcat, stpncpy, strncpy, strncat – copying strings and character sequences</p> <h2>SYNOPSIS</h2>
<h3>Strings</h3><pre><code>// Chain-copy a string.
char *stpcpy(char *restrict dst, const char *restrict src);
// Copy/catenate a string.
char *strcpy(char *restrict dst, const char *restrict src);
char *strcat(char *restrict dst, const char *restrict src);
// Chain-copy a string with truncation.
char *stpecpy(char *dst, char end[0], const char *restrict src);
// Copy/catenate a string with truncation.
ssize_t strtcpy(size_t dsize;
               char dst[restrict dsize], const char *restrict src,
               size_t dsize);
size_t strlcpy(size_t dsize;
               char dst[restrict dsize], const char *restrict src,
               size_t dsize);
size_t strlcat(size_t dsize;
               char dst[restrict dsize], const char *restrict src,
               size_t dsize);</code></pre><h3>Null-padded character sequences</h3><pre><code>// Fill a fixed-size buffer with characters from a string
// and pad with null bytes.
char *strncpy(size_t dsize;
              char dst[restrict dsize], const char *restrict src,
               size_t dsize);
char *stpncpy(size_t dsize;
              char dst[restrict dsize], const char *restrict src,
               size_t dsize);
// Chain-copy a null-padded character sequence into a character sequence.
mempcpy(dst, src, strnlen(src, countof(src)));
// Chain-copy a null-padded character sequence into a string.
stpcpy(mempcpy(dst, src, strnlen(src, countof(src))), "");
// Catenate a null-padded character sequence into a string.
char *strncat(size_t ssize;
               char *restrict dst, const char src[restrict ssize],
               size_t ssize);
// Duplicate a null-padded character sequence into a string.
char *strndup(size_t ssize;
               const char src[ssize], size_t ssize);</code></pre><h3>Length-bounded character sequences</h3><pre><code>// Chain-copy a length-bounded character sequence.
void *mempcpy(size_t len;
               void dst[restrict len], const void src[restrict len],
               size_t len);
// Chain-copy a length-bounded character sequence into a string.
stpcpy(mempcpy(dst, src, len), "");</code></pre><h2>DESCRIPTION</h2> <h3>Terms (and abbreviations)</h3>
<dl> 
<dt><i>string </i>(<i>str</i>)</dt> 
<dd>is a sequence of zero or more non-null characters followed by a null character.</dd> 
<dt><i>character sequence</i></dt> 
<dd>is a sequence of zero or more non-null characters. A program should never use a character sequence where a string is required. However, with appropriate care, a string can be used in the place of a character sequence.</dd>
</dl> <dl> 
<dt><i>null-padded character sequence</i></dt> 
<dd>Character sequences can be contained in fixed-size buffers, which contain padding null bytes after the character sequence, to fill the rest of the buffer without affecting the character sequence; however, those padding null bytes are not part of the character sequence. Don't confuse null-padded with null-terminated: null-padded means 0 or more padding null bytes, while null-terminated means exactly 1 terminating null character.</dd> 
<dt><i>length-bounded character sequence</i></dt> 
<dd>Character sequence delimited by its length. It may be a slice of a larger character sequence, or even of a string.</dd>
</dl> <dl> 
<dt><i>length </i>(<i>len</i>)</dt> 
<dd>is the number of non-null characters in a string or character sequence. It is the return value of <i>strlen(str)</i> and of <i>strnlen(buf, size)</i>.</dd> 
<dt><i>size</i></dt> 
<dd>refers to the entire buffer where the string or character sequence is contained.</dd> 
<dt><i>end</i></dt> 
<dd>is the name of a pointer to one past the last element of a buffer. It is equivalent to <i>&amp;str[size]</i>. It is used as a sentinel value, to be able to truncate strings or character sequences instead of overrunning the containing buffer.</dd> 
<dt><i>copy</i></dt> 
<dd>This term is used when the writing starts at the first element pointed to by <i>dst</i>.</dd> 
<dt><i>catenate</i></dt> 
<dd>This term is used when a function first finds the terminating null character in <i>dst</i>, and then starts writing at that position.</dd> 
<dt><i>chain</i></dt> 
<dd>This term is used when it's the programmer who provides a pointer to the terminating null character in the string <i>dst</i> (or one after the last character in a character sequence), and the function starts writing at that location. The function returns a pointer to the new location of the terminating null character (or one after the last character in a character sequence) after the call, so that the programmer can use it to chain such calls.</dd> 
<dt><i>duplicate</i></dt> 
<dd>Allocate a new buffer where a copy is placed.</dd>
</dl> <h3>Copy, catenate, and chain-copy</h3>
<p>Originally, there was a distinction between functions that copy and those that catenate. However, newer functions that copy while allowing chaining cover both use cases with a single API. They are also algorithmically faster, since they don't need to search for the terminating null character of the existing string. However, functions that catenate have a much simpler use, so if performance is not important, it can make sense to use them for improving readability.</p>
<p>The pointer returned by functions that allow chaining is a byproduct of the copy operation, so it has no performance costs. Functions that return such a pointer, and thus can be chained, have names of the form *<b>stp</b>*(), since it's common to name the pointer just <i>p</i>.</p>
<p>Chain-copying functions that truncate should accept a pointer to the end of the destination buffer, and have names of the form *<b>stpe</b>*(). This allows not having to recalculate the remaining size after each call.</p> <h3>Truncate or not?</h3>
<p>The first thing to note is that programmers should be careful with buffers, so they always have the correct size, and truncation is not necessary.</p>
<p>In most cases, truncation is not desired, and it is simpler to just do the copy. Simpler code is safer code. Programming against programming mistakes by adding more code just adds more points where mistakes can be made.</p>
<p>Nowadays, compilers can detect most programmer errors with features like compiler warnings, static analyzers, and <b>_FORTIFY_SOURCE</b> (see <b><a href="/docs/linux/man/7-ftm/">ftm</a></b>(7)). Keeping the code simple helps these overflow-detection features be more precise.</p>
<p>When validating user input, code should normally not truncate, but instead fail and prevent the copy at all.</p>
<p>In some cases, however, it makes sense to truncate.</p>
<p>Functions that truncate:</p>
<dl> 
<dt>•</dt> 
<dd><b>stpecpy</b>()</dd> 
<dt>•</dt> 
<dd><b>strtcpy</b>()</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/3-strlcpy/">strlcpy</a></b>(3bsd) and <b><a href="/docs/linux/man/3-strlcat/">strlcat</a></b>(3bsd) are similar, but have important performance problems; see BUGS.</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/3-stpncpy/">stpncpy</a></b>(3) and <b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3) also truncate, but they don't write strings, but rather null-padded character sequences.</dd>
</dl> <h3>Null-padded character sequences</h3>
<p>For historic reasons, some standard APIs and file formats, such as <b><a href="/docs/linux/man/5-utmpx/">utmpx</a></b>(5) and <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1), use null-padded character sequences in fixed-size buffers. To interface with them, specialized functions need to be used.</p>
<p>To copy bytes from strings into these buffers, use <b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3) or <b><a href="/docs/linux/man/3-stpncpy/">stpncpy</a></b>(3).</p>
<p>To read a null-padded character sequence, use <i>strnlen(src, countof(src))</i>, and then you can treat it as a length-bounded character sequence; or use <b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3) or <b><a href="/docs/linux/man/3-strndup/">strndup</a></b>(3) directly.</p> <h3>Length-bounded character sequences</h3>
<p>The simplest character sequence copying function is <b><a href="/docs/linux/man/3-mempcpy/">mempcpy</a></b>(3). It requires always knowing the length of your character sequences, for which structures can be used. It makes the code much faster, since you always know the length of your character sequences, and can do the minimal copies and length measurements. <b><a href="/docs/linux/man/3-mempcpy/">mempcpy</a></b>(3) copies character sequences, so you need to explicitly set the terminating null character if you need a string.</p>
<p>In programs that make considerable use of strings or character sequences, and need the best performance, using overlapping character sequences can make a big difference. It allows holding subsequences of a larger character sequence, while not duplicating memory nor using time to do a copy.</p>
<p>However, this is delicate, since it requires using character sequences. C library APIs use strings, so programs that use character sequences will have to take care of differentiating strings from character sequences.</p>
<p>To copy a length-bounded character sequence, use <b><a href="/docs/linux/man/3-mempcpy/">mempcpy</a></b>(3).</p>
<p>To copy a length-bounded character sequence into a string, use <i>stpcpy(mempcpy(dst, src, len), &quot;&quot;)</i>.</p>
<p>A string is also accepted as input, because <b><a href="/docs/linux/man/3-mempcpy/">mempcpy</a></b>(3) asks for the length, and a string is composed of a character sequence of the same length plus a terminating null character.</p> <h3>String vs character sequence</h3>
<p>Some functions only operate on strings. Those require that the input <i>src</i> is a string, and guarantee an output string (even when truncation occurs). Functions that catenate also require that <i>dst</i> holds a string before the call. List of functions:</p>
<dl> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/3-stpcpy/">stpcpy</a></b>(3)</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/3-strcpy/">strcpy</a></b>(3), <b><a href="/docs/linux/man/3-strcat/">strcat</a></b>(3)</dd> 
<dt>•</dt> 
<dd><b>stpecpy</b>()</dd> 
<dt>•</dt> 
<dd><b>strtcpy</b>()</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/3-strlcpy/">strlcpy</a></b>(3bsd), <b><a href="/docs/linux/man/3-strlcat/">strlcat</a></b>(3bsd)</dd>
</dl>
<p>Other functions require an input string, but create a character sequence as output. These functions have confusing names, and have a long history of misuse. List of functions:</p>
<dl> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/3-stpncpy/">stpncpy</a></b>(3)</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3)</dd>
</dl>
<p>Other functions operate on an input character sequence, and create an output string. Functions that catenate also require that <i>dst</i> holds a string before the call. <b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3) has an even more misleading name than the functions above. List of functions:</p>
<dl> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3)</dd> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/3-strndup/">strndup</a></b>(3)</dd>
</dl>
<p>Other functions operate on an input character sequence to create an output character sequence. List of functions:</p>
<dl> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/3-mempcpy/">mempcpy</a></b>(3)</dd>
</dl> <h3>Functions</h3>
<dl> 
<dt><b><a href="/docs/linux/man/3-stpcpy/">stpcpy</a></b>(3)</dt> 
<dd>Copy the input string into a destination string. The programmer is responsible for allocating a buffer large enough. It returns a pointer suitable for chaining.</dd> 
<dt><b><a href="/docs/linux/man/3-strcpy/">strcpy</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-strcat/">strcat</a></b>(3)</dt> 
<dd>Copy and catenate the input string into a destination string. The programmer is responsible for allocating a buffer large enough.</dd>
<dd><b><a href="/docs/linux/man/3-stpcpy/">stpcpy</a></b>(3) is a faster alternative to these functions.</dd></dl>
<dl> 
<dt><b>stpecpy</b>()</dt> 
<dd>Chain-copy the input string into a destination string. If the destination buffer, limited by a pointer to its end, isn't large enough to hold the copy, the resulting string is truncated (but it is guaranteed to be null-terminated). It returns a pointer suitable for chaining. Truncation needs to be detected only once after the last chained call.</dd>
<dd>This function is not provided by any library; see EXAMPLES for a reference implementation.</dd></dl>
<dl> 
<dt><b>strtcpy</b>()</dt> 
<dd>Copy the input string into a destination string. If the destination buffer isn't large enough to hold the copy, the resulting string is truncated (but it is guaranteed to be null-terminated). It returns the length of the string, or -1 if it truncated.</dd>
<dd>This function is not provided by any library; see EXAMPLES for a reference implementation.</dd></dl>
<dl> 
<dt><b><a href="/docs/linux/man/3-strlcpy/">strlcpy</a></b>(3bsd)</dt> 
 
<dt><b><a href="/docs/linux/man/3-strlcat/">strlcat</a></b>(3bsd)</dt> 
<dd>Copy and catenate the input string into a destination string. If the destination buffer, limited by its size, isn't large enough to hold the copy, the resulting string is truncated (but it is guaranteed to be null-terminated). They return the length of the total string they tried to create.</dd>
<dd>Check BUGS before using these functions.</dd> 
 
<dd><b>strtcpy</b>() and <b>stpecpy</b>() are better alternatives to these functions.</dd></dl>
<dl> 
<dt><b><a href="/docs/linux/man/3-stpncpy/">stpncpy</a></b>(3)</dt> 
<dd>Copy the input string into a destination null-padded character sequence in a fixed-size buffer. If the destination buffer, limited by its size, isn't large enough to hold the copy, the resulting character sequence is truncated. Since it creates a character sequence, it doesn't need to write a terminating null character. It's impossible to distinguish truncation by the result of the call, from a character sequence that just fits the destination buffer; truncation should be detected by comparing the length of the input string with the size of the destination buffer.</dd> 
<dt><b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3)</dt> 
<dd>This function is identical to <b><a href="/docs/linux/man/3-stpncpy/">stpncpy</a></b>(3) except for the return value.</dd>
<dd><b><a href="/docs/linux/man/3-stpncpy/">stpncpy</a></b>(3) is a more useful alternative to this function.</dd></dl>
<dl> 
<dt><b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3)</dt> 
<dd>Catenate the input character sequence, contained in a null-padded fixed-size buffer, into a destination string. The programmer is responsible for allocating a buffer large enough.</dd>
<dd>Do not confuse this function with <b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3); they are not related at all.</dd> 
 
<dd><i>stpcpy(mempcpy(dst, src, strnlen(src, countof(src))), &quot;&quot;)</i> is a faster alternative to this function.</dd></dl>
<dl> 
<dt><b><a href="/docs/linux/man/3-strndup/">strndup</a></b>(3)</dt> 
<dd>Duplicate the input character sequence, contained in a null-padded fixed-size buffer, into a newly allocated destination string.</dd>
<dd>The string must be freed with <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</dd></dl>
<dl> 
<dt><b><a href="/docs/linux/man/3-mempcpy/">mempcpy</a></b>(3)</dt> 
<dd>Copy the input character sequence, limited by its length, into a destination character sequence. The programmer is responsible for allocating a buffer large enough. It returns a pointer suitable for chaining.</dd>
</dl> <h2>RETURN VALUE</h2>
<dl> 
<dt><b><a href="/docs/linux/man/3-stpcpy/">stpcpy</a></b>(3)</dt> 
<dd>A pointer to the terminating null character in the destination string.</dd> 
<dt><b>stpecpy</b>()</dt> 
<dd>A pointer to the terminating null character in the destination string, on success. On error, NULL is returned, and <i>errno</i> is set to indicate the error.</dd> 
<dt><b><a href="/docs/linux/man/3-mempcpy/">mempcpy</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-stpncpy/">stpncpy</a></b>(3)</dt> 
<dd>A pointer to one after the last character in the destination character sequence.</dd> 
<dt><b>strtcpy</b>()</dt> 
<dd>The length of the string, on success. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</dd> 
<dt><b><a href="/docs/linux/man/3-strlcpy/">strlcpy</a></b>(3bsd)</dt> 
 
<dt><b><a href="/docs/linux/man/3-strlcat/">strlcat</a></b>(3bsd)</dt> 
<dd>The length of the total string that they tried to create (as if truncation didn't occur).</dd> 
<dt><b><a href="/docs/linux/man/3-strcpy/">strcpy</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-strcat/">strcat</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3)</dt> 
<dd>The <i>dst</i> pointer.</dd> 
<dt><b><a href="/docs/linux/man/3-strndup/">strndup</a></b>(3)</dt> 
<dd>The newly allocated string.</dd>
</dl> <h2>ERRORS</h2>
<p>Most of these functions don't set <i>errno</i>.</p>
<dl> 
<dt><b>stpecpy</b>()</dt> 
 
<dt><b>strtcpy</b>()</dt> 

</dl> <dl> 
<dt><b>ENOBUFS</b></dt> 
<dd><i>dsize</i> was <b>0</b>.</dd> 
<dt><b>E2BIG</b></dt> 
<dd>The string has been truncated.</dd>
</dl> <dl> 
<dt><b><a href="/docs/linux/man/3-strndup/">strndup</a></b>(3)</dt> 

</dl> <dl> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory available to allocate duplicate string.</dd>
</dl> <h2>NOTES</h2>
<p>The Linux kernel has an internal function for copying strings, <b><a href="/docs/linux/man/9-strscpy/">strscpy</a></b>(9), which is identical to <b>strtcpy</b>(), except that it returns <b>-E2BIG</b> instead of -1 and it doesn't set <i>errno</i>.</p> <h2>CAVEATS</h2>
<p>Don't mix chain calls to truncating and non-truncating functions. It is conceptually wrong unless you know that the first part of a copy will always fit. Anyway, the performance difference will probably be negligible, so it will probably be more clear if you use consistent semantics: either truncating or non-truncating. Calling a non-truncating function after a truncating one is necessarily wrong.</p> <h2>BUGS</h2>
<p><b><a href="/docs/linux/man/3-strlcpy/">strlcpy</a></b>(3) and <b><a href="/docs/linux/man/3-strlcat/">strlcat</a></b>(3) need to read the entire <i>src</i> string, even if the destination buffer is small. This makes them vulnerable to Denial of Service (DoS) attacks if an attacker can control the length of the <i>src</i> string. And if not, they're still unnecessarily slow.</p> <h2>EXAMPLES</h2>
<p>The following are examples of correct use of each of these functions.</p>
<dl> 
<dt><b><a href="/docs/linux/man/3-stpcpy/">stpcpy</a></b>(3)</dt> 
<dd> <pre>p = buf;
p = stpcpy(p, &quot;Hello &quot;);
p = stpcpy(p, &quot;world&quot;);
p = stpcpy(p, &quot;!&quot;);
len = p - buf;
puts(buf);
    </pre> </dd> 
<dt><b><a href="/docs/linux/man/3-strcpy/">strcpy</a></b>(3)</dt> 
 
<dt><b><a href="/docs/linux/man/3-strcat/">strcat</a></b>(3)</dt> 
<dd> <pre>strcpy(buf, &quot;Hello &quot;);
strcat(buf, &quot;world&quot;);
strcat(buf, &quot;!&quot;);
len = strlen(buf);
puts(buf);
    </pre> </dd> 
<dt><b>stpecpy</b>()</dt> 
<dd> <pre>end = buf + countof(buf);
p = buf;
p = stpecpy(p, end, &quot;Hello &quot;);
p = stpecpy(p, end, &quot;world&quot;);
p = stpecpy(p, end, &quot;!&quot;);
if (p == NULL) {
    len = countof(buf) - 1;
    goto toolong;
}
len = p - buf;
puts(buf);
    </pre> </dd> 
<dt><b>strtcpy</b>()</dt> 
<dd> <pre>len = strtcpy(buf, &quot;Hello world!&quot;, countof(buf));
if (len == -1)
    goto toolong;
puts(buf);
    </pre> </dd> 
<dt><b><a href="/docs/linux/man/3-strlcpy/">strlcpy</a></b>(3bsd)</dt> 
 
<dt><b><a href="/docs/linux/man/3-strlcat/">strlcat</a></b>(3bsd)</dt> 
<dd> <pre>if (strlcpy(buf, &quot;Hello &quot;, countof(buf)) &gt;= countof(buf))
    goto toolong;
if (strlcat(buf, &quot;world&quot;, countof(buf)) &gt;= countof(buf))
    goto toolong;
len = strlcat(buf, &quot;!&quot;, countof(buf));
if (len &gt;= countof(buf))
    goto toolong;
puts(buf);
    </pre> </dd> 
<dt><b><a href="/docs/linux/man/3-stpncpy/">stpncpy</a></b>(3)</dt> 
<dd> <pre>p = stpncpy(u-&gt;ut_user, &quot;alx&quot;, countof(u-&gt;ut_user));
if (countof(u-&gt;ut_user) &lt; strlen(&quot;alx&quot;))
    goto toolong;
len = p - u-&gt;ut_user;
fwrite(u-&gt;ut_user, 1, len, stdout);
    </pre> </dd> 
<dt><b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3)</dt> 
<dd> <pre>strncpy(u-&gt;ut_user, &quot;alx&quot;, countof(u-&gt;ut_user));
if (countof(u-&gt;ut_user) &lt; strlen(&quot;alx&quot;))
    goto toolong;
len = strnlen(u-&gt;ut_user, countof(u-&gt;ut_user));
fwrite(u-&gt;ut_user, 1, len, stdout);
    </pre> </dd> 
<dt><i>mempcpy(dst, src, strnlen(src, countof(src)))</i></dt> 
<dd> <pre>char  buf[countof(u-&gt;ut_user)];
p = buf;
p = mempcpy(p, u-&gt;ut_user, strnlen(u-&gt;ut_user, countof(u-&gt;ut_user)));
len = p - buf;
fwrite(buf, 1, len, stdout);
    </pre> </dd> 
<dt><i>stpcpy(mempcpy(dst, src, strnlen(src, countof(src))), &quot;&quot;)</i></dt> 
<dd> <pre>char  buf[countof(u-&gt;ut_user) + 1];
p = buf;
p = mempcpy(p, u-&gt;ut_user, strnlen(u-&gt;ut_user, countof(u-&gt;ut_user)));
p = stpcpy(p, &quot;&quot;);
len = p - buf;
puts(buf);
    </pre> </dd> 
<dt><b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3)</dt> 
<dd> <pre>char  buf[countof(u-&gt;ut_user) + 1];
strcpy(buf, &quot;&quot;);
strncat(buf, u-&gt;ut_user, countof(u-&gt;ut_user));
len = strlen(buf);
puts(buf);
    </pre> </dd> 
<dt><b><a href="/docs/linux/man/3-strndup/">strndup</a></b>(3)</dt> 
<dd> <pre>buf = strndup(u-&gt;ut_user, countof(u-&gt;ut_user));
len = strlen(buf);
puts(buf);
free(buf);
    </pre> </dd> 
<dt><b><a href="/docs/linux/man/3-mempcpy/">mempcpy</a></b>(3)</dt> 
<dd> <pre>p = buf;
p = mempcpy(p, &quot;Hello &quot;, 6);
p = mempcpy(p, &quot;world&quot;, 5);
p = mempcpy(p, &quot;!&quot;, 1);
len = p - buf;
fwrite(buf, 1, len, stdout);
    </pre> </dd> 
<dt><i>stpcpy(mempcpy(dst, src, len), &quot;&quot;)</i></dt> 
<dd> <pre>p = buf;
p = mempcpy(p, &quot;Hello &quot;, 6);
p = mempcpy(p, &quot;world&quot;, 5);
p = mempcpy(p, &quot;!&quot;, 1);
p = stpcpy(p, &quot;&quot;);
len = p - buf;
puts(buf);
    </pre> </dd>
</dl> <h3>Implementations</h3>
<p>Here are reference implementations for functions not provided by libc.</p>

<pre>/* This code is in the public domain.  */
char *
<i>stpecpy</i>(char *dst, char end[0], const char *restrict src)
{
    size_t  dlen;
    if (dst == NULL)
        return NULL;
    dlen = strtcpy(dst, src, end - dst);
    return (dlen == -1) ? NULL : dst + dlen;
}
ssize_t
<i>strtcpy</i>(char *restrict dst, const char *restrict src, size_t dsize)
{
    bool    trunc;
    size_t  dlen, slen;
    if (dsize == 0) {
        errno = ENOBUFS;
        return -1;
    }
    slen = strnlen(src, dsize);
    trunc = (slen == dsize);
    dlen = slen - trunc;
    stpcpy(mempcpy(dst, src, dlen), &quot;&quot;);
    if (trunc)
        errno = E2BIG;
    return trunc ? -1 : slen;
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-bzero/">bzero</a></b>(3), <b><a href="/docs/linux/man/3-memcpy/">memcpy</a></b>(3), <b><a href="/docs/linux/man/3-memccpy/">memccpy</a></b>(3), <b><a href="/docs/linux/man/3-mempcpy/">mempcpy</a></b>(3), <b><a href="/docs/linux/man/3-stpcpy/">stpcpy</a></b>(3), <b><a href="/docs/linux/man/3-strlcpy/">strlcpy</a></b>(3bsd), <b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3), <b><a href="/docs/linux/man/3-stpncpy/">stpncpy</a></b>(3), <b><a href="/docs/linux/man/3-string/">string</a></b>(3)</p>
