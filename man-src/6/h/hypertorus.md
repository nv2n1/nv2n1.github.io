---
title: "hypertorus(6)"
name: "hypertorus"
section: "6"
letter: "h"
url: "/docs/linux/man/6-hypertorus/"
description: "hypertorus – Draws a hypertorus that rotates in 4d"
---

<p>hypertorus – Draws a hypertorus that rotates in 4d</p> <h2>SYNOPSIS</h2>
<pre><code>hypertorus [--display host:display.screen] [--install] [--visual visual] [--window] [--root] [--window-id number] [--delay usecs] [--fps] [--wireframe] [--surface] [--transparent] [--solid] [--bands] [--spirals-{1,2,4,8,16}] [--onesided] [--twosided] [--colorwheel] [--change-colors] [--perspective-3d] [--orthographic-3d] [--perspective-4d] [--orthographic-4d] [--speed-wx float] [--speed-wy float] [--speed-wz float] [--speed-xy float] [--speed-xz float] [--speed-yz float]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>hypertorus</i> program shows the Clifford torus as it rotates in 4d. The Clifford torus is a torus lies on the &quot;surface&quot; of the hypersphere in 4d. The program projects the 4d torus to 3d using either a perspective or an orthographic projection. Of the two alternatives, the perspective projection looks much more appealing. In orthographic projections the torus degenerates into a doubly covered cylinder for some angles. The projected 3d torus can then be projected to the screen either perspectively or orthographically.</p>
<p>There are three display modes for the torus: mesh (wireframe), solid, or transparent. Furthermore, the appearance of the torus can be as a solid object or as a set of see-through bands or see-through spirals. Finally, the colors with with the torus is drawn can be set to one-sided, two-sided, or to a color wheel. The colors can be static or changing dynamically. In one-sided color mode, the torus is drawn with the same color on the inside and the outside. In two-sided color mode, the torus is drawn with red on the outside and green on the inside if static colors are used. If changing colors are used, dynamically varying complementary colors are used for the two sides. This mode enables you to see that the 3d projection of the torus turns inside-out as it rotates in 4d. The color wheel mode draws the torus with a fully saturated color wheel. If changing colors are used, the colors of the color wheel are varying dynamically. The color wheel mode gives a very nice effect when combined with the see-through bands or see-through spirals mode.</p>
<p>Finally, the rotation speed for each of the six planes around which the torus rotates can be chosen.</p>
<p>This program is inspired by Thomas Banchoff's book &quot;Beyond the Third Dimension: Geometry, Computer Graphics, and Higher Dimensions&quot;, Scientific American Library, 1990.</p> <h2>OPTIONS</h2>
<p><i>hypertorus</i> accepts the following options:</p>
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
<p>The following three options are mutually exclusive. They determine how the torus is displayed.</p>
<dl> 
<dt><b>--wireframe</b></dt> 
<dd>Display the torus as a wireframe mesh.</dd> 
<dt><b>--surface</b></dt> 
<dd>Display the torus as a solid surface (default).</dd> 
<dt><b>--transparent</b></dt> 
<dd>Display the torus as a transparent surface.</dd>
</dl>
<p>The following seven options are mutually exclusive. They determine the appearance of the torus.</p>
<dl> 
<dt><b>--solid</b></dt> 
<dd>Display the torus as a solid object.</dd> 
<dt><b>--bands</b></dt> 
<dd>Display the torus as see-through bands (default).</dd> 
<dt><b>--spirals-1, --spirals-2, --spirals-4, --spirals-8, --spirals-16</b></dt> 
<dd>Display the torus as see-through spirals with the indicated number of spirals.</dd>
</dl>
<p>The following three options are mutually exclusive. They determine how to color the torus.</p>
<dl> 
<dt><b>--onesided</b></dt> 
<dd>Display the torus with a single color.</dd> 
<dt><b>--twosided</b></dt> 
<dd>Display the torus with two colors: one color on the outside and the complementary on the inside. For static colors, the colors are red and green.</dd> 
<dt><b>--colorwheel</b></dt> 
<dd>Display the torus with a fully saturated color wheel (default). If the torus is displayed as see-through bands, each band will be displayed with a different color. Likewise, if the torus is displayed as see-through spirals, each spiral will receive a different color.</dd>
</dl>
<p>The following options determine whether the colors with which the torus is displayed are static or are changing dynamically.</p>
<dl> 
<dt><b>--change-colors</b></dt> 
<dd>Change the colors with which the torus is displayed dynamically.</dd> 
<dt><b>--no-change-colors</b></dt> 
<dd>Use static colors to display the torus (default).</dd>
</dl>
<p>The following two options are mutually exclusive. They determine how the torus is projected from 3d to 2d (i.e., to the screen).</p>
<dl> 
<dt><b>--perspective-3d</b></dt> 
<dd>Project the torus from 3d to 2d using a perspective projection (default).</dd> 
<dt><b>--orthographic-3d</b></dt> 
<dd>Project the torus from 3d to 2d using an orthographic projection.</dd>
</dl>
<p>The following two options are mutually exclusive. They determine how the torus is projected from 4d to 3d.</p>
<dl> 
<dt><b>--perspective-4d</b></dt> 
<dd>Project the torus from 4d to 3d using a perspective projection (default).</dd> 
<dt><b>--orthographic-4d</b></dt> 
<dd>Project the torus from 4d to 3d using an orthographic projection.</dd>
</dl>
<p>The following six options determine the rotation speed of the torus around the six possible hyperplanes. The rotation speed is measured in degrees per frame. The speeds should be set to relatively small values, e.g., less than 4 in magnitude.</p>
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
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd>
</dl> <h2>INTERACTION</h2>
<p>If you run this program in standalone mode you can rotate the hypertorus by dragging the mouse while pressing the left mouse button. This rotates the hypertorus in 3d, i.e., around the wx, wy, and wz planes. If you press the shift key while dragging the mouse with the left button pressed the hypertorus is rotated in 4d, i.e., around the xy, xz, and yz planes. To examine the hypertorus at your leisure, it is best to set all speeds to 0. Otherwise, the hypertorus will rotate while the left mouse button is not pressed.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2020 by Carsten Steger. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Carsten Steger &lt;carsten@mirsanmir.org&gt;, 11-jan-2020.</p>
