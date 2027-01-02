---
title: "notcurses_output(3)"
name: "notcurses_output"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_output/"
description: "notcurses_output – output to ncplanes"
---

<p>notcurses_output – output to ncplanes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;
static inline int ncplane_putc(struct ncplane* n, const nccell* c);
int ncplane_putc_yx(struct ncplane* n, int y, int x, const nccell* c);
static inline int ncplane_putchar(struct ncplane* n, char c);
static inline int ncplane_putchar_yx(struct ncplane* n, int y, int x, char c);
int ncplane_putchar_stained(struct ncplane* n, char c);
static inline int ncplane_putwc(struct ncplane* n, wchar_t w);
int ncplane_putwc_yx(struct ncplane* n, int y, int x, wchar_t w);
static inline int ncplane_putwc_stained(struct ncplane* n, wchar_t w);
static inline int ncplane_putegc(struct ncplane* n, const char* gclust, int* sbytes);
int ncplane_putegc_yx(struct ncplane* n, int y, int x, const char* gclust, int* sbytes);
int ncplane_putegc_stained(struct ncplane* n, const char* gclust, int* sbytes);
static inline int ncplane_putwegc(struct ncplane* n, const wchar_t* gclust, int* sbytes);
static inline int ncplane_putwegc_yx(struct ncplane* n, int y, int x, const wchar_t* gclust, int* sbytes);
int ncplane_putwegc_stained(struct ncplane* n, const wchar_t* gclust, int* sbytes);
int ncplane_putstr_yx(struct ncplane* n, int y, int x, const char* gclustarr);
static inline int ncplane_putstr(struct ncplane* n, const char* gclustarr);
int ncplane_putstr_aligned(struct ncplane* n, int y, ncalign_e align, const char* s);
int ncplane_putstr_stained(struct ncplane* n, const char* s);
static inline int ncplane_putwstr(struct ncplane* n, const wchar_t* gclustarr);
int ncplane_putwstr_yx(struct ncplane* n, int y, int x, const wchar_t* gclustarr);
static inline int ncplane_putwstr_aligned(struct ncplane* n, int y, ncalign_e align, const wchar_t* gclustarr);
int ncplane_putwstr_stained(struct ncplane* n, const wchar_t* gclustarr);
static inline int ncplane_putnstr(struct ncplane* n, size_t s, const char* gclustarr);
int ncplane_putnstr_yx(struct ncplane* n, int y, int x, size_t s, const char* gclusters);
int ncplane_putnstr_aligned(struct ncplane* n, int y, ncalign_e align, size_t s, const char* s);
int ncplane_vprintf_aligned(struct ncplane* n, int y, ncalign_e align, const char* format, va_list ap);
int ncplane_vprintf_yx(struct ncplane* n, int y, int x, const char* format, va_list ap);
static inline int ncplane_vprintf(struct ncplane* n, const char* format, va_list ap);
static inline int ncplane_printf(struct ncplane* n, const char* format, ...);
static inline int ncplane_printf_yx(struct ncplane* n, int y, int x, const char* format, ...);
static inline int ncplane_printf_aligned(struct ncplane* n, int y, ncalign_e align, const char* format, ...);
int ncplane_cursor_move_yx(struct ncplane* n, int y, int x);
int ncplane_puttext(struct ncplane* n, int y, ncalign_e align, const char* text, size_t* bytes);</code></pre><h2>DESCRIPTION</h2>
<p>These functions write EGCs (Extended Grapheme Clusters) to the specified <b>struct ncplane</b>s. The following inputs are supported:</p>
<dl> 
<dt>•</dt> 
<dd><b>ncplane_putc()</b>: writes a single <b>nccell</b> (see <b>notcurses_cell(3)</b>)</dd> 
<dt>•</dt> 
<dd><b>ncplane_putchar()</b>: writes a single 7-bit ASCII character</dd> 
<dt>•</dt> 
<dd><b>ncplane_putwc()</b>: writes a single <b>wchar_t</b> (following UTF-8 conversion)</dd> 
<dt>•</dt> 
<dd><b>ncplane_putwegc()</b>: writes a single EGC from an array of <b>wchar_t</b></dd> 
<dt>•</dt> 
<dd><b>ncplane_putegc()</b>: writes a single EGC from an array of UTF-8</dd> 
<dt>•</dt> 
<dd><b>ncplane_putstr()</b>: writes a set of EGCs from an array of UTF-8</dd> 
<dt>•</dt> 
<dd><b>ncplane_putwstr()</b>: writes a set of EGCs from an array of <b>wchar_t</b></dd> 
<dt>•</dt> 
<dd><b>ncplane_vprintf()</b>: formatted output using <b>va_list</b></dd> 
<dt>•</dt> 
<dd><b>ncplane_printf()</b>: formatted output using variadic arguments</dd> 
<dt>•</dt> 
<dd><b>ncplane_puttext()</b>: multi-line, line-broken, aligned text</dd>
</dl>
<p>All of these use the <b>ncplane</b>'s active styling, save <b>notcurses_putc()</b>, which uses the <b>nccell</b>'s styling. Functions accepting a single EGC expect a series of <b>wchar_t</b> terminated by <b>L'\0'</b> or a series of UTF-8 <b>char</b> terminated by <b>'\0'</b>. The EGC must be well-formed, and must not contain any cluster breaks. For more information, consult <a href="https://unicode.org/reports/tr29/">Unicode® Standard Annex #29</a>. Functions accepting a set of EGCs must consist of a series of well-formed EGCs, broken by cluster breaks, terminated by the appropriate NUL terminator.</p>
<p>Control characters are rejected, aside from two exceptions: a horizontal tab (<b>'\t'</b>, 0x09), and a newline (<b>'\n'</b>, 0x0a) <i>when the output plane is in</i> <i>scrolling mode</i>. A newline outside of scrolling mode will be rejected. A tab will advance to the next tab stop, filling the space between with spaces. Tab stops are separated by eight columns, and the first character of each line is a tab stop.</p>
<p>These functions output to the <b>ncplane</b>'s current cursor location. Aside from <b>ncplane_puttext()</b>, they <i>do not</i> move to the next line upon reaching the right extreme of the containing plane. If the entirety of the content cannot be output, they will output as much as possible.</p>
<p>Each of these base functions has two additional forms:</p>
<dl> 
<dt>•</dt> 
<dd><b>ncplane_putc_aligned()</b>, etc.: accepts a row and an alignment type</dd> 
<dt>•</dt> 
<dd><b>ncplane_putc_yx()</b>, etc.: accepts a row and column</dd>
</dl>
<p>If a positional parameter is -1, no movement will be made along that axis. Passing <b>-1, -1</b> to e.g. <b>ncplane_putc_yx()</b> is equivalent to calling the base form. These functions are implemented by moving the cursor, and then performing the output. The two steps are <i>atomic</i> on success (it is not possible for another caller to move the cursor between when it is positioned, and when output begins), and thus these functions ought generally be preferred to an explicit <b>ncplane_cursor_move_yx()</b>.</p>
<p>Upon successful return, the cursor will follow the last cell output.</p> <h2>RETURN VALUES</h2>
<p><b>ncplane_cursor_move_yx()</b> returns -1 on error (invalid coordinate), or 0 on success.</p>
<p>For output functions, a negative return indicates an error with the inputs. Otherwise, the number of <i>screen columns</i> output is returned. It is entirely possible to get a short return, if there was insufficient room to output all EGCs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fprintf/">fprintf</a>(3)</b> <b>notcurses(3)</b>, <b>notcurses_cell(3)</b>, <b>notcurses_plane(3)</b>, <b><a href="/docs/linux/man/3-stdarg/">stdarg</a>(3)</b>, <b><a href="/docs/linux/man/7-ascii/">ascii</a>(7)</b>, <b><a href="/docs/linux/man/7-unicode/">unicode</a>(7)</b>, <b><a href="/docs/linux/man/7-utf-8/">utf-8</a>(7)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
