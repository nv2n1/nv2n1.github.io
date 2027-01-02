---
title: "showfigfonts(6)"
name: "showfigfonts"
section: "6"
letter: "s"
url: "/docs/linux/man/6-showfigfonts/"
description: "showfigfonts – prints a list of available figlet fonts"
---

<p>showfigfonts – prints a list of available figlet fonts</p>
 <h2>SYNOPSIS</h2>
<pre><code>showfigfonts [ -d directory ] [ word ]</code></pre><h2>DESCRIPTION</h2>
<p>Prints a list of available figlet fonts, along with a sample of each font. If directory is given, lists fonts in that directory; otherwise uses the default font directory. If word is given, prints that word in each font; otherwise prints the font name.</p>
 <h2>EXAMPLES</h2>
<p>To use <b>showfigfonts</b> with its default settings, simply type</p> <p><b>example% showfigfonts</b></p>
 <p>To print all the fonts in /usr/share/fonts/figlet</p> <p><b>example% showfigfonts -d /usr/share/fonts/figlet</b></p>
 <p>To print the word foo using all available fonts</p> <p><b>example% showfigfonts foo</b></p>
  <h2>AUTHORS</h2>
<p>showfigfonts was written by Glenn Chappell &lt;ggc@uiuc.edu&gt;</p>
<p>This manual page was written by Jonathon Abbott for the Debian Project.</p>
 <h2>SEE ALSO</h2>
<p><b>figlet</b>(6), <b>chkfont</b>(6), <b>figlist</b>(6)</p>
