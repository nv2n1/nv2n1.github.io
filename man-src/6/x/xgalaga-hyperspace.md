---
title: "xgalaga-hyperspace(6)"
name: "xgalaga-hyperspace"
section: "6"
letter: "x"
url: "/docs/linux/man/6-xgalaga-hyperspace/"
description: "xgalaga – X11 version of the famous Galaga game"
---

<p>xgalaga – X11 version of the famous Galaga game</p> <h2>SYNOPSIS</h2>
<p>xgalaga [options]</p><p>xgalaga-hyperspace [options]</p><h2>INSTRUCTIONS</h2>
<p>It's Galaga, you know how to play Galaga, stop bothering me. (Ship follows the mouse, button fires. Auto-fire by holding it down, so no-one accuses me of breaking their mouse!)</p>
<p>The xgalaga-hyperspace version features some new weapons and different gameplay.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-scores</b></dt> 
<dd>Prints out the high score file and exits</dd> 
<dt><b>-display <i>host:dpy</i></b></dt> 
<dd>Set your display</dd> 
<dt><b>-mouse</b></dt> 
<dd>Use mouse control (same as 'm').</dd> 
<dt><b>-keyboard</b></dt> 
<dd>Use keyboard control (same as 'k'). If you have a joystick it can also be used if you select keyboard control.</dd> 
<dt><b>-nosound</b></dt> 
<dd>Turn sound OFF</dd> 
<dt><b>-level <i>lvl</i></b></dt> 
<dd>Choose starting level (&gt;= 1)</dd> 
<dt><b>-window</b></dt> 
<dd>Run in a window, not full screen. Full screen is the default.</dd> 
<dt><b>-winsize <i>widthxheight</i></b></dt> 
<dd>Set window size.</dd> 
<dt><b>-b</b></dt> 
<dd>Turn buffered mode off, use this if it runs too slowly. Will cause flicker, maybe lots, maybe only a little.</dd>
</dl> <h2>KEYBOARD COMMANDS</h2>
<dl> 
<dt>p - pauses</dt> 
 
<dt>q - end this game</dt> 
 
<dt>Q - end xgalaga immediately</dt> 
 
<dt>b - Toggle buffering (flicker vs. speed.)</dt> 
 
<dt>m - Use mouse control. Note that you may switch in mid-game.</dt> 
 
<dt>k - Use keyboard control</dt> 
 
<dt>s - Toggle sound</dt> 
 
<dt>x - use your shields (xgalaga-hyperspace only)</dt> 
 
<dt>alt-enter - Toggle full screen node.</dt> 

</dl> <h2>AUTHORS</h2>
<p>Joe Rumsey, &lt;<i>joe@rumsey.org</i>&gt; (Original author)</p>
<p>Vincent Renardias &lt;<i>vincent@waw.com</i>&gt; (man page)</p>
