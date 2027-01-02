---
title: "klein(6)"
name: "klein"
section: "6"
letter: "k"
url: "/docs/linux/man/6-klein/"
description: "klein – Draws a 4d Klein bottle."
---

<p>klein – Draws a 4d Klein bottle.</p> <h2>SYNOPSIS</h2>
<pre><code>klein [--display host:display.screen] [--install] [--visual visual] [--window] [--root] [--window-id number] [--delay usecs] [--fps] [--klein-bottle bottle-name] [-figure-8] [-pinched-torus] [-lawson] [--mode display-mode] [--wireframe] [--surface] [--transparent] [--appearance appearance] [--solid] [--bands] [--colors color-scheme] [--onesided] [--twosided] [--rainbow] [--depth] [--change-colors] [--view-mode view-mode] [--walk] [--turn] [--walk-turn] [--orientation-marks] [--projection-3d mode] [--perspective-3d] [--orthographic-3d] [--projection-4d mode] [--perspective-4d] [--orthographic-4d] [--speed-wx float] [--speed-wy float] [--speed-wz float] [--speed-xy float] [--speed-xz float] [--speed-yz float] [--walk-direction float] [--walk-speed float]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>klein</i> program shows three different Klein bottles in 4d: the figure-8 Klein bottle, the pinched torus Klein bottle, or the Lawson Klein bottle. You can walk on the Klein bottle, see it turn in 4d, or walk on it while it turns in 4d. The figure-8 Klein bottle is well known in its 3d form. The 4d form used in this program is an extension of the 3d form to 4d that does not intersect itself in 4d (which can be seen in the depth colors mode when using static colors). The pinched torus Klein bottle also does not intersect itself in 4d (which can be seen in the depth colors mode when using static colors). The Lawson Klein bottle, on the other hand, does intersect itself in 4d. Its primary use is that it has a nice appearance for walking and for turning in 3d.</p>
<p>The Klein bottle is a non-orientable surface. To make this apparent, the two-sided color mode can be used. Alternatively, orientation markers (curling arrows) can be drawn as a texture map on the surface of the Klein bottle. While walking on the Klein bottle, you will notice that the orientation of the curling arrows changes (which it must because the Klein bottle is non-orientable).</p>
<p>The program projects the 4d Klein bottle to 3d using either a perspective or an orthographic projection. Which of the two alternatives looks more appealing depends on the viewing mode and the Klein bottle. For example, the Lawson Klein bottle looks nicest when projected perspectively. The figure-8 Klein bottle, on the other hand, looks nicer while walking when projected orthographically from 4d. For the pinched torus Klein bottle, both projection modes give equally acceptable projections.</p>
<p>The projected Klein bottle can then be projected to the screen either perspectively or orthographically. When using the walking modes, perspective projection to the screen should be used.</p>
<p>There are three display modes for the Klein bottle: mesh (wireframe), solid, or transparent. Furthermore, the appearance of the Klein bottle can be as a solid object or as a set of see-through bands. Finally, the colors with with the Klein bottle is drawn can be set to one-sided, two-sided, rainbow, or depth. In one-sided mode, the Klein bottle is drawn with the same color on both &quot;sides.&quot; In two-sided mode (using static colors), the Klein bottle is drawn with red on one &quot;side&quot; and green on the &quot;other side.&quot; Of course, the Klein bottle only has one side, so the color jumps from red to green along a curve on the surface of the Klein bottle. This mode enables you to see that the Klein bottle is non-orientable. If changing colors are used in two-sided mode, changing complementary colors are used on the respective &quot;sides.&quot; The rainbow color mode (using static colors) draws the Klein bottle with a color wheel of fully saturated rainbow colors. If changing colors are used, the color wheel's colors change dynamically. The rainbow color mode gives a very nice effect when combined with the see-through bands mode or with the orientation markers drawn. The depth color mode draws the Klein bottle with colors that are chosen according to the 4d &quot;depth&quot; of the points. If static colors are used, this mode enables you to see that the figure-8 and pinched torus Klein bottles do not intersect themselves in 4d, while the Lawson Klein bottle does intersect itself.</p>
<p>The rotation speed for each of the six planes around which the Klein bottle rotates can be chosen. For the walk-and-turn mode, only the rotation speeds around the true 4d planes are used (the xy, xz, and yz planes).</p>
<p>Furthermore, in the walking modes the walking direction in the 2d base square of the Klein bottle and the walking speed can be chosen.</p>
<p>This program is somewhat inspired by Thomas Banchoff's book &quot;Beyond the Third Dimension: Geometry, Computer Graphics, and Higher Dimensions&quot;, Scientific American Library, 1990.</p> <h2>OPTIONS</h2>
<p><i>klein</i> accepts the following options:</p>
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
<dd>How much of a delay should be introduced between steps of the animation. Default 10000, or 1/100th second.</dd> 
<dt><b>--fps</b></dt> 
<dd>Display the current frame rate, CPU load, and polygon count.</dd>
</dl>
<p>The following three options are mutually exclusive. They determine which Klein bottle is displayed.</p>
<dl> 
<dt><b>--klein-bottle random</b></dt> 
<dd>Display a random Klein bottle (default).</dd> 
<dt><b>--klein-bottle figure-8 <i>(Shortcut: </i><b>--figure-8</b><i>)</i></b></dt> 
<dd>Display the figure-8 Klein bottle.</dd> 
<dt><b>--klein-bottle pinched-torus <i>(Shortcut: </i><b>--pinched-torus</b><i>)</i></b></dt> 
<dd>Display the pinched torus Klein bottle.</dd> 
<dt><b>--klein-bottle lawson <i>(Shortcut: </i><b>--lawson</b><i>)</i></b></dt> 
<dd>Display the Lawson Klein bottle.</dd>
</dl>
<p>The following four options are mutually exclusive. They determine how the Klein bottle is displayed.</p>
<dl> 
<dt><b>--mode random</b></dt> 
<dd>Display the Klein bottle in a random display mode (default).</dd> 
<dt><b>--mode wireframe <i>(Shortcut: </i><b>--wireframe</b><i>)</i></b></dt> 
<dd>Display the Klein bottle as a wireframe mesh.</dd> 
<dt><b>--mode surface <i>(Shortcut: </i><b>--surface</b><i>)</i></b></dt> 
<dd>Display the Klein bottle as a solid surface.</dd> 
<dt><b>--mode transparent <i>(Shortcut: </i><b>--transparent</b><i>)</i></b></dt> 
<dd>Display the Klein bottle as a transparent surface.</dd>
</dl>
<p>The following three options are mutually exclusive. They determine the appearance of the Klein bottle.</p>
<dl> 
<dt><b>--appearance random</b></dt> 
<dd>Display the Klein bottle with a random appearance (default).</dd> 
<dt><b>--appearance solid <i>(Shortcut: </i><b>--solid</b><i>)</i></b></dt> 
<dd>Display the Klein bottle as a solid object.</dd> 
<dt><b>--appearance bands <i>(Shortcut: </i><b>--bands</b><i>)</i></b></dt> 
<dd>Display the Klein bottle as see-through bands.</dd>
</dl>
<p>The following five options are mutually exclusive. They determine how to color the Klein bottle.</p>
<dl> 
<dt><b>--colors random</b></dt> 
<dd>Display the Klein bottle with a random color scheme (default).</dd> 
<dt><b>--colors one-sided <i>(Shortcut: </i><b>--onesided</b><i>)</i></b></dt> 
<dd>Display the Klein bottle with a single color.</dd> 
<dt><b>--colors two-sided <i>(Shortcut: </i><b>--twosided</b><i>)</i></b></dt> 
<dd>Display the Klein bottle with two colors: one color one &quot;side&quot; and the complementary color on the &quot;other side.&quot; For static colors, the colors are red and green.</dd> 
<dt><b>--colors rainbow <i>(Shortcut: </i><b>--rainbow</b><i>)</i></b></dt> 
<dd>Display the Klein bottle with fully saturated rainbow colors. If the Klein bottle is displayed as see-through bands, each band will be displayed with a different color.</dd> 
<dt><b>--colors depth <i>(Shortcut: </i><b>--depth</b><i>)</i></b></dt> 
<dd>Display the Klein bottle with colors chosen depending on the 4d &quot;depth&quot; of the points.</dd>
</dl>
<p>The following options determine whether the colors with which the Klein bottle is displayed are static or are changing dynamically.</p>
<dl> 
<dt><b>--change-colors</b></dt> 
<dd>Change the colors with which the Klein bottle is displayed dynamically.</dd> 
<dt><b>--no-change-colors</b></dt> 
<dd>Use static colors to display the Klein bottle (default).</dd>
</dl>
<p>The following four options are mutually exclusive. They determine how to view the Klein bottle.</p>
<dl> 
<dt><b>--view-mode random</b></dt> 
<dd>View the Klein bottle in a random view mode (default).</dd> 
<dt><b>--view-mode walk <i>(Shortcut: </i><b>--walk</b><i>)</i></b></dt> 
<dd>View the Klein bottle as if walking on its surface.</dd> 
<dt><b>--view-mode turn <i>(Shortcut: </i><b>--turn</b><i>)</i></b></dt> 
<dd>View the Klein bottle while it turns in 4d.</dd> 
<dt><b>--view-mode walk-turn <i>(Shortcut: </i><b>--walk-turn</b><i>)</i></b></dt> 
<dd>View the Klein bottle as if walking on its surface. Additionally, the Klein bottle turns around the true 4d planes (the xy, xz, and yz planes).</dd>
</dl>
<p>The following options determine whether orientation marks are shown on the Klein bottle.</p>
<dl> 
<dt><b>--orientation-marks</b></dt> 
<dd>Display orientation marks on the Klein bottle.</dd> 
<dt><b>--no-orientation-marks</b></dt> 
<dd>Don't display orientation marks on the Klein bottle (default).</dd>
</dl>
<p>The following three options are mutually exclusive. They determine how the Klein bottle is projected from 3d to 2d (i.e., to the screen).</p>
<dl> 
<dt><b>--projection-3d random</b></dt> 
<dd>Project the Klein bottle from 3d to 2d using a random projection mode (default).</dd> 
<dt><b>--projection-3d perspective <i>(Shortcut: </i><b>--perspective-3d</b><i>)</i></b></dt> 
<dd>Project the Klein bottle from 3d to 2d using a perspective projection.</dd> 
<dt><b>--projection-3d orthographic <i>(Shortcut: </i><b>--orthographic-3d</b><i>)</i></b></dt> 
<dd>Project the Klein bottle from 3d to 2d using an orthographic projection.</dd>
</dl>
<p>The following three options are mutually exclusive. They determine how the Klein bottle is projected from 4d to 3d.</p>
<dl> 
<dt><b>--projection-4d random</b></dt> 
<dd>Project the Klein bottle from 4d to 3d using a random projection mode (default).</dd> 
<dt><b>--projection-4d perspective <i>(Shortcut: </i><b>--perspective-4d</b><i>)</i></b></dt> 
<dd>Project the Klein bottle from 4d to 3d using a perspective projection.</dd> 
<dt><b>--projection-4d orthographic <i>(Shortcut: </i><b>--orthographic-4d</b><i>)</i></b></dt> 
<dd>Project the Klein bottle from 4d to 3d using an orthographic projection.</dd>
</dl>
<p>The following six options determine the rotation speed of the Klein bottle around the six possible hyperplanes. The rotation speed is measured in degrees per frame. The speeds should be set to relatively small values, e.g., less than 4 in magnitude. In walk mode, all speeds are ignored. In walk-and-turn mode, the 3d rotation speeds are ignored (i.e., the wx, wy, and wz speeds). In walk-and-turn mode, smaller speeds must be used than in the turn mode to achieve a nice visualization. Therefore, in walk-and-turn mode the speeds you have selected are divided by 5 internally.</p>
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
</dl>
<p>The following two options determine the walking speed and direction.</p>
<dl> 
<dt><b>--walk-direction <i>float</i></b></dt> 
<dd>The walking direction is measured as an angle in degrees in the 2d square that forms the coordinate system of the surface of the Klein bottle (default: 7.0).</dd> 
<dt><b>--walk-speed <i>float</i></b></dt> 
<dd>The walking speed is measured in percent of some sensible maximum speed (default: 20.0).</dd>
</dl> <h2>INTERACTION</h2>
<p>If you run this program in standalone mode in its turn mode, you can rotate the Klein bottle by dragging the mouse while pressing the left mouse button. This rotates the Klein bottle in 3D, i.e., around the wx, wy, and wz planes. If you press the shift key while dragging the mouse with the left button pressed the Klein bottle is rotated in 4D, i.e., around the xy, xz, and yz planes. To examine the Klein bottle at your leisure, it is best to set all speeds to 0. Otherwise, the Klein bottle will rotate while the left mouse button is not pressed. This kind of interaction is not available in the two walk modes.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2020 by Carsten Steger. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Carsten Steger &lt;carsten@mirsanmir.org&gt;, 11-jan-2020.</p>
