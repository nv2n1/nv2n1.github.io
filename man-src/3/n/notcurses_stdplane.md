---
title: "notcurses_stdplane(3)"
name: "notcurses_stdplane"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_stdplane/"
description: "notcurses_stdplane – acquire the standard ncplane"
---

<p>notcurses_stdplane – acquire the standard ncplane</p> <h3>SYNOPSIS</h3>
<p><b>#include &lt;notcurses/notcurses.h&gt;</b></p>
<p><b>struct ncplane* notcurses_stdplane(struct notcurses*</b> <b></b><i>nc</i><b>);</b></p>
<p><b>const struct ncplane* notcurses_stdplane_const(const struct</b> <b>notcurses* </b><i>nc</i><b>);</b></p>
<p><b>static inline struct ncplane* notcurses_stddim_yx(struct notcurses*</b> <b></b><i>nc</i><b>, unsigned* restrict </b><i>y</i><b>,</b> <b>unsigned* restrict </b><i>x</i><b>);</b></p>
<p><b>static inline const struct ncplane* notcurses_stddim_yx_const(const</b> <b>struct notcurses* </b><i>nc</i><b>, unsigned* restrict</b> <b></b><i>y</i><b>, unsigned* restrict </b><i>x</i><b>);</b></p>
<p><b>int notcurses_enter_alternate_screen(struct notcurses*</b> <b></b><i>nc</i><b>);</b></p>
<p><b>int notcurses_leave_alternate_screen(struct notcurses*</b> <b></b><i>nc</i><b>);</b></p> <h2>DESCRIPTION</h2>
<p><b>notcurses_stdplane</b> returns a handle to the standard ncplane for the context <b>nc</b>. The standard plane always exists, and is always the same size as the screen. It is an error to call <b>ncplane_destroy(3)</b>, <b>ncplane_resize(3)</b>, or <b>ncplane_move(3)</b> on the standard plane, but it can be freely moved along the z-axis.</p>
<p>The standard plane's virtual cursor is initialized to its uppermost, leftmost cell unless <b>NCOPTION_PRESERVE_CURSOR</b> is provided (see <b>notcurses_init(3)</b>), in which case it is placed wherever the terminal's real cursor was at startup.</p>
<p><b>notcurses_stddim_yx</b> provides the same function, but also writes the dimensions of the standard plane (and thus the real drawable area) into any non-<b>NULL</b> parameters among <b>y</b> and <b>x</b>.</p>
<p><b>notcurses_stdplane_const</b> allows a <b>const notcurses</b> to be safely used.</p>
<p>A resize event does not invalidate these references. They can be used until <b>notcurses_stop(3)</b> is called on the associated <b>nc</b>.</p>
<p><b>notcurses_enter_alternate_screen</b> and <b>notcurses_leave_alternate_screen</b> only have meaning if the terminal implements the &quot;alternate screen&quot; via the <b>smcup</b> and <b>rmcup</b> <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b> capabilities (see the discussion of <b>NCOPTION_NO_ALTERNATE_SCREEN</b> in <b>notcurses_init(3)</b>). If not currently using the alternate screen, and assuming it is supported, <b>notcurses_enter_alternate_screen</b> will switch to the alternate screen. This redraws the contents, repositions the cursor, and usually makes scrollback unavailable. The standard plane will have scrolling disabled upon a move to the alternate plane.</p> <h2>RETURN VALUES</h2>
<p><b>notcurses_enter_alternate_screen</b> will return -1 if the alternate screen is unavailable. Both it and <b>notcurses_leave_alternate_screen</b> will return -1 on an I/O failure.</p>
<p>Other functions cannot fail when provided a valid <b>struct</b> <b>notcurses</b>. They will always return a valid pointer to the standard plane.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_init(3)</b>, <b>notcurses_plane(3)</b>, <b>notcurses_stop(3)</b>, <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
