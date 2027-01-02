---
title: "ncls(1)"
name: "ncls"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncls/"
description: "ncls – List paths with rendering of multimedia"
---

<p>ncls – List paths with rendering of multimedia</p> <h2>SYNOPSIS</h2>
<pre><code>ncls [-h|--help] [-V|--version] [-d] [-l] [-L] [-R] [-a|--align type] [-b|--blitter blitter] [-s|--scale scale] [ paths ]</code></pre><h2>DESCRIPTION</h2>
<p><b>ncls</b> uses a multimedia-enabled Notcurses to list paths, similarly to the <b><a href="/docs/linux/man/1-ls/">ls</a>(1)</b> command, rendering images and videos to a terminal.</p> <h2>OPTIONS</h2>
<p><b>-d</b>: list directories themselves, not their contents.</p>
<p><b>-l</b>: use a long listing format.</p>
<p><b>-L</b>: dereference symbolic links</p>
<p><b>-R</b>: list subdirectories recursively.</p>
<p><b>-V</b>|<b>--version</b>: Print version information, and exit with success.</p>
<p><b>-h</b>|<b>--help</b>: Print help information, and exit with success.</p>
<p><b>-a</b>|<b>--align</b> <b></b><b><i>type</i></b><b></b>: Align images on <b>left</b>, <b>center</b>, or <b>right</b>.</p>
<p><b>-b</b>|<b>--blitter</b> <b></b><b><i>blitter</i></b><b></b>: Blitter, one of <b>ascii</b>, <b>half</b>, <b>quad</b>, <b>sex</b>, <b>braille</b>, or <b>pixel</b>. The default is <b>pixel</b>. If the chosen blitter is unavailable, <b>ncls</b> will degrade (see <b>notcurses_visual(3)</b>).</p>
<p><b>-s</b>|<b>--scale</b> <b></b><b><i>scalemode</i></b><b></b>: Scaling mode, one of <b>none</b>, <b>hires</b>, <b>scale</b>, <b>scalehi</b>, or <b>stretch</b>.</p>
<p>paths: Run on the specified paths. If none are supplied, run on the current directory.</p>
<p>If no scaling is specified, <b>hires</b> will be used with the <b>pixel</b> blitter, and <b>scalehi</b> will be used otherwise.</p> <h2>NOTES</h2>
<p>Optimal display requires a terminal advertising the <b>rgb</b> <a href="/docs/linux/man/5-terminfo/">terminfo</a>(5) capability, or that the environment variable <b>COLORTERM</b> is defined to <b>24bit</b> (and that the terminal honors this variable), along with a fixed-width font with good coverage of the Unicode Block Drawing Characters.</p> <h2>SEE ALSO</h2>
<p><b>notcurses(3)</b>, <b>notcurses_visual(3)</b>, <b><a href="/docs/linux/man/5-terminfo/">terminfo</a>(5)</b>, <b><a href="/docs/linux/man/7-unicode/">unicode</a>(7)</b></p> <h2>AUTHORS</h2>
<p>nick black <a href="mailto:nickblack@linux.com">nickblack@linux.com</a>.</p>
