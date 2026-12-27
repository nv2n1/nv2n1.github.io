---
title: "_tracecchar_t2(3)"
name: "_tracecchar_t2"
section: "3"
letter: "_"
url: "/docs/linux/man/3-_tracecchar_t2/"
description: "curses_trace, trace, _tracef, _traceattr, _traceattr2, _tracecchar_t, _tracecchar_t2, _tracechar, _tracechtype, _tracechtype2, _nc_tracebits, _tracedump, _tracemouse – curses debugging routines"
---

<p><b>curses_trace</b>, <b>trace</b>, <b>_tracef</b>, <b>_traceattr</b>, <b>_traceattr2</b>, <b>_tracecchar_t</b>, <b>_tracecchar_t2</b>, <b>_tracechar</b>, <b>_tracechtype</b>, <b>_tracechtype2</b>, <b>_nc_tracebits</b>, <b>_tracedump</b>, <b>_tracemouse</b> - <i>curses</i> debugging routines</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
unsigned curses_trace(const unsigned trace-mask);
void _tracef(const char *format, ...);
char *_traceattr(attr_t attr);
char *_traceattr2(int buffer, chtype ch);
char *_tracecchar_t(const cchar_t *string);
char *_tracecchar_t2(int buffer, const cchar_t *string);
char *_tracechar(int c);
char *_tracechtype(chtype ch);
char *_tracechtype2(int buffer, chtype ch);
void _tracedump(const char *label, WINDOW *win);
char *_nc_tracebits(void);
char *_tracemouse(const MEVENT *event);
/* deprecated */
void trace(const unsigned int trace-mask);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>curses trace</i> routines are used for debugging the <i>ncurses</i> libraries, as well as applications which use the <i>ncurses</i> libraries. Some limitations apply:</p>
<dl> 
<dt>•</dt> 
<dd>Aside from <b>curses_trace</b>, the other functions are normally available only with the debugging library e.g., <b>libncurses_g.a</b>.</dd>
<dd>All of the trace functions may be compiled into any model (shared, static, profile) by defining the symbol <b>TRACE</b>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Additionally, the functions which use <b>cchar_t</b> are only available with the wide-character configuration of the libraries.</dd>
</dl> <h3>Functions</h3>
<p>The principal parts of this interface are</p>
<ul> <li><b>curses_trace</b>, which selectively enables different tracing features, and</li> <li><b>_tracef</b>, which writes formatted data to the <i>trace</i> file.</li>
</ul>
<dl> 
 
<dd>The other functions either return a pointer to a string-area (allocated by the corresponding function), or return no value (such as <b>_tracedump</b>, which implements the screen dump for <b>TRACE_UPDATE</b>). The caller should not free these strings, since the allocation is reused on successive calls. To work around the problem of a single string-area per function, some use a buffer-number parameter, telling the library to allocate additional string-areas.</dd>
</dl>
<p>The <b>curses_trace</b> function is always available, whether or not the other trace functions are available:</p>
<dl> 
<dt>•</dt> 
<dd>If tracing is available, calling <b>curses_trace</b> with a nonzero parameter updates the trace mask, and returns the previous trace mask.</dd>
<dd>When the trace mask is nonzero, <i>ncurses</i> creates the file “trace” in the current directory for output. If the file already exists, no tracing is done.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>If tracing is not available, <b>curses_trace</b> returns zero (0).</dd>
</dl> <h3>Trace Parameter</h3>
<p>The trace parameter is formed by logically “or”-ing values from the list of <b>TRACE_</b><i>xxx</i> definitions in <b>&lt;curses.h&gt;</b>. These include:</p>
<dl> 
<dt><b>TRACE_DISABLE</b></dt> 
<dd>turn off tracing by passing a zero parameter.</dd>
<dd>The library flushes the output file, but retains an open file-descriptor to the trace file so that it can resume tracing later if a nonzero parameter is passed to the <b>curses_trace</b> function.</dd></dl>
<dl> 
<dt><b>TRACE_TIMES</b></dt> 
<dd>trace user and system times of updates.</dd> 
<dt><b>TRACE_TPUTS</b></dt> 
<dd>trace <b>tputs</b>(3NCURSES) calls.</dd> 
<dt><b>TRACE_UPDATE</b></dt> 
<dd>trace update actions, old &amp; new screens.</dd> 
<dt><b>TRACE_MOVE</b></dt> 
<dd>trace cursor movement and scrolling.</dd> 
<dt><b>TRACE_CHARPUT</b></dt> 
<dd>trace all character outputs.</dd> 
<dt><b>TRACE_ORDINARY</b></dt> 
<dd>trace all update actions. The old and new screen contents are written to the trace file for each refresh.</dd> 
<dt><b>TRACE_CALLS</b></dt> 
<dd>trace all curses calls. The parameters for each call are traced, as well as return values.</dd> 
<dt><b>TRACE_VIRTPUT</b></dt> 
<dd>trace virtual character puts, i.e., calls to <b>addch</b>.</dd> 
<dt><b>TRACE_IEVENT</b></dt> 
<dd>trace low-level input processing, including timeouts.</dd> 
<dt><b>TRACE_BITS</b></dt> 
<dd>trace state of TTY control bits.</dd> 
<dt><b>TRACE_ICALLS</b></dt> 
<dd>trace internal/nested calls.</dd> 
<dt><b>TRACE_CCALLS</b></dt> 
<dd>trace per-character calls.</dd> 
<dt><b>TRACE_DATABASE</b></dt> 
<dd>trace read/write of terminfo/termcap data.</dd> 
<dt><b>TRACE_ATTRS</b></dt> 
<dd>trace changes to video attributes and colors.</dd> 
<dt><b>TRACE_MAXIMUM</b></dt> 
<dd>maximum trace level, enables all of the separate trace features.</dd>
</dl>
<p>Some tracing features are enabled whenever the <b>curses_trace</b> parameter is nonzero. Some features overlap. The specific names are used as a guideline.</p> <h3>Command-line Utilities</h3>
<p>The command-line utilities such as <b><a href="/docs/linux/man/1-tic/">tic</a></b>(1) provide a verbose option which extends the set of messages written using the <b>curses_trace</b> function. Both of these (<b>-v</b> and <b>curses_trace</b>) use the same variable (<b>_nc_tracing</b>), which determines the messages which are written.</p>
<p>Because the command-line utilities may call initialization functions such as <b>setupterm</b>, <b>tgetent</b> or <b>use_extended_names</b>, some of their debugging output may be directed to the <i>trace</i> file if the <i>NCURSES_TRACE</i> environment variable is set:</p>
<ul> <li>messages produced in the utility are written to the standard error.</li> <li>messages produced by the underlying library are written to <i>trace</i>.</li>
</ul>
<p>If <i>ncurses</i> is built without tracing, none of the latter are produced, and fewer diagnostics are provided by the command-line utilities.</p> <h2>RETURN VALUE</h2>
<p>Routines which return a value are designed to be used as parameters to the <b>_tracef</b> routine.</p> <h2>ENVIRONMENT</h2> <h3>NCURSES_TRACE</h3>
<p>A positive integral value stored in this variable causes the following functions to enable the tracing feature as if <b>curses_trace</b> were called.</p>

<p><b>filter</b>, <b>initscr</b>, <b>new_prescr</b>, <b>newterm</b>, <b>nofilter</b>, <b>restartterm</b>, <b>ripoffline</b>, <b>setupterm</b>, <b>slk_init</b>, <b>tgetent</b>, <b>use_env</b>, <b>use_extended_names</b>, <b>use_tioctl</b></p> <h2>PORTABILITY</h2>
<p>These functions are not part of the X/Open Curses interface. Some other curses implementations are known to have similar features, but they are not compatible with <i>ncurses</i>:</p>
<dl> 
<dt>•</dt> 
<dd>SVr4 provided <b>traceon</b> and <b>traceoff</b>, to control whether debugging information was written to the “trace” file. While the functions were always available, this feature was only enabled if <b>DEBUG</b> was defined when building the library.</dd>
<dd>The SVr4 tracing feature is undocumented.</dd></dl>
<dl> 
<dt>•</dt> 
<dd><i>PDCurses</i> provides <b>traceon</b> and <b>traceoff</b>, which (like SVr4) are always available, and enable tracing to the “trace” file only when a debug-library is built.</dd>
<dd><i>PDCurses</i> has a short description of these functions, with a note that they are not present in X/Open Curses, <i>ncurses</i> or NetBSD. It does not mention SVr4, but the functions' inclusion in a header file section labeled “Quasi-standard” hints at the origin.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>NetBSD does not provide functions for enabling/disabling traces. It uses environment variables <i>CURSES_TRACE_MASK</i> and <i>CURSES_TRACE_FILE</i> to determine what is traced, and where the results are written. This is available only when a debug-library is built.</dd>
<dd>The NetBSD tracing feature is undocumented.</dd></dl>
<p>A few <i>ncurses</i> functions are not provided when symbol versioning is used:</p> <p>_nc_tracebits, _tracedump, _tracemouse</p> <p>The original <b>trace</b> routine was deprecated because it often conflicted with application names.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES)</p>
