---
title: "i3-sensible-terminal(1)"
name: "i3-sensible-terminal"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i3-sensible-terminal/"
description: "i3-sensible-terminal – launches $TERMINAL with fallbacks"
---

<p>i3-sensible-terminal – launches $TERMINAL with fallbacks</p> <h2>SYNOPSIS</h2>
<pre><code>i3-sensible-terminal [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>i3-sensible-terminal is invoked in the i3 default config to start a terminal. This wrapper script is necessary since there is no distribution-independent terminal launcher (but for example Debian has x-terminal-emulator). Distribution packagers are responsible for shipping this script in a way which is appropriate for the distribution.</p>
<p>It tries to start one of the following (in that order):</p>

<p>•$TERMINAL (this is a non-standard variable)</p>

<p>•x-terminal-emulator (only present on Debian and derivatives)</p>

<p>•mate-terminal</p>

<p>•gnome-terminal</p>

<p>•terminator</p>

<p>•xfce4-terminal</p>

<p>•urxvt</p>

<p>•rxvt</p>

<p>•termit</p>

<p>•Eterm</p>

<p>•aterm</p>

<p>•uxterm</p>

<p>•xterm</p>

<p>•roxterm</p>

<p>•termite</p>

<p>•lxterminal</p>

<p>•terminology</p>

<p>•st</p>

<p>•qterminal</p>

<p>•lilyterm</p>

<p>•tilix</p>

<p>•terminix</p>

<p>•konsole</p>

<p>•kitty</p>

<p>•guake</p>

<p>•tilda</p>

<p>•alacritty</p>

<p>•hyper</p>
<p>Please don’t complain about the order: If the user has any preference, they will have $TERMINAL set or modified their i3 configuration file.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-i3/">i3</a>(1)</p> <h2>AUTHOR</h2>
<p>Michael Stapelberg and contributors</p>
