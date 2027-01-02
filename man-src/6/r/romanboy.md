---
title: "romanboy(6)"
name: "romanboy"
section: "6"
letter: "r"
url: "/docs/linux/man/6-romanboy/"
description: "romanboy – Draws a 3d immersion of the real projective plane that smoothly deforms between the Roman surface and the Boy surface."
---

<p>romanboy – Draws a 3d immersion of the real projective plane that smoothly deforms between the Roman surface and the Boy surface.</p> <h2>SYNOPSIS</h2>
<pre><code>romanboy [--display host:display.screen] [--install] [--visual visual] [--window] [--root] [--window-id number] [--delay usecs] [--fps] [--mode display-mode] [--wireframe] [--surface] [--transparent] [--appearance appearance] [--solid] [--distance-bands] [--direction-bands] [--colors color-scheme] [--onesided-colors] [--twosided-colors] [--distance-colors] [--direction-colors] [--change-colors] [--view-mode view-mode] [--walk] [--turn] [--no-deform] [--deformation-speed float] [--initial-deformation float] [--roman] [--boy] [--surface-order number] [--orientation-marks] [--projection mode] [--perspective] [--orthographic] [--speed-x float] [--speed-y float] [--speed-z float] [--walk-direction float] [--walk-speed float]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>romanboy</i> program shows a 3d immersion of the real projective plane that smoothly deforms between the Roman surface and the Boy surface. You can walk on the projective plane or turn in 3d. The smooth deformation (homotopy) between these two famous immersions of the real projective plane was constructed by François Apéry.</p>
<p>The real projective plane is a non-orientable surface. To make this apparent, the two-sided color mode can be used. Alternatively, orientation markers (curling arrows) can be drawn as a texture map on the surface of the projective plane. While walking on the projective plane, you will notice that the orientation of the curling arrows changes (which it must because the projective plane is non-orientable).</p>
<p>The real projective plane is a model for the projective geometry in 2d space. One point can be singled out as the origin. A line can be singled out as the line at infinity, i.e., a line that lies at an infinite distance to the origin. The line at infinity, like all lines in the projective plane, is topologically a circle. Points on the line at infinity are also used to model directions in projective geometry. The origin can be visualized in different manners. When using distance colors (and using static colors), the origin is the point that is displayed as fully saturated red, which is easier to see as the center of the reddish area on the projective plane. Alternatively, when using distance bands, the origin is the center of the only band that projects to a disk. When using direction bands, the origin is the point where all direction bands collapse to a point. Finally, when orientation markers are being displayed, the origin the the point where all orientation markers are compressed to a point. The line at infinity can also be visualized in different ways. When using distance colors (and using static colors), the line at infinity is the line that is displayed as fully saturated magenta. When two-sided (and static) colors are used, the line at infinity lies at the points where the red and green &quot;sides&quot; of the projective plane meet (of course, the real projective plane only has one side, so this is a design choice of the visualization). Alternatively, when orientation markers are being displayed, the line at infinity is the place where the orientation markers change their orientation.</p>
<p>Note that when the projective plane is displayed with bands, the orientation markers are placed in the middle of the bands. For distance bands, the bands are chosen in such a way that the band at the origin is only half as wide as the remaining bands, which results in a disk being displayed at the origin that has the same diameter as the remaining bands. This choice, however, also implies that the band at infinity is half as wide as the other bands. Since the projective plane is attached to itself (in a complicated fashion) at the line at infinity, effectively the band at infinity is again as wide as the remaining bands. However, since the orientation markers are displayed in the middle of the bands, this means that only one half of the orientation markers will be displayed twice at the line at infinity if distance bands are used. If direction bands are used or if the projective plane is displayed as a solid surface, the orientation markers are displayed fully at the respective sides of the line at infinity.</p>
<p>The immersed projective plane can be projected to the screen either perspectively or orthographically. When using the walking modes, perspective projection to the screen will be used.</p>
<p>There are three display modes for the projective plane: mesh (wireframe), solid, or transparent. Furthermore, the appearance of the projective plane can be as a solid object or as a set of see-through bands. The bands can be distance bands, i.e., bands that lie at increasing distances from the origin, or direction bands, i.e., bands that lie at increasing angles with respect to the origin.</p>
<p>When the projective plane is displayed with direction bands, you will be able to see that each direction band (modulo the &quot;pinching&quot; at the origin) is a Moebius strip, which also shows that the projective plane is non-orientable.</p>
<p>Finally, the colors with with the projective plane is drawn can be set to one-sided, two-sided, distance, or direction. In one-sided mode, the projective plane is drawn with the same color on both &quot;sides.&quot; In two-sided mode (using static colors), the projective plane is drawn with red on one &quot;side&quot; and green on the &quot;other side.&quot; As described above, the projective plane only has one side, so the color jumps from red to green along the line at infinity. This mode enables you to see that the projective plane is non-orientable. If changing colors are used in two-sided mode, changing complementary colors are used on the respective &quot;sides.&quot; In distance mode, the projective plane is displayed with fully saturated colors that depend on the distance of the points on the projective plane to the origin. If static colors are used, the origin is displayed in red, while the line at infinity is displayed in magenta. If the projective plane is displayed as distance bands, each band will be displayed with a different color. In direction mode, the projective plane is displayed with fully saturated colors that depend on the angle of the points on the projective plane with respect to the origin. Angles in opposite directions to the origin (e.g., 15 and 205 degrees) are displayed in the same color since they are projectively equivalent. If the projective plane is displayed as direction bands, each band will be displayed with a different color.</p>
<p>The rotation speed for each of the three coordinate axes around which the projective plane rotates can be chosen.</p>
<p>Furthermore, in the walking mode the walking direction in the 2d base square of the projective plane and the walking speed can be chosen. The walking direction is measured as an angle in degrees in the 2d square that forms the coordinate system of the surface of the projective plane. A value of 0 or 180 means that the walk is along a circle at a randomly chosen distance from the origin (parallel to a distance band). A value of 90 or 270 means that the walk is directly from the origin to the line at infinity and back (analogous to a direction band). Any other value results in a curved path from the origin to the line at infinity and back.</p>
<p>By default, the immersion of the real projective plane smoothly deforms between the Roman and Boy surfaces. It is possible to choose the speed of the deformation. Furthermore, it is possible to switch the deformation off. It is also possible to determine the initial deformation of the immersion. This is mostly useful if the deformation is switched off, in which case it will determine the appearance of the surface.</p>
<p>As a final option, it is possible to display generalized versions of the immersion discussed above by specifying the order of the surface. The default surface order of 3 results in the immersion of the real projective described above. The surface order can be chosen between 2 and 9. Odd surface orders result in generalized immersions of the real projective plane, while even numbers result in a immersion of a topological sphere (which is orientable). The most interesting even case is a surface order of 2, which results in an immersion of the halfway model of Morin's sphere eversion (if the deformation is switched off).</p>
<p>This program is inspired by François Apéry's book &quot;Models of the Real Projective Plane&quot;, Vieweg, 1987.</p> <h2>OPTIONS</h2>
<p><i>romanboy</i> accepts the following options:</p>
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
<p>The following four options are mutually exclusive. They determine how the projective plane is displayed.</p>
<dl> 
<dt><b>--mode random</b></dt> 
<dd>Display the projective plane in a random display mode (default).</dd> 
<dt><b>--mode wireframe <i>(Shortcut: </i><b>--wireframe</b><i>)</i></b></dt> 
<dd>Display the projective plane as a wireframe mesh.</dd> 
<dt><b>--mode surface <i>(Shortcut: </i><b>--surface</b><i>)</i></b></dt> 
<dd>Display the projective plane as a solid surface.</dd> 
<dt><b>--mode transparent <i>(Shortcut: </i><b>--transparent</b><i>)</i></b></dt> 
<dd>Display the projective plane as a transparent surface.</dd>
</dl>
<p>The following four options are mutually exclusive. They determine the appearance of the projective plane.</p>
<dl> 
<dt><b>--appearance random</b></dt> 
<dd>Display the projective plane with a random appearance (default).</dd> 
<dt><b>--appearance solid <i>(Shortcut: </i><b>--solid</b><i>)</i></b></dt> 
<dd>Display the projective plane as a solid object.</dd> 
<dt><b>--appearance distance-bands <i>(Shortcut: </i><b>--distance-bands</b><i>)</i></b></dt> 
<dd>Display the projective plane as see-through bands that lie at increasing distances from the origin.</dd> 
<dt><b>--appearance direction-bands <i>(Shortcut: </i><b>--direction-bands</b><i>)</i></b></dt> 
<dd>Display the projective plane as see-through bands that lie at increasing angles with respect to the origin.</dd>
</dl>
<p>The following four options are mutually exclusive. They determine how to color the projective plane.</p>
<dl> 
<dt><b>--colors random</b></dt> 
<dd>Display the projective plane with a random color scheme (default).</dd> 
<dt><b>--colors onesided <i>(Shortcut: </i><b>--onesided-colors</b><i>)</i></b></dt> 
<dd>Display the projective plane with a single color.</dd> 
<dt><b>--colors twosided <i>(Shortcut: </i><b>--twosided-colors</b><i>)</i></b></dt> 
<dd>Display the projective plane with two colors: one color one &quot;side&quot; and the complementary color on the &quot;other side.&quot; For static colors, the colors are red and green. Note that the line at infinity lies at the points where the red and green &quot;sides&quot; of the projective plane meet, i.e., where the orientation of the projective plane reverses.</dd> 
<dt><b>--colors distance <i>(Shortcut: </i><b>--distance-colors</b><i>)</i></b></dt> 
<dd>Display the projective plane with fully saturated colors that depend on the distance of the points on the projective plane to the origin. For static colors, the origin is displayed in red, while the line at infinity is displayed in magenta. If the projective plane is displayed as distance bands, each band will be displayed with a different color.</dd> 
<dt><b>--colors direction <i>(Shortcut: </i><b>--direction-colors</b><i>)</i></b></dt> 
<dd>Display the projective plane with fully saturated colors that depend on the angle of the points on the projective plane with respect to the origin. Angles in opposite directions to the origin (e.g., 15 and 205 degrees) are displayed in the same color since they are projectively equivalent. If the projective plane is displayed as direction bands, each band will be displayed with a different color.</dd>
</dl>
<p>The following options determine whether the colors with which the projective plane is displayed are static or are changing dynamically.</p>
<dl> 
<dt><b>--change-colors</b></dt> 
<dd>Change the colors with which the projective plane is displayed dynamically.</dd> 
<dt><b>--no-change-colors</b></dt> 
<dd>Use static colors to display the projective plane (default).</dd>
</dl>
<p>The following three options are mutually exclusive. They determine how to view the projective plane.</p>
<dl> 
<dt><b>--view-mode random</b></dt> 
<dd>View the projective plane in a random view mode (default).</dd> 
<dt><b>--view-mode turn <i>(Shortcut: </i><b>--turn</b><i>)</i></b></dt> 
<dd>View the projective plane while it turns in 3d.</dd> 
<dt><b>--view-mode walk <i>(Shortcut: </i><b>--walk</b><i>)</i></b></dt> 
<dd>View the projective plane as if walking on its surface.</dd>
</dl>
<p>The following options determine whether the surface is being deformed.</p>
<dl> 
<dt><b>--deform</b></dt> 
<dd>Deform the surface smoothly between the Roman and Boy surfaces (default).</dd> 
<dt><b>--no-deform</b></dt> 
<dd>Don't deform the surface.</dd>
</dl>
<p>The following option determines the deformation speed.</p>
<dl> 
<dt><b>--deformation-speed <i>float</i></b></dt> 
<dd>The deformation speed is measured in percent of some sensible maximum speed (default: 10.0).</dd>
</dl>
<p>The following options determine the initial deformation of the surface. As described above, this is mostly useful if <b>--no-deform</b> is specified.</p>
<dl> 
<dt><b>--initial-deformation <i>float</i></b></dt> 
<dd>The initial deformation is specified as a number between 0 and 1000. A value of 0 corresponds to the Roman surface, while a value of 1000 corresponds to the Boy surface. The default value is 1000.</dd> 
<dt><b>--roman</b></dt> 
<dd>This is a shortcut for <b>--initial-deformation 0</b>.</dd> 
<dt><b>--boy</b></dt> 
<dd>This is a shortcut for <b>--initial-deformation 1000</b>.</dd>
</dl>
<p>The following option determines the order of the surface to be displayed.</p>
<dl> 
<dt><b>--surface-order <i>number</i></b></dt> 
<dd>The surface order can be set to values between 2 and 9 (default: 3). As described above, odd surface orders result in generalized immersions of the real projective plane, while even numbers result in a immersion of a topological sphere.</dd>
</dl>
<p>The following options determine whether orientation marks are shown on the projective plane.</p>
<dl> 
<dt><b>--orientation-marks</b></dt> 
<dd>Display orientation marks on the projective plane.</dd> 
<dt><b>--no-orientation-marks</b></dt> 
<dd>Don't display orientation marks on the projective plane (default).</dd>
</dl>
<p>The following three options are mutually exclusive. They determine how the projective plane is projected from 3d to 2d (i.e., to the screen).</p>
<dl> 
<dt><b>--projection random</b></dt> 
<dd>Project the projective plane from 3d to 2d using a random projection mode (default).</dd> 
<dt><b>--projection perspective <i>(Shortcut: </i><b>--perspective</b><i>)</i></b></dt> 
<dd>Project the projective plane from 3d to 2d using a perspective projection.</dd> 
<dt><b>--projection orthographic <i>(Shortcut: </i><b>--orthographic</b><i>)</i></b></dt> 
<dd>Project the projective plane from 3d to 2d using an orthographic projection.</dd>
</dl>
<p>The following three options determine the rotation speed of the projective plane around the three possible axes. The rotation speed is measured in degrees per frame. The speeds should be set to relatively small values, e.g., less than 4 in magnitude. In walk mode, all speeds are ignored.</p>
<dl> 
<dt><b>--speed-x <i>float</i></b></dt> 
<dd>Rotation speed around the x axis (default: 1.1).</dd> 
<dt><b>--speed-y <i>float</i></b></dt> 
<dd>Rotation speed around the y axis (default: 1.3).</dd> 
<dt><b>--speed-z <i>float</i></b></dt> 
<dd>Rotation speed around the z axis (default: 1.5).</dd>
</dl>
<p>The following two options determine the walking speed and direction.</p>
<dl> 
<dt><b>--walk-direction <i>float</i></b></dt> 
<dd>The walking direction is measured as an angle in degrees in the 2d square that forms the coordinate system of the surface of the projective plane (default: 83.0). A value of 0 or 180 means that the walk is along a circle at a randomly chosen distance from the origin (parallel to a distance band). A value of 90 or 270 means that the walk is directly from the origin to the line at infinity and back (analogous to a direction band). Any other value results in a curved path from the origin to the line at infinity and back.</dd> 
<dt><b>--walk-speed <i>float</i></b></dt> 
<dd>The walking speed is measured in percent of some sensible maximum speed (default: 20.0).</dd>
</dl> <h2>INTERACTION</h2>
<p>If you run this program in standalone mode in its turn mode, you can rotate the projective plane by dragging the mouse while pressing the left mouse button. This rotates the projective plane in 3d. To examine the projective plane at your leisure, it is best to set all speeds to 0. Otherwise, the projective plane will rotate while the left mouse button is not pressed. This kind of interaction is not available in the walk mode.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2013-2020 by Carsten Steger. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Carsten Steger &lt;carsten@mirsanmir.org&gt;, 06-jan-2020.</p>
