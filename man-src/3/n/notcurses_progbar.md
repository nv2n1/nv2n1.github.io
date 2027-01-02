---
title: "notcurses_progbar(3)"
name: "notcurses_progbar"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_progbar/"
description: "notcurses_progbar – high level widget for progress bars"
---

<p>notcurses_progbar – high level widget for progress bars</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><dl> 
 
<dd> <pre>struct ncprogbar;
#define NCPROGBAR_OPTION_RETROGRADE        0x0001u // proceed left/down
typedef struct ncprogbar_options {
  uint32_t ulchannel; // upper-left channel. in the context of a progress bar,
  uint32_t urchannel; // &quot;up&quot; is the direction we are progressing towards, and
  uint32_t blchannel; // &quot;bottom&quot; is the direction of origin. for monochromatic
  uint32_t brchannel; // bar, all four channels ought be the same.
  uint64_t flags;
} ncprogbar_options;
    </pre> </dd>
</dl><pre><code>struct ncprogbar* ncprogbar_create(struct ncplane* n, const ncprogbar_options* opts)
struct ncplane* ncprogbar_plane(struct ncprogbar* n)
int ncprogbar_set_progress(struct ncprogbar* n, double p)
double ncprogbar_progress(const struct ncprogbar* n)
void ncprogbar_destroy(struct ncprogbar* n)</code></pre><h2>DESCRIPTION</h2>
<p>These functions draw progress bars in any of four directions. The progress measure is a <b>double</b> between zero and one, inclusive, provided to <b>ncprogbar_set_progress</b>. This will be scaled to the size of the provided ncplane <b></b><b><i>n</i></b><b></b>. The axis of progression is the longer element of the plane's geometry. Horizontal bars proceed to the right by default, and vertical bars proceed up. This can be changed with <b>NCPROGBAR_OPTION_RETROGRADE</b>.</p> <h2>NOTES</h2>
<p><b>ncprogbar_create</b> takes ownership of <b></b><b><i>n</i></b><b></b> in all cases. On failure, <b></b><b><i>n</i></b><b></b> will be destroyed immediately. It is otherwise destroyed by <b>ncprogbar_destroy</b>.</p> <h2>RETURN VALUES</h2>
<p><b>ncprogbar_plane</b> returns the <b>ncplane</b> on which the progress bar is drawn. <b>ncprogbar_progress</b> returns the current progress, a value between zero and one, inclusive. They cannot fail.</p>
<p><b>ncprogbar_set_progress</b> returns -1 if <b></b><b><i>p</i></b><b></b> is less than zero or greater than one, or if there is an internal error redrawing the progress bar. It returns 0 otherwise.</p> <h2>BUGS</h2>
<p>Whether progression is to the left or right by default probably ought be an aspect of the current locale.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_plane(3)</b>, <b>notcurses_visual(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
