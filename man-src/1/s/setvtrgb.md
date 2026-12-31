---

title: "setvtrgb(1)"
name: "setvtrgb"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setvtrgb/"
description: "setvtrgb – customize the console color map"
---

<p>setvtrgb – customize the console color map</p> <h2>SYNOPSIS</h2>
<p>setvtrgb vga</p><p>setvtrgb FILE|-</p><h2>DESCRIPTION</h2>
<p><b>setvtrgb</b> sets the console color map in all virtual terminals according to custom values specified in a file or standard input. With the `vga' parameter, it can also be used to restore the settings built into the kernel.</p>
<p>When invoked with a filename or `-', <b>setvtrgb</b> expects input as follows:</p>
<p> <br/> color0_r,color1_r,...,color15_r <br/> color0_g,color1_g,...,color15_g <br/> color0_b,color1_b,...,color15_b</p>
<p>where colorN_{r,g,b} is the red/green/blue portion of the respective color in decimal notation in the 0..255 range. To pre-seed a file in the correct format, you can use</p>
<p> <br/> cat /sys/module/vt/parameters/default_{red,grn,blu}</p>
<p>The meanings of the color values are defined as follows:</p>
<p> <br/> +--------+--------+---------+ <br/> | Normal | Bright | Color | <br/> +--------+--------+---------+ <br/> | 0 | 8 | Black | <br/> | 1 | 9 | Red | <br/> | 2 | 10 | Green | <br/> | 3 | 11 | Yellow | <br/> | 4 | 12 | Blue | <br/> | 5 | 13 | Magenta | <br/> | 6 | 14 | Cyan | <br/> | 7 | 15 | White | <br/> +---------------------------+</p> <h2>AUTHOR</h2>
<p>setvtrgb is Copyright © 2011 Alexey Gladkov &lt;gladkov.alexey@gmail.com&gt;, with portions by Dustin Kirkland &lt;kirkland@canonical.com&gt; and Seth Forshee &lt;seth.forshee@canonical.com&gt; at Canonical Ltd.</p>
<p>This manual page was written by Michael Schutte &lt;michi@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
