---
title: "rofi-sensible-terminal(1)"
name: "rofi-sensible-terminal"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rofi-sensible-terminal/"
description: "rofi-sensible-terminal – launches $TERMINAL with fallbacks"
---

<p><b>rofi-sensible-terminal</b> - launches $TERMINAL with fallbacks</p> <h2>SYNOPSIS</h2>
<pre><code>rofi-sensible-terminal [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>rofi-sensible-terminal is invoked in the rofi default config to start a terminal. This wrapper script is necessary since there is no distribution-independent terminal launcher (but for example Debian has x-terminal-emulator). Distribution packagers are responsible for shipping this script in a way which is appropriate for the distribution.</p>
<p>It tries to start one of the following (in that order):</p>
<dl> 
<dt>•</dt> 
<dd><b>$TERMINAL</b> (this is a non-standard variable)</dd> 
<dt>•</dt> 
<dd>x-terminal-emulator</dd> 
<dt>•</dt> 
<dd>urxvt</dd> 
<dt>•</dt> 
<dd>rxvt</dd> 
<dt>•</dt> 
<dd>st</dd> 
<dt>•</dt> 
<dd>terminology</dd> 
<dt>•</dt> 
<dd>qterminal</dd> 
<dt>•</dt> 
<dd>Eterm</dd> 
<dt>•</dt> 
<dd>aterm</dd> 
<dt>•</dt> 
<dd>uxterm</dd> 
<dt>•</dt> 
<dd>xterm</dd> 
<dt>•</dt> 
<dd>roxterm</dd> 
<dt>•</dt> 
<dd>xfce4-terminal.wrapper</dd> 
<dt>•</dt> 
<dd>mate-terminal</dd> 
<dt>•</dt> 
<dd>lxterminal</dd> 
<dt>•</dt> 
<dd>konsole</dd> 
<dt>•</dt> 
<dd>alacritty</dd> 
<dt>•</dt> 
<dd>kitty</dd> 
<dt>•</dt> 
<dd>wezterm</dd> 
<dt>•</dt> 
<dd>foot</dd>
</dl> <h2>SEE ALSO</h2>
<p>rofi(1)</p> <h2>AUTHORS</h2>
<p>Dave Davenport and contributors</p>
<p>Copied script from i3: Michael Stapelberg and contributors</p>
