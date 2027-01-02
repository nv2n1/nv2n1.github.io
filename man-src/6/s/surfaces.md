---
title: "surfaces(6)"
name: "surfaces"
section: "6"
letter: "s"
url: "/docs/linux/man/6-surfaces/"
description: "surfaces – Draws some interesting 3d parametric surfaces."
---

<p>surfaces – Draws some interesting 3d parametric surfaces.</p> <h2>SYNOPSIS</h2>
<pre><code>surfaces [--display host:display.screen] [--visual visual] [--window] [--root] [--window-id number] [--speed number] [--rand] [--spin] [--wander] [--fps] [--surface surface-name] [--random-surface] [--dini] [--enneper] [--kuen] [--moebius] [--seashell] [--swallowtail] [--bohemian] [--whitney] [--pluecker] [--henneberg] [--catalan] [--corkscrew] [--mode display-mode] [--random-mode] [--points] [--lines] [--line-loops]</code></pre><h2>DESCRIPTION</h2>
<p>This draws one of several three dimensional parametric surfaces.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--delay <i>number</i></b></dt> 
<dd>Per-frame delay, in microseconds. Default: 20000 (0.02 seconds.).</dd> 
<dt><b>--speed <i>number</i></b></dt> 
<dd>Number of frames before changing shape. Default: 1000.</dd> 
<dt><b>--surface random <i>(Shortcut: </i><b>--random-surface</b><i>)</i></b></dt> 
<dd>Display a random surface. This is the default.</dd> 
<dt><b>--surface dini <i>(Shortcut: </i><b>--dini</b><i>)</i></b></dt> 
<dd>Display Dini's surface.</dd> 
<dt><b>--surface enneper <i>(Shortcut: </i><b>--enneper</b><i>)</i></b></dt> 
<dd>Display Enneper's minimal surface.</dd> 
<dt><b>--surface kuen <i>(Shortcut: </i><b>--kuen</b><i>)</i></b></dt> 
<dd>Display the Kuen surface.</dd> 
<dt><b>--surface moebius <i>(Shortcut: </i><b>--moebius</b><i>)</i></b></dt> 
<dd>Display the Moebius strip.</dd> 
<dt><b>--surface seashell <i>(Shortcut: </i><b>--seashell</b><i>)</i></b></dt> 
<dd>Display the seashell surface.</dd> 
<dt><b>--surface swallowtail <i>(Shortcut: </i><b>--swallowtail</b><i>)</i></b></dt> 
<dd>Display the swallowtail catastrophe.</dd> 
<dt><b>--surface bohemian <i>(Shortcut: </i><b>--bohemian</b><i>)</i></b></dt> 
<dd>Display the Bohemian dome.</dd> 
<dt><b>--surface whitney <i>(Shortcut: </i><b>--whitney</b><i>)</i></b></dt> 
<dd>Display the Whitney umbrella.</dd> 
<dt><b>--surface pluecker <i>(Shortcut: </i><b>--pluecker</b><i>)</i></b></dt> 
<dd>Display Pluecker's conoid.</dd> 
<dt><b>--surface henneberg <i>(Shortcut: </i><b>--henneberg</b><i>)</i></b></dt> 
<dd>Display Henneberg's minimal surface.</dd> 
<dt><b>--surface catalan <i>(Shortcut: </i><b>--catalan</b><i>)</i></b></dt> 
<dd>Display Catalan's minimal surface.</dd> 
<dt><b>--surface corkscrew <i>(Shortcut: </i><b>--corkscrew</b><i>)</i></b></dt> 
<dd>Display the corkscrew surface.</dd> 
<dt><b>--mode random <i>(Shortcut: </i><b>--random-mode</b><i>)</i></b></dt> 
<dd>Use random OpenGL primitives to display the surface. This is the default.</dd> 
<dt><b>--mode points <i>(Shortcut: </i><b>--points</b><i>)</i></b></dt> 
<dd>Use OpenGL points to display the surface.</dd> 
<dt><b>--mode lines <i>(Shortcut: </i><b>--lines</b><i>)</i></b></dt> 
<dd>Use OpenGL lines to display the surface.</dd> 
<dt><b>--mode line-loops <i>(Shortcut: </i><b>--line-loops</b><i>)</i></b></dt> 
<dd>Use OpenGL line loops to display the surface.</dd> 
<dt><b>--wander | --no-wander</b></dt> 
<dd>Whether to wander around the screen.</dd> 
<dt><b>--spin | --no-spin</b></dt> 
<dd>Whether to rotate around the center of the figure.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Andrey Mirtchovski, Carsten Steger</p>
