---

title: "mbstowcs(3)"
name: "mbstowcs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mbstowcs/"
description: "mbstowcs – convert a multibyte string to a wide-character string"
---

<p>mbstowcs – convert a multibyte string to a wide-character string</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
size_t mbstowcs(size_t dsize;
                wchar_t dest[restrict dsize], const char *restrict src,
                size_t dsize);</code></pre><h2>DESCRIPTION</h2>
<p>If <i>dest</i> is not NULL, convert the multibyte string <i>src</i> to a wide-character string starting at <i>dest</i>. At most <i>dsize</i> wide characters are written to <i>dest</i>. The sequence of characters in the string <i>src</i> shall begin in the initial shift state. The conversion can stop for three reasons:</p>
<dl> 
<dt>•</dt> 
<dd>An invalid multibyte sequence has been encountered. In this case, <i>(size_t) -1</i> is returned.</dd> 
<dt>•</dt> 
<dd><i>dsize</i> non-L'\0' wide characters have been stored at <i>dest</i>. In this case, the number of wide characters written to <i>dest</i> is returned, but the shift state at this point is lost.</dd> 
<dt>•</dt> 
<dd>The multibyte string has been completely converted, including the terminating null character ('\0'). In this case, the number of wide characters written to <i>dest</i>, excluding the terminating null wide character, is returned.</dd>
</dl>
<p>If <i>dest</i> is NULL, <i>dsize</i> is ignored, and the conversion proceeds as above, except that the converted wide characters are not written out to memory, and that no length limit exists.</p>
<p>In order to avoid the case 2 above, the programmer should make sure <i>dsize</i> is greater than or equal to <i>mbstowcs(NULL,src,0)+1</i>.</p>
<p>The programmer must ensure that there is room for at least <i>dsize</i> wide characters at <i>dest</i>.</p> <h2>RETURN VALUE</h2>
<p>The number of wide characters that make up the converted part of the wide-character string, not including the terminating null wide character. If an invalid multibyte sequence was encountered, <i>(size_t) -1</i> is returned.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>mbstowcs ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The function <b><a href="/docs/linux/man/3-mbsrtowcs/">mbsrtowcs</a></b>(3) provides a better interface to the same functionality.</p> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C99.</p> <h2>NOTES</h2>
<p>The behavior of <b>mbstowcs</b>() depends on the <b>LC_CTYPE</b> category of the current locale.</p> <h2>EXAMPLES</h2>
<p>The program below illustrates the use of <b>mbstowcs</b>(), as well as some of the wide character classification functions. An example run is the following:</p>

<pre>$ ./t_mbstowcs de_DE.UTF-8 Grüße!
Length of source string (excluding terminator):
    8 bytes
    6 multibyte characters
Wide character string is: Grüße! (6 characters)
    G alpha upper
    r alpha lower
    ü alpha lower
    ß alpha lower
    e alpha lower
    ! !alpha
</pre><h3>Program source</h3>

<pre>#include &lt;locale.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#include &lt;wchar.h&gt;
#include &lt;wctype.h&gt;
int
main(int argc, char *argv[])
{
    size_t mbslen;      /* Number of multibyte characters in source */
    wchar_t *wcs;       /* Pointer to converted wide character string */
    if (argc &lt; 3) {
        fprintf(stderr, &quot;Usage: %s &lt;locale&gt; &lt;string&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    /* Apply the specified locale.  */
    if (setlocale(LC_ALL, argv[1]) == NULL) {
        perror(&quot;setlocale&quot;);
        exit(EXIT_FAILURE);
    }
    /* Calculate the length required to hold argv[2] converted to
       a wide character string.  */
    mbslen = mbstowcs(NULL, argv[2], 0);
    if (mbslen == (size_t) -1) {
        perror(&quot;mbstowcs&quot;);
        exit(EXIT_FAILURE);
    }
    /* Describe the source string to the user.  */
    printf(&quot;Length of source string (excluding terminator):\n&quot;);
    printf(&quot;    %zu bytes\n&quot;, strlen(argv[2]));
    printf(&quot;    %zu multibyte characters\n\n&quot;, mbslen);
    /* Allocate wide character string of the desired size.  Add 1
       to allow for terminating null wide character (L'\0').  */
    wcs = calloc(mbslen + 1, sizeof(*wcs));
    if (wcs == NULL) {
        perror(&quot;calloc&quot;);
        exit(EXIT_FAILURE);
    }
    /* Convert the multibyte character string in argv[2] to a
       wide character string.  */
    if (mbstowcs(wcs, argv[2], mbslen + 1) == (size_t) -1) {
        perror(&quot;mbstowcs&quot;);
        exit(EXIT_FAILURE);
    }
    printf(&quot;Wide character string is: %ls (%zu characters)\n&quot;,
           wcs, mbslen);
    /* Now do some inspection of the classes of the characters in
       the wide character string.  */
    for (wchar_t *wp = wcs; *wp != 0; wp++) {
        printf(&quot;    %lc &quot;, (wint_t) *wp);
        if (!iswalpha(*wp))
            printf(&quot;!&quot;);
        printf(&quot;alpha &quot;);
        if (iswalpha(*wp)) {
            if (iswupper(*wp))
                printf(&quot;upper &quot;);
            if (iswlower(*wp))
                printf(&quot;lower &quot;);
        }
        putchar('\n');
    }
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mblen/">mblen</a></b>(3), <b><a href="/docs/linux/man/3-mbsrtowcs/">mbsrtowcs</a></b>(3), <b><a href="/docs/linux/man/3-mbtowc/">mbtowc</a></b>(3), <b><a href="/docs/linux/man/3-wcstombs/">wcstombs</a></b>(3), <b><a href="/docs/linux/man/3-wctomb/">wctomb</a></b>(3)</p>
