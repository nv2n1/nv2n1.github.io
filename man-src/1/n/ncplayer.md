---
title: "ncplayer(1)"
name: "ncplayer"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncplayer/"
description: "ncplayer – Render images and video to a terminal"
---

<p>ncplayer – Render images and video to a terminal</p> <h2>SYNOPSIS</h2>
<pre><code>ncplayer [-h] [-V] [-q] [-d delaymult] [-l loglevel] [-b blitter] [-s scalemode] [-k] [-L] [-t seconds] [-n] [-a color] files</code></pre><h2>DESCRIPTION</h2>
<p><b>ncplayer</b> uses a multimedia-enabled Notcurses to render images and videos to a terminal. By default, <b>stretch</b>-type scaling is used to fill the rendering area, and the highest-quality blitter available is employed.</p> <h2>OPTIONS</h2>
<p><b>-d</b> <b></b><b><i>delaymult</i></b><b></b>: Apply a non-negative rational multiplier to the delayscale. Only applies to multiframe media such as video and animated images. Not supported with <b>-k</b>.</p>
<p><b>-t</b> <b></b><b><i>seconds</i></b><b></b>: Delay <b>seconds</b> after each file. If this option is used, the &quot;press any key to continue&quot; prompt will not be displayed. <b>seconds</b> may be any non-negative number.</p>
<p><b>-l</b> <b></b><b><i>loglevel</i></b><b></b>: Log between everything (loglevel 7) and nothing (loglevel 0) to stderr.</p>
<p><b>-s</b> <b></b><b><i>scalemode</i></b><b></b>: Scaling mode, one of <b>none</b>, <b>hires</b>, <b>scale</b>, <b>scalehi</b>, or <b>stretch</b>.</p>
<p><b>-b</b> <b></b><b><i>blitter</i></b><b></b>: Blitter, one of <b>ascii</b>, <b>half</b>, <b>quad</b>, <b>sex</b>, <b>oct</b>, <b>braille</b>, or <b>pixel</b>.</p>
<p><b>-m margins</b>: Define rendering margins (see below).</p>
<p><b>-L</b>: Loop frames until a key is pressed. Not supported with <b>-k</b>.</p>
<p><b>-k</b>: Use direct mode (see <b>notcurses_direct(3)</b>). This will have the effect of leaving the output on-screen after program exit, and generating it inline (rather than clearing the screen and placing it at the top). Not supported with <b>-L</b> or <b>-d</b>.</p>
<p><b>-q</b>: Print neither frame/timing information along the top of the screen, nor the output summary on exit.</p>
<p><b>-a</b>: Treat <b></b><b><i>color</i></b><b></b> as if it were transparent.</p>
<p><b>-n</b>: Use non-interpolative scaling. The result is usually less pleasing to the eye, but it doesn't introduce new colors.</p>
<p><b>-V</b>: Print the program name and version, and exit with success.</p>
<p><b>-h</b>: Print help information, and exit with success.</p>
<p>files: Select which files to render, and what order to render them in.</p>
<p>Default margins are all 0 and default scaling is <b>stretch</b>. The full rendering area will thus be used. Using <b>-m</b>, margins can be supplied. Provide a single number to set all four margins to the same value, or four comma-delimited values for the top, right, bottom, and left margins respectively. Top, right, and bottom margins are ignored when <b>-k</b> is used. Negative margins are illegal.</p>
<p>Scaling mode <b>stretch</b> resizes the object to match the target rendering area exactly. Unless a blitter is specified with <b>-b</b>, <b>stretch</b> will use the highest-resolution blitter available. <b>scale</b> resizes the object so that the longer edge of the rendering area is matched exactly, and the other edge is changed to maintain aspect ratio. <b>none</b> uses the original image size. Both <b>scale</b> and <b>none</b> aim for a 1:1 aspect ratio, and will thus prefer <b>half</b> to <b>quad</b>, <b>sex</b>, <b>oct</b>, or <b>braille</b>. <b>scalehi</b> and <b>hires</b> use the highest-resolution blitter available.</p>
<p>Blitters can be selected at runtime by pressing '0' through '6'. <b>NCBLIT_DEFAULT</b> corresponds to '0'. The various blitters are described in <b>notcurses_visual(3)</b>. If a blitter cannot be used in the current environment, the current blitter will be retained.</p>
<p>Multiframe media can be paused with space. Press space (or any other valid control) to resume.</p> <h2>NOTES</h2>
<p>If you're looking for a fast, inline image viewer for the shell, try using <b>ncplayer -k -t0 -q</b>.</p>
<p>Optimal display requires a terminal advertising the <b>rgb</b> <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) capability, or that the environment variable <b>COLORTERM</b> is defined to <b>24bit</b> (and that the terminal honors this variable), along with a fixed-width font with good coverage of the Unicode Block Drawing Characters.</p> <h2>BUGS</h2>
<p>Direct mode is kinda fundamentally suboptimal for multiframe media, and is not yet supported with <b>-L</b> nor <b>-d</b>. Top, right, and bottom margins are ignored without warning when using direct mode.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_direct(3)</b>, <b>notcurses_visual(3)</b>, <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b>, <b><a href="/docs/linux/man/7-unicode/">unicode</a>(7)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
