---
title: "notcurses_palette(3)"
name: "notcurses_palette"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_palette/"
description: "notcurses_palette – operations on notcurses palettes"
---

<p>notcurses_palette – operations on notcurses palettes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;</code></pre><dl> 
 
<dd> <pre>typedef struct ncpalette {
  // We store the RGB values as a regular ol' channel
  uint32_t chans[NCPALETTESIZE];
} ncpalette;
    </pre> </dd>
</dl><pre><code>bool notcurses_cantruecolor(const struct notcurses* nc);
ncpalette* ncpalette_new(struct notcurses* nc);
int ncpalette_use(struct notcurses* nc, const ncpalette* p);
int ncpalette_set_rgb8(ncpalette* p, int idx, int r, int g, int b);
int ncpalette_set(ncpalette* p, int idx, unsigned rgb);
int ncpalette_get(const ncpalette* p, int idx, uint32_t* palent);
int ncpalette_get_rgb8(const ncpalette* p, int idx, int* restrict r, int* restrict g, int* restrict b);
void ncpalette_free(ncpalette* p);
bool notcurses_canchangecolors(const struct notcurses* nc);</code></pre><h2>DESCRIPTION</h2>
<p>Some terminals only support 256 colors, but allow the full palette to be specified with arbitrary RGB colors. In all cases, it's more performant to use indexed colors, since it's much less data to write to the terminal. If you can limit yourself to 256 colors, that's probably for the best.</p>
<p>In addition, palette-based color allows for very fast color cycling effects, since a single command can affect many cells on the screen.</p> <h2>RETURN VALUES</h2>
<p>Functions returning <b>int</b> return -1 on failure, or 0 on success. Failure is always due to invalid inputs. Functions returning <b>bool</b> are predicates, and return the requested value. Functions returning <b>unsigned</b> forms return the input, modified as requested.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_cell(3)</b>, <b>notcurses_channels(3)</b>, <b>notcurses_output(3)</b>, <b>notcurses_plane(3)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
