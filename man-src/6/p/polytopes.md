---
title: "polytopes(6)"
name: "polytopes"
section: "6"
letter: "p"
url: "/docs/linux/man/6-polytopes/"
description: "polytopes – Draws one of the six regular 4d polytopes rotating in 4d."
---

<p>polytopes – Draws one of the six regular 4d polytopes rotating in 4d.</p> <h2>SYNOPSIS</h2>
<pre><code>polytopes [--display host:display.screen] [--install] [--visual visual] [--window] [--root] [--window-id number] [--delay usecs] [--fps] [-5-cell] [-8-cell] [-16-cell] [-24-cell] [-120-cell] [-600-cell] [--wireframe] [--surface] [--transparent] [--single-color] [--depth-colors] [--perspective-3d] [--orthographic-3d] [--perspective-4d] [--orthographic-4d] [--speed-wx float] [--speed-wy float] [--speed-wz float] [--speed-xy float] [--speed-xz float] [--speed-yz float]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>polytopes</i> program shows one of the six regular 4d polytopes (5-cell, 8-cell, 16-cell, 24-cell, 120-cell, or 600-cell) rotating in 4d. The program projects the 4d polytope to 3d using either a perspective or an orthographic projection. The projected 3d polytope can then be projected to the screen either perspectively or orthographically. There are three display modes for the polytope: mesh (wireframe), solid, or transparent. Furthermore, the colors with which the polytope is drawn can be set to either single color or to a coloring according to the 4d &quot;depth&quot; (the w coordinate) of the polytope in its unrotated position. In the first case, the polytope is drawn in red. This coloring combined with transparency gives a nice visual effect of the structure of the polytope. The second mode draws the polytope with a fully saturated color wheel in which the edges or faces are colored according to their average 4d &quot;depth&quot;. This mode is best combined with the wireframe mode, where it allows you to see how different parts of the polytope are moved to the &quot;inside&quot; of the projected polytope in 3d. Of course, in 4d the cells, faces, and edges of the polytope all have the same distance from the center of the polytope. Only the projection creates the appearance that some of the cells lie &quot;inside&quot; the figure in 3d.</p> <h2>OPTIONS</h2>
<p><i>polytopes</i> accepts the following options:</p>
<dl> 
<dt><b>--window</b></dt> 
<dd>Draw on a newly-created window. This is the default.</dd> 
<dt><b>--root</b></dt> 
<dd>Draw on the root window.</dd> 
<dt><b>--window-id <i>number</i></b></dt> 
<dd>Draw on the specified window.</dd> 
<dt><b>--install</b></dt> 
<dd>Install a private colormap for the window.</dd> 
<dt><b>--visual <i>visual</i></b></dt> 
<dd>Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.</dd> 
<dt><b>--delay <i>microseconds</i></b></dt> 
<dd>How much of a delay should be introduced between steps of the animation. Default 25000, or 1/40th second.</dd>
</dl>
<p>The following six options are mutually exclusive. They determine which polytope is displayed.</p>
<dl> 
<dt><b>-5-cell</b></dt> 
<dd>Display the 5-cell. The 5-cell is the 4d analogon of a regular tetrahedron in 3d. It has 5 regular tetrahedra as its cells, 10 equilateral triangles as faces, 10 edges, and 5 vertices.</dd> 
<dt><b>-8-cell</b></dt> 
<dd>Display the 8-cell (a.k.a. hypercube or tessaract). The 8-cell is the 4d analogon of a cube in 3d. It has 8 cubes as its cells, 24 squares as faces, 32 edges, and 16 vertices.</dd> 
<dt><b>-16-cell</b></dt> 
<dd>Display the 16-cell. The 16-cell is the 4d analogon of an octahedron in 3d. It has 16 regular tetrahedra as its cells, 32 equilateral triangles as faces, 24 edges, and 8 vertices.</dd> 
<dt><b>-24-cell</b></dt> 
<dd>Display the 24-cell. The 24-cell has no 3d analogon. It has 24 regular octahedra as its cells, 96 equilateral triangles as faces, 96 edges, and 24 vertices.</dd> 
<dt><b>-120-cell</b></dt> 
<dd>Display the 120-cell. The 120-cell has no 3d analogon. It has 120 regular dodecahedra as its cells, 720 regular pentagons as faces, 1200 edges, and 600 vertices.</dd> 
<dt><b>-600-cell</b></dt> 
<dd>Display the 600-cell. The 600-cell has no 3d analogon. It has 600 regular tetrahedra as its cells, 1200 equilateral triangles as faces, 720 edges, and 120 vertices.</dd>
</dl>
<p>The following three options are mutually exclusive. They determine how the polytope is displayed.</p>
<dl> 
<dt><b>--wireframe</b></dt> 
<dd>Display the polytope as a wireframe mesh.</dd> 
<dt><b>--surface</b></dt> 
<dd>Display the polytope as a solid object.</dd> 
<dt><b>--transparent</b></dt> 
<dd>Display the polytope as a transparent object (default).</dd>
</dl>
<p>The following two options are mutually exclusive. They determine how to color the polytope.</p>
<dl> 
<dt><b>--single-color</b></dt> 
<dd>Display the polytope in red.</dd> 
<dt><b>--depth-colors</b></dt> 
<dd>Display the polytope with a fully saturated color wheel in which the edges or faces are colored according to their average 4d &quot;depth&quot;, i.e., the w coordinate of the polytope in its unrotated position (default).</dd>
</dl>
<p>The following two options are mutually exclusive. They determine how the polytope is projected from 3d to 2d (i.e., to the screen).</p>
<dl> 
<dt><b>--perspective-3d</b></dt> 
<dd>Project the polytope from 3d to 2d using a perspective projection (default).</dd> 
<dt><b>--orthographic-3d</b></dt> 
<dd>Project the polytope from 3d to 2d using an orthographic projection.</dd>
</dl>
<p>The following two options are mutually exclusive. They determine how the polytope is projected from 4d to 3d.</p>
<dl> 
<dt><b>--perspective-4d</b></dt> 
<dd>Project the polytope from 4d to 3d using a perspective projection (default).</dd> 
<dt><b>--orthographic-4d</b></dt> 
<dd>Project the polytope from 4d to 3d using an orthographic projection.</dd>
</dl>
<p>The following six options determine the rotation speed of the polytope around the six possible hyperplanes. The rotation speed is measured in degrees per frame. The speeds should be set to relatively small values, e.g., less than 4 in magnitude.</p>
<dl> 
<dt><b>--speed-wx <i>float</i></b></dt> 
<dd>Rotation speed around the wx plane (default: 1.1).</dd> 
<dt><b>--speed-wy <i>float</i></b></dt> 
<dd>Rotation speed around the wy plane (default: 1.3).</dd> 
<dt><b>--speed-wz <i>float</i></b></dt> 
<dd>Rotation speed around the wz plane (default: 1.5).</dd> 
<dt><b>--speed-xy <i>float</i></b></dt> 
<dd>Rotation speed around the xy plane (default: 1.7).</dd> 
<dt><b>--speed-xz <i>float</i></b></dt> 
<dd>Rotation speed around the xz plane (default: 1.9).</dd> 
<dt><b>--speed-yz <i>float</i></b></dt> 
<dd>Rotation speed around the yz plane (default: 2.1).</dd>
</dl> <h2>INTERACTION</h2>
<p>If you run this program in standalone mode you can rotate the polytope by dragging the mouse while pressing the left mouse button. This rotates the polytope in 3D, i.e., around the wx, wy, and wz planes. If you press the shift key while dragging the mouse with the left button pressed the polytope is rotated in 4D, i.e., around the xy, xz, and yz planes. To examine the polytope at your leisure, it is best to set all speeds to 0. Otherwise, the polytope will rotate while the left mouse button is not pressed. <b>--fps</b> Display the current frame rate, CPU load, and polygon count.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2005 by Carsten Steger. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Carsten Steger &lt;carsten@mirsanmir.org&gt;, 28-sep-2005.</p>
