---
title: "gnubg(6)"
name: "gnubg"
section: "6"
letter: "g"
url: "/docs/linux/man/6-gnubg/"
description: "gnubg – GNU Backgammon program"
---

<p>gnubg – GNU Backgammon program</p> <h2>SYNOPSIS</h2>
<pre><code>gnubg -bcdlpqrStvw [file.sgf]</code></pre><h2>DESCRIPTIONS</h2>
<p>GNU Backgammon <b>gnubg </b>(6) plays and analyses backgammon games and matches. It is able to play and analyse both money games and tournament matches, evaluate and roll out positions, and more.</p> <h2>OPTIONS</h2>
<p><b>-b, --no-bearoff</b> Do not use bearoff database</p>
<p><b>-c, --commands=FILE</b> Evaluate commands in FILE and exit</p>
<p><b>-d, --debug</b> Turn on debug</p>
<p><b>-l, --lang=LANG</b> Set language to LANG</p>
<p><b>-p, --python=FILE</b> Start in Python mode or evaluate code in FILE and exit</p>
<p><b>-q, --quiet</b> Disable sound effects</p>
<p><b>-r, --no-rc</b> Do not read .gnubgrc and .gnubgautorc commands</p>
<p><b>-S, --splash</b> Show GTK splash screen</p>
<p><b>-t, --tty</b> Start on tty instead of using window system</p>
<p><b>-v, --version</b> Show version information and exit</p>
<p><b>-w, --window-system-only</b> Ignore tty input when using window system</p>
<p><b>-D, --datadir</b> Specify location of general data</p>
<p><b>-P, --pkgdatadir</b> Specify location of program specific data</p>
<p><b>-O, --docdir</b> Specify location of program documentation</p>
<p><b>-s, --prefsdir</b> Specify location of user's preferences directory</p> <h2>FILES</h2>
<p><i>~/.gnubg/gnubgautorc</i>, <i>~/.gnubg/gnubg.db</i>, <i>~/.gnubg/gnubg.gtkrc</i></p> <h2>AUTHORS</h2>
<p>Joseph Heled, Øystein Johansen, Jørn Thyssen, and Gary Wong, with the assistance of many others. Bug reports go to &lt;bug-gnubg@gnu.org&gt;.</p>
<p>Manual written by Christian Anthon</p>
