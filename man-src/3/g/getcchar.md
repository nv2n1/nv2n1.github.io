---
title: "getcchar(3)"
name: "getcchar"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getcchar/"
description: "getcchar, setcchar – convert between a wide-character string and a curses complex character"
---

<p><b>getcchar</b>, <b>setcchar</b> - convert between a wide-character string and a <i>curses</i> complex character</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int getcchar(const cchar_t * wch, wchar_t * wc,
      attr_t * attrs, short * pair, void * opts);
int setcchar(cchar_t * wch, const wchar_t * wc,
      const attr_t attrs, short pair, const void * opts);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>curses</i> complex character data type <i>cchar_t</i> is a structure type comprising a wide-character string, a set of attributes, and a color pair identifier. The <i>cchar_t</i> structure is opaque; do not attempt to access its members directly. The library provides functions to manipulate this type.</p> <h3>getcchar</h3>
<p><b>getcchar</b> destructures a <i>cchar_t</i> into its components.</p>
<p>If <i>wc</i> is not a null pointer, <b>getcchar</b>:</p>
<ul> <li>stores the wide-character string in the <i>curses</i> complex character <i>wch</i> into <i>wc</i>;</li> <li>stores the attributes in <i>attrs</i>; and</li> <li>stores the color pair identifier in <i>pair</i>.</li>
</ul>
<p>If <i>wc</i> is a null pointer, <b>getcchar</b> counts the <i>wchar_t</i> wide characters in <i>wch</i>, returns that value, and leaves <i>attrs</i> and <i>pair</i> unchanged.</p> <h3>setcchar</h3>
<p><b>setcchar</b> constructs a <i>curses</i> complex character <i>wch</i> from the components <i>wc</i>, <i>attrs</i>, and <i>pair</i>. The wide-character string <i>wch</i> must be terminated with a null wide character <b>L'\0'</b> and must contain at most one spacing character, which, if present, must be the first wide character in the string.</p>
<p>Up to <b>CCHARW_MAX </b>- 1 non-spacing characters may follow (see <b>curses_variables</b>(3NCURSES)). <i>ncurses</i> ignores any additional non-spacing characters.</p>
<p>The string may contain a single control character instead. In that case, no non-spacing characters are allowed.</p> <h2>RETURN VALUE</h2>
<p>If <b>getcchar</b> is passed a null pointer as its <i>wc</i> argument, it returns the number of wide characters for a given <i>wch</i> that it would store in <i>wc</i>, counting a trailing null wide character. If <b>getcchar</b> is not passed a null pointer as its <i>wc</i> argument, it returns <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, <b>getcchar</b> returns <b>ERR</b> if either <i>attrs</i> or <i>pair</i> is a null pointer and <i>wc</i> is not.</p>
<p><b>setcchar</b> returns <b>OK</b> on success and <b>ERR</b> on failure.</p>
<p>In <i>ncurses</i>, <b>setcchar</b> returns <b>ERR</b> if</p>
<ul> <li><i>wch</i> is a null pointer,</li> <li><i>wc</i> starts with a (wide) control character and contains any other wide characters, or</li> <li><i>pair</i> has a negative value.</li>
</ul> <h2>NOTES</h2>
<p><i>wch</i> may be a value stored by <b>setcchar</b> or another <i>curses</i> function with a writable <i>cchar_t</i> argument. If <i>wch</i> is constructed by any other means, the library's behavior is unspecified.</p> <h2>EXTENSIONS</h2>
<p>X/Open Curses documents the <i>opts</i> argument as reserved for future use, saying that it must be a null pointer. The <i>ncurses</i> 6 ABI uses it with functions that have a color pair parameter to support extended color pairs.</p>
<ul> <li>In functions that assign colors, such as <b>setcchar</b>, if <i>opts</i> is not a null pointer, <i>ncurses</i> treats it as a pointer to <i>int</i>, and interprets it instead of the <i>short</i> <i>pair</i> parameter as a color pair identifier.</li> <li>In functions that retrieve colors, such as <b>getcchar</b>, if <i>opts</i> is not a null pointer, <i>ncurses</i> treats it as a pointer to <i>int</i>, and stores the retrieved color pair identifier there as well as in the <i>short</i> <i>pair</i> parameter (which may therefore undergo a narrowing conversion).</li>
</ul> <h2>PORTABILITY</h2>
<p>Applications employing <i>ncurses</i> extensions should condition their use on the visibility of the <b>NCURSES_VERSION</b> preprocessor macro.</p>
<p>These functions are described in X/Open Curses Issue 4. It specifies no error conditions for them.</p>
<p>X/Open Curses does not detail the layout of the <i>cchar_t</i> structure, describing only its minimal required contents:</p>
<ul> <li>a spacing wide character (<i>wchar_t</i>),</li> <li>at least five non-spacing wide characters (<i>wchar_t</i>; see below),</li> <li>attributes (at least 15 bits' worth, inferred from the count of specified <i>WA_</i> constants),</li> <li>a color pair identifier (at least 16 bits, inferred from the <i>short</i> type used to encode it).</li>
</ul>
<p>Non-spacing characters are optional, in the sense that zero or more may be stored in a <i>cchar_t</i>. XOpen/Curses specifies a limit:</p> <p>Implementations may limit the number of non-spacing characters that can be associated with a spacing character, provided any limit is at least 5.</p> <p>Then-contemporary Unix implementations adhered to that limit.</p>
<ul> <li>AIX 4 and OSF/1 4 used the same declaration with a single spacing wide character <i>c</i> and an array of 5 non-spacing wide characters <i>z</i>.</li> <li>HP-UX 10 used an opaque structure of 28 bytes, large enough for 6 <i>wchar_t</i> values.</li> <li>Solaris <i>xcurses</i> uses a single array of 6 <i>wchar_t</i> values.</li>
</ul>
<p><i>ncurses</i> defined its <i>cchar_t</i> in 1995 using 5 as the <i>total</i> of spacing and non-spacing characters (<b>CCHARW_MAX</b>). That was probably due to a misreading of the AIX 4 header files, because the X/Open Curses document was not generally available at that time. Later (in 2002), this detail was overlooked when work began to implement the functions using the structure.</p>
<p>In practice, a mere four non-spacing characters may seem adequate. X/Open Curses documents possible applications of non-spacing characters, including their use as ligatures (a feature apparently not supported by any <i>curses</i> implementation). Unicode does not limit the (analogous) number of combining characters in a grapheme cluster; some applications may be affected. <i>ncurses</i> can be compiled with a different <b>CCHARW_MAX</b> value; doing so alters the library's ABI.</p> <h2>HISTORY</h2>
<p>X/Open Curses Issue 4 (1995) initially specified these functions.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>attr</b>(3NCURSES), <b>color</b>(3NCURSES), <b><a href="/docs/linux/man/3-wcwidth/">wcwidth</a></b>(3)</p>
