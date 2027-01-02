---
title: "notcurses_capabilities(3)"
name: "notcurses_capabilities"
section: "3"
letter: "n"
url: "/docs/linux/man/3-notcurses_capabilities/"
description: "notcurses_capabilities – runtime capability detection"
---

<p>notcurses_capabilities – runtime capability detection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;notcurses/notcurses.h&gt;
const char* notcurses_detected_terminal(const struct notcurses* nc);
unsigned notcurses_supported_styles(const struct notcurses* nc);
unsigned notcurses_palette_size(const struct notcurses* nc);
bool notcurses_cantruecolor(const struct notcurses* nc);
bool notcurses_canfade(const struct notcurses* nc);
bool notcurses_canchangecolor(const struct notcurses* nc);
bool notcurses_canopen_images(const struct notcurses* nc);
bool notcurses_canopen_videos(const struct notcurses* nc);
bool notcurses_canutf8(const struct notcurses* nc);
bool notcurses_canhalfblock(const struct notcurses* nc);
bool notcurses_canquadrant(const struct notcurses* nc);
bool notcurses_cansextant(const struct notcurses* nc);
bool notcurses_canoctant(const struct notcurses* nc);
bool notcurses_canbraille(const struct notcurses* nc);
bool notcurses_canpixel(const struct notcurses* nc);</code></pre><dl> 
 
<dd> <pre>typedef enum {
  NCPIXEL_NONE = 0,
  NCPIXEL_SIXEL,           // sixel
  NCPIXEL_LINUXFB,         // linux framebuffer
  NCPIXEL_ITERM2,          // iTerm2
  NCPIXEL_KITTY_STATIC,    // kitty pre-0.20.0
  NCPIXEL_KITTY_ANIMATED,  // kitty pre-0.22.0
  NCPIXEL_KITTY_SELFREF,   // kitty 0.22.0+, wezterm
} ncpixelimpl_e;
    </pre> </dd>
</dl><pre><code>ncpixelimpl_e notcurses_check_pixel_support(struct notcurses* nc);</code></pre><h2>DESCRIPTION</h2>
<p><b>notcurses_detected_terminal</b> returns a free-form string describing the detected terminal. Terminal detection takes into account any specified terminal database (see <b>notcurses_init(3)</b>), the <b>TERM</b>, <b>TERM_PROGRAM</b>, and <b>TERM_PROGRAM_VERSION</b> environment variables, the response to a <b>XTGETTCAP[TN]</b> Device Control String, the response to Primary, Secondary, and Tertiary Send Device Attributes control sequences, and the phase of the moon. You should not build logic around this response; all relevant properties of the terminal ought be abstracted by Notcurses. This is only made available for diagnostics.</p>
<p><b>notcurses_supported_styles</b> returns a bitmask representing those styles for which the terminal advertises support.</p>
<p><b>notcurses_palette_size</b> returns the size of the terminal's palette, used for palette-indexed color. It will always return at least 1. This is independent of RGB TrueColor support. No terminal is known to support more than 256-indexed color.</p>
<p><b>notcurses_cantruecolor</b> returns <b>true</b> if the terminal advertises support for RGB TrueColor. Note that the RGB APIs of Notcurses can be used even in the absence of terminal RGB support (Notcurses will map the RGB values to the palette).</p>
<p><b>notcurses_canfade</b> returns <b>true</b> if Notcurses has a means by which it can effect fades.</p>
<p><b>notcurses_canchangecolor</b> returns <b>true</b> if the terminal advertises support for changing its palette entries.</p>
<p><b>notcurses_canopen_images</b> returns <b>true</b> if Notcurses was built with multimedia support.</p>
<p><b>notcurses_canopen_video</b> returns <b>true</b> if Notcurses was built with multimedia support capable of decoding videos.</p>
<p><b>notcurses_canutf8</b> returns <b>true</b> if the configured locale uses UTF-8 encoding, and the locale was successfully loaded.</p>
<p><b>notcurses_canoctant</b> returns <b>true</b> if the heuristics suggest that the terminal can properly render Unicode 16 octants. <b>notcurses_cansextant</b> returns <b>true</b> if the heuristics suggest that the terminal can properly render Unicode 13 sextants, and <b>notcurses_canquadrant</b> and <b>notcurses_canhalfblock</b> return <b>true</b> if the heuristics suggest that the terminal can properly render Unicode quadrants and halfblocks, respectively. <b>notcurses_canbraille</b> returns <b>true</b> if Unicode Braille is expected to work on the terminal. None of these functions return <b>true</b> unless UTF-8 encoding is in use.</p>
<p><b>notcurses_check_pixel_support</b> returns a non-zero pixel implementation if bitmap support (via any mechanism) has been detected, and otherwise 0 (<b>NCPIXEL_NONE</b>). <b>notcurses_canpixel</b> folds this down to a boolean.</p> <h2>NOTES</h2>
<p>Some terminals advertise support for TrueColor, but then downsample or otherwise degrade the provided RGB. In this case <b>notcurses_cantruecolor</b> will return <b>true</b>, but the full spectrum will not be available.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_init(3)</b>, <b>notcurses_visual(3)</b>, <b><a href="/docs/linux/man/7-utf8/">utf8</a>(7)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
