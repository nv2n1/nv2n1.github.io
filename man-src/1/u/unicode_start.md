---

title: "unicode_start(1)"
name: "unicode_start"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unicode_start/"
description: "unicode_start – put keyboard and console in unicode mode"
---

<p>unicode_start – put keyboard and console in unicode mode</p> <h2>SYNOPSIS</h2>
<pre><code>unicode_start [font [umap]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>unicode_start</b> command will put the keyboard and console into Unicode (UTF-8) mode.</p>
<p>For the keyboard this means that one can attach 16-bit U+xxxx values to keyboard keys using <b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1), and have these appear as UTF-8 input to user programs. Also, that one can type hexadecimal Alt-xxxx using the numeric keypad, and again produce UTF-8.</p>
<p>For the console this means that the kernel expects UTF-8 output from user programs, and displays the output accordingly.</p>
<p>The parameter <i>font</i> is a font that is loaded. It should have a built-in Unicode map, or, if it hasn't, such a map can be given explicitly as second parameter. When no font was specified, the current font is kept.</p> <h2>NOTE</h2>
<p>Unicode mode is a parameter with a value per virtual console. However, usually the font and keymap is common to all consoles.</p> <h2>AUTHORS</h2>
<p>Andries Brouwer &lt;aeb@cwi.nl&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dumpkeys/">dumpkeys</a></b>(1), <b><a href="/docs/linux/man/1-kbd_mode/">kbd_mode</a></b>(1), <b><a href="/docs/linux/man/1-loadkeys/">loadkeys</a></b>(1), <b><a href="/docs/linux/man/1-unicode_stop/">unicode_stop</a></b>(1), <b><a href="/docs/linux/man/7-utf-8/">utf-8</a></b>(7), <b><a href="/docs/linux/man/8-setfont/">setfont</a></b>(8)</p>
