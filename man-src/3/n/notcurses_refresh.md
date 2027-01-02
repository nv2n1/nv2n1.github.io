---
title: "notcurses_refresh(3)"
name: "notcurses_refresh"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_refresh/"
description: "notcurses_refresh – redraw an externally-damaged display"
---

<p>notcurses_refresh – redraw an externally-damaged display</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;
int notcurses_refresh(const struct notcurses* nc, unsigned* restrict rows, unsigned* restrict cols);</code></pre><h2>DESCRIPTION</h2>
<p><b>notcurses_refresh</b> clears the screen, homes the cursor, checks the current terminal geometry, and repaints the most recently rendered frame. It can be called concurrently with all other Notcurses functions save <b>notcurses_render</b>. <b>notcurses_refresh</b> ought be called when the screen is externally damaged (as occurs when another program writes to the terminal, or if your program writes to the terminal using standard I/O). It is necessary to use <b>notcurses_refresh</b> in such a case (as opposed to simply calling <b>notcurses_render</b>), since <b>notcurses_render</b> optimizes its output by only writing internally-damaged cells. Notcurses has no way of knowing about external corruption; by tradition, Ctrl+L is bound to <b>notcurses_refresh</b>, and the user is responsible for requesting a hard redraw.</p>
<p>A secondary use of this function is when the program is blocking on input (and perhaps not ready to render), and receives an <b>NCKEY_RESIZE</b> event (see <b>notcurses_input</b>). In this case, <b>notcurses_refresh</b> will acquire the new screen parameters, and repaint what it can. If you're prepared to call <b>notcurses_render</b>, it's better to do that in this case, and thus avoid unnecessary screen redrawing.</p>
<p>If <b>rows</b> and/or <b>cols</b> is not NULL, they receive the new geometry.</p> <h2>NOTES</h2>
<p>If your program <b>is</b> in a render loop (i.e. rendering as quickly as possible, or at least at the refresh rate), there's not much point in erecting the machinery to trigger <b>notcurses_refresh</b> based off <b>NCKEY_RESIZE</b>. The latter is generated based upon receipt of the <b>SIGWINCH</b> signal, which is fundamentally racy with regards to the rest of the program. If your program truly relies on timely invocation of <b>notcurses_refresh</b>, it's a broken program. If you don't rely on it in a causal fashion, then just wait for the upcoming render.</p>
<p>Highest performance in a rendering loop would actually call for disabling Notcurses's <b>SIGWINCH</b> handling in the call to <b>notcurses_init</b>, so that no time is spent handling a signal you're not going to use.</p>
<p>Each time <b>notcurses_refresh</b> is successfully executed, the <b>refreshes</b> stat is incremented by 1.</p> <h2>RETURN VALUES</h2>
<p>Returns 0 on success, and -1 on failure. The causes for failure include system error, programming error, closing of output, or allocation failure. None of these are particularly good things, and the most reasonable response to a <b>notcurses_refresh</b> failure is either to ignore it, or to weep and exit.</p> <h2>SEE ALSO</h2>
<p><b>notcurses_init(3)</b>, <b>notcurses_input(3)</b>, <b>notcurses_render(3)</b>, <b>notcurses_stats(3)</b>, <b><a href="/docs/linux/man/3-termios/">termios</a>(3)</b>, <b><a href="/docs/linux/man/7-signal/">signal</a>(7)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
