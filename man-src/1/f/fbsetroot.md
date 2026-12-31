---

title: "fbsetroot(1)"
name: "fbsetroot"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fbsetroot/"
description: "fbsetroot – a simple background utility used by the fluxbox(1) window manager, originally written for and by the original blackbox(1) window manager."
---

<p>fbsetroot – a simple background utility used by the <a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1) window manager, originally written for and by the original <a href="/docs/linux/man/1-blackbox/">blackbox</a>(1) window manager.</p> <h2>SYNOPSIS</h2>
<p>fbsetroot [-display display] -solid color</p><p>fbsetroot [-display display] -mod x y -fg color -bg color</p><p>fbsetroot [-display display] -gradient texture -from color -to color</p><p>fbsetroot -help</p><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-fbsetroot/">fbsetroot</a>(1)</b> is a utility that can control the appearance of the root window in three ways: Either give it a solid color, or write a two color modula pattern to it, or render a gradient texture, based on two different colors.</p>
<p>fbsetroot resembles <b><a href="/docs/linux/man/1-xsetroot/">xsetroot</a>(1)</b> in this functionality but it supports multiple-screen displays, and gradient textures the same way as blackbox or fluxbox does. It doesn’t handle cursors etc. fbsetroot was originally part of the Blackbox package and was carried over with the code that became Fluxbox. It was called bsetroot back in those days.</p>
<p>If any errors are encountered, fbsetroot will use either <b><a href="/docs/linux/man/1-gxmessage/">gxmessage</a>(1)</b> or <b><a href="/docs/linux/man/1-xmessage/">xmessage</a>(1)</b> to inform the user of errors.</p> <h2>OPTIONS</h2>
<p>fbsetroot operates in three ways, you must choose one of the first 3 options:</p>
<p><b>-solid</b> <i>color</i></p>
<p>Sets the root window to specified color.</p>
<p><b>-mod</b> <i>x</i> <i>y</i></p>
<p>Creates a modula pattern. You must specify <b>-bg</b> and <b>-fg</b> colors.</p>
<p><b>-gradient</b> <i>texturestring</i></p>
<p>Renders the specified texture string to the root window.</p><p><i>texturestring</i> may be one of:</p>
<p><b>Horizontal / Vertical / Diagonal / Crossdiagonal / Pipecross / Elliptic / Rectangle / Pyramid</b></p><p>Select one of these texture types, they only apply when <b>-gradient</b> is specified. You must also specify both a <b>-from</b> and a <b>-to</b> color.</p> <p><b>-display</b> <i>display</i></p>
<p>Tells fbsetroot to connect to the specified display.</p>
<p><b>-bg, -background</b> <i>color</i></p>
<p>Background color. Needed for <b>-mod</b> patterns.</p>
<p><b>-fg, -foreground</b> <i>color</i></p>
<p>Foreground color. Needed for <b>-mod</b> patterns.</p>
<p><b>-from</b> <i>color</i></p>
<p>Start color for rendering textures. Needed for <b>-gradient</b> patterns.</p>
<p><b>-to</b> <i>color</i></p>
<p>Ending color for rendering textures. Needed for <b>-gradient</b> patterns.</p>
<p><b>-help</b></p>
<p>Prints version info and short help text.</p> <h2>AUTHORS</h2>
<p>This manpage was modified by Curt &quot;Asenchi&quot; Micol &lt;asenchi at asenchi.com&gt; for the Fluxbox window manager.</p>
<p>Further updates for fluxbox-1.1.2 and conversion to asciidoc format by Jim Ramsay &lt;i.am at jimramsay.com&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-fluxbox/">fluxbox</a>(1) <a href="/docs/linux/man/1-fbsetbg/">fbsetbg</a>(1) <a href="/docs/linux/man/1-xsetroot/">xsetroot</a>(1) <a href="/docs/linux/man/1-xmessage/">xmessage</a>(1) <a href="/docs/linux/man/1-gxmessage/">gxmessage</a>(1)</p> <h2>AUTHOR</h2>
<p><b>Jim Ramsay</b> &lt;i.am@jimramsay.com&gt;</p>
<p>Author.</p>
