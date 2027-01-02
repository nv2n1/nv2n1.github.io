---
title: "etruscanvenus(6)"
name: "etruscanvenus"
section: "6"
letter: "e"
url: "/docs/linux/man/6-etruscanvenus/"
description: "etruscanvenus – Draws a 3d immersion of a Klein bottle that smoothly deforms between the Etruscan Venus surface, the Roman surface, the Boy surface surface, and the Ida surface."
---

<p>etruscanvenus – Draws a 3d immersion of a Klein bottle that smoothly deforms between the Etruscan Venus surface, the Roman surface, the Boy surface surface, and the Ida surface.</p> <h2>SYNOPSIS</h2>
<pre><code>etruscanvenus [--display host:display.screen] [--install] [--visual visual] [--window] [--root] [--window-id number] [--delay usecs] [--fps] [--mode display-mode] [--wireframe] [--surface] [--transparent] [--appearance appearance] [--solid] [--distance-bands] [--direction-bands] [--colors color-scheme] [--onesided-colors] [--twosided-colors] [--distance-colors] [--direction-colors] [--no-change-colors] [--view-mode view-mode] [--walk] [--turn] [--no-deform] [--deformation-speed float] [--initial-deformation float] [--etruscan-venus] [--roman] [--boy] [--ida] [--orientation-marks] [--projection mode] [--perspective] [--orthographic] [--speed-x float] [--speed-y float] [--speed-z float] [--walk-direction float] [--walk-speed float]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>etruscanvenus</i> program shows a 3d immersion of a Klein bottle that smoothly deforms between the Etruscan Venus surface, the Roman surface, the Boy surface, and the Ida surface. You can walk on the Klein bottle or turn it in 3d. Topologically, all surfaces are Klein bottles, even the Roman and Boy surfaces, which are doubly covered and therefore appear to be an immersed real projective plane. The smooth deformation between these surfaces was constructed by George K. Francis.</p>
<p>The Klein bottle is a non-orientable surface. To make this apparent, the two-sided color mode can be used. Alternatively, orientation markers (curling arrows) can be drawn as a texture map on the surface of the Klein bottle. While walking on the Klein bottle, you will notice that the orientation of the curling arrows changes (which it must because the Klein bottle is non-orientable). Since all the surfaces except the Ida surface have points where the surface normal is not well defined for some points, walking is only performed on the Ida surface.</p>
<p>As mentioned above, the Roman and Boy surfaces are doubly covered and therefore appear to be an immersed real projective plane. Since some of the parameter names are based on this interpretation of the surface, the geometry of the real projective plane will be briefly disussed. The real projective plane is a model for the projective geometry in 2d space. One point can be singled out as the origin. A line can be singled out as the line at infinity, i.e., a line that lies at an infinite distance to the origin. The line at infinity is topologically a circle. Points on the line at infinity are also used to model directions in projective geometry. Direction and distance bands refer to this interpretation of the surface. If direction bands are used, the bands extend from the origin of the projective plane in different directions to the line at infinity and back to the origin. If distance bands are used, the bands lie at constant distances to the origin. The same interpretation is used for distance and direction colors. Although there is no conceptually equivalent geometric interpretation for the two Klein bottle surfaces (the Etruscan Venus and Ida surfaces), the smooth deformation between the surfaces results in a natural extension of these concepts to the Klein bottle surfaces.</p>
<p>The immersed surfaces can be projected to the screen either perspectively or orthographically. When using the walking mode, perspective projection to the screen will be used.</p>
<p>There are three display modes for the Klein bottle: mesh (wireframe), solid, or transparent. Furthermore, the appearance of the surface can be as a solid object or as a set of see-through bands. The bands can be distance bands or direction bands, as explained above.</p>
<p>The colors with with the surface is drawn can be set to one-sided, two-sided, distance, or direction. In one-sided mode, the surface is drawn with the same color on both sides of the underlying triangles. In two-sided mode, the surface is drawn with one color on one side of the underlying triangles and the complementary color on the other side. Since the surface actually only has one side, the color jumps from red to green along a line on the surface. This mode enables you to see that the surface is non-orientable. In distance mode, the surface is displayed with fully saturated colors that depend on the distance of the points on the projective plane to the origin, as described above. If the surface is displayed as distance bands, each band will be displayed with a different color. In direction mode, the surface is displayed with fully saturated colors that depend on the angle of the points on the projective plane with respect to the origin (see above for an explanation). If the surface is displayed as direction bands, each band will be displayed with a different color. The colors used to color the surface can either be static or can be changed dynamically.</p>
<p>The rotation speed for each of the three coordinate axes around which the Klein bottle rotates can be chosen.</p>
<p>Furthermore, in the walking mode the walking direction in the 2d base square of the surface and the walking speed can be chosen. The walking direction is measured as an angle in degrees in the 2d square that forms the coordinate system of the surface. A value of 0 or 180 means that the walk is along a circle at a randomly chosen distance from the origin (parallel to a distance band). A value of 90 or 270 means that the walk is directly along a direction band. Any other value results in a curved path along the surface. As noted above, walking is performed only on the Ida surface.</p>
<p>By default, the immersion of the Klein bottle smoothly deforms between the Etruscan Venus surface, the Roman surface, the Boy surface, and the Ida surface. It is possible to choose the speed of the deformation. Furthermore, it is possible to switch the deformation off. It is also possible to determine the initial deformation of the immersion. This is mostly useful if the deformation is switched off, in which case it will determine the appearance of the surface. A value of 0 corresponds to the Etruscan Venus surface, a value of 1000 to the Roman surface, a value of 2000 to the Boy surface, and a value of 3000 to the Ida surface.</p>
<p>This program is inspired by George K. Francis's book &quot;A Topological Picturebook&quot;, Springer, 1987, by George K. Francis's paper &quot;The Etruscan Venus&quot; in P. Concus, R. Finn, and D. A. Hoffman: &quot;Geometric Analysis and Computer Graphics&quot;, Springer, 1991, and by a video entitled &quot;The Etruscan Venus&quot; by Donna J. Cox, George K. Francis, and Raymond L. Idaszak, presented at SIGGRAPH 1989.</p> <h2>OPTIONS</h2>
<p><i>etruscanvenus</i> accepts the following options:</p>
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
<p>The following four options are mutually exclusive. They determine the appearance of the Klein bottle.</p>
<dl> 
<dt><b>--appearance random</b></dt> 
<dd>Display the Klein bottle with a random appearance (default).</dd> 
<dt><b>--appearance solid <i>(Shortcut: </i><b>--solid</b><i>)</i></b></dt> 
<dd>Display the Klein bottle as a solid object.</dd> 
<dt><b>--appearance distance-bands <i>(Shortcut: </i><b>--distance-bands</b><i>)</i></b></dt> 
<dd>Display the Klein bottle as see-through bands that lie at increasing distances from the origin (see above for an explanation).</dd> 
<dt><b>--appearance direction-bands <i>(Shortcut: </i><b>--direction-bands</b><i>)</i></b></dt> 
<dd>Display the Klein bottle as see-through bands that lie at increasing angles with respect to the origin (see above for an explanation).</dd>
</dl>
<p>The following five options are mutually exclusive. They determine how to color the Klein bottle.</p>
<dl> 
<dt><b>--colors random</b></dt> 
<dd>Display the Klein bottle with a random color scheme (default).</dd> 
<dt><b>--colors onesided <i>(Shortcut: </i><b>--onesided-colors</b><i>)</i></b></dt> 
<dd>Display the Klein bottle with a single color.</dd> 
<dt><b>--colors twosided <i>(Shortcut: </i><b>--twosided-colors</b><i>)</i></b></dt> 
<dd>Display the Klein bottle with two colors: one color on one &quot;side&quot; and the complementary color on the &quot;other side.&quot;</dd> 
<dt><b>--colors distance <i>(Shortcut: </i><b>--distance-colors</b><i>)</i></b></dt> 
<dd>Display the Klein bottle with fully saturated colors that depend on the distance of the points on the projective plane to the origin (see above for an explanation). If the Klein bottle is displayed as distance bands, each band will be displayed with a different color.</dd> 
<dt><b>--colors direction <i>(Shortcut: </i><b>--direction-colors</b><i>)</i></b></dt> 
<dd>Display the Klein bottle with fully saturated colors that depend on the angle of the points on the projective plane with respect to the origin (see above for an explanation). If the Klein bottle is displayed as direction bands, each band will be displayed with a different color.</dd>
</dl>
<p>The following options determine whether the colors with which the Klein bottle are displayed are static or are changing dynamically.</p>
<dl> 
<dt><b>--change-colors</b></dt> 
<dd>Change the colors with which the Klein bottle is displayed dynamically (default).</dd> 
<dt><b>--no-change-colors</b></dt> 
<dd>Use static colors to display the Klein bottle.</dd>
</dl>
<p>The following three options are mutually exclusive. They determine how to view the Klein bottle.</p>
<dl> 
<dt><b>--view-mode random</b></dt> 
<dd>View the Klein bottle in a random view mode (default). The walking mode will be randomly selected in approximately 10% of the cases.</dd> 
<dt><b>--view-mode turn <i>(Shortcut: </i><b>--turn</b><i>)</i></b></dt> 
<dd>View the Klein bottle while it turns in 3d.</dd> 
<dt><b>--view-mode walk <i>(Shortcut: </i><b>--walk</b><i>)</i></b></dt> 
<dd>View the Klein bottle as if walking on its surface.</dd>
</dl>
<p>The following options determine whether the surface is being deformed.</p>
<dl> 
<dt><b>--deform</b></dt> 
<dd>Deform the surface smoothly between the Etruscan Venus surface, the Roman surface, the Boy surface surface, and the Ida surface (default).</dd> 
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
<dd>The initial deformation is specified as a number between 0 and 4000. A value of 0 corresponds to the Etruscan Venus surface, a value of 1000 to the Roman surface, a value of 2000 to the Boy surface, and a value of 3000 to the Ida surface. The default value is 0.</dd> 
<dt><b>--etruscan-venus</b></dt> 
<dd>This is a shortcut for <b>--initial-deformation 0</b>.</dd> 
<dt><b>--roman</b></dt> 
<dd>This is a shortcut for <b>--initial-deformation 1000</b>.</dd> 
<dt><b>--boy</b></dt> 
<dd>This is a shortcut for <b>--initial-deformation 2000</b>.</dd> 
<dt><b>--ida</b></dt> 
<dd>This is a shortcut for <b>--initial-deformation 3000</b>.</dd>
</dl>
<p>The following options determine whether orientation marks are shown on the Klein bottle.</p>
<dl> 
<dt><b>--orientation-marks</b></dt> 
<dd>Display orientation marks on the Klein bottle.</dd> 
<dt><b>--no-orientation-marks</b></dt> 
<dd>Don't display orientation marks on the Klein bottle (default).</dd>
</dl>
<p>The following three options are mutually exclusive. They determine how the Klain bottle is projected from 3d to 2d (i.e., to the screen).</p>
<dl> 
<dt><b>--projection random</b></dt> 
<dd>Project the Klein bottle from 3d to 2d using a random projection mode (default).</dd> 
<dt><b>--projection perspective <b>(Shortcut: </b><b>--perspective</b><b>)</b></b></dt> 
<dd>Project the Klein bottle from 3d to 2d using a perspective projection.</dd> 
<dt><b>--projection orthographic <b>(Shortcut: </b><b>--orthographic</b><b>)</b></b></dt> 
<dd>Project the Klein bottle from 3d to 2d using an orthographic projection.</dd>
</dl>
<p>The following three options determine the rotation speed of the Klein bottle around the three possible axes. The rotation speed is measured in degrees per frame. The speeds should be set to relatively small values, e.g., less than 4 in magnitude. In walk mode, all speeds are ignored.</p>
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
<dd>The walking direction is measured as an angle in degrees in the 2d square that forms the coordinate system of the surface of the Klein bottle (default: 83.0). A value of 0 or 180 means that the walk is along a circle at a randomly chosen distance from the origin (parallel to a distance band). A value of 90 or 270 means that the walk is directly along a direction band. Any other value results in a curved path along the surface. As noted above, walking is performed only on the Ida surface.</dd> 
<dt><b>--walk-speed <i>float</i></b></dt> 
<dd>The walking speed is measured in percent of some sensible maximum speed (default: 20.0).</dd>
</dl> <h2>INTERACTION</h2>
<p>If you run this program in standalone mode in its turn mode, you can rotate the Klein bottle by dragging the mouse while pressing the left mouse button. This rotates the Klein bottle in 3d. To examine the Klein bottle at your leisure, it is best to set all speeds to 0. Otherwise, the Klein bottle will rotate while the left mouse button is not pressed. This kind of interaction is not available in the walk mode.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2020 by Carsten Steger. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p> <h2>AUTHOR</h2>
<p>Carsten Steger &lt;carsten@mirsanmir.org&gt;, 05-jan-2020.</p>
