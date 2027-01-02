---
title: "notcurses_fade(3)"
name: "notcurses_fade"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_fade/"
description: "notcurses_fade – fade ncplanes in and out"
---

<p>notcurses_fade – fade ncplanes in and out</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><dl> 
 
<dd> <pre>struct ncfadectx;
// Called for each delta performed in a fade on ncp. If anything but 0 is
// returned, the fading operation ceases immediately, and that value is
// propagated out. If provided and not NULL, the faders will not themselves
// call notcurses_render().
typedef int (*fadecb)(struct notcurses* nc, struct ncplane* ncp,
                      const struct timespec*, void* curry);
    </pre> </dd>
</dl><pre><code>bool notcurses_canfade(const struct notcurses* nc);
int ncplane_fadeout(struct ncplane* n, const struct timespec* ts, fadecb fader, void* curry);
int ncplane_fadein(struct ncplane* n, const struct timespec* ts, fadecb fader, void* curry);
int ncplane_pulse(struct ncplane* n, const struct timespec* ts, fadecb fader, void* curry);
struct ncfadectx* ncfadectx_setup(struct ncplane* n);
int ncfadectx_iterations(const struct ncfadectx* nctx);
int ncplane_fadeout_iteration(struct ncplane* n, struct ncfadectx* nctx, int iter, fadecb fader, void* curry);
int ncplane_fadein_iteration(struct ncplane* n, struct ncfadectx* nctx, int iter, fadecb fader, void* curry);
void ncfadectx_free(struct ncfadectx* nctx);</code></pre><h2>DESCRIPTION</h2>
<p><b>ncplane_fadeout</b>, <b>ncplane_fadein</b>, and <b>ncplane_pulse</b> are simple APIs for fading planes in and out. Fades require either RGB support or palette reprogramming support from the terminal (the RGB method is preferred, and will be used whenever possible). The <b>ts</b> parameter specifies the total amount of time for the fade operation. The operation itself is time-adaptive (i.e. if it finds itself falling behind, it will skip iterations; if it is proceeding too quickly, it will sleep).</p>
<p>These are wrappers around the more flexible <b>ncfadectx</b> API. Create an <b>ncfadectx</b> with <b>ncfadectx_setup</b>. The number of possible state changes (iterations) can be accessed with <b>ncfadectx_iterations</b>. A state can be reached with <b>ncplane_fadeout_iteration</b> or <b>ncplane_fadein_iteration</b>. Finally, destroy the <b>ncfadectx</b> with <b>ncfadectx_free</b>.</p> <h2>RETURN VALUES</h2>
<p><b>ncplane_fadeout_iteration</b> and <b>ncplane_fadein_iteration</b> will propagate out any non-zero return value from the callback <b>fader</b>.</p> <h2>BUGS</h2>
<p>Palette reprogramming can affect other contents of the terminal in complex ways. This is not a problem when the RGB method is used.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-clock_nanosleep/">clock_nanosleep</a>(2)</b>, <b>notcurses(3)</b>, <b>notcurses_plane(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
