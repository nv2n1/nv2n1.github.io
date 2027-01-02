---
title: "sphereeversion(6)"
name: "sphereeversion"
section: "6"
letter: "s"
url: "/docs/linux/man/6-sphereeversion/"
description: "sphereeversion – Displays a sphere eversion."
---

<p>sphereeversion – Displays a sphere eversion.</p> <h2>SYNOPSIS</h2>
<pre><code>sphereeversion [--display host:display.screen] [--install] [--visual visual] [--window] [--root] [--window-id number] [--delay usecs] [--fps] [--eversion-method method] [--analytic] [--corrugations] [--mode display-mode] [--surface] [--transparent] [--appearance appearance] [--solid] [--parallel-bands] [--meridian-bands] [--graticule mode] [--colors color-scheme] [--twosided-colors] [--parallel-colors] [--meridian-colors] [--earth-colors] [--deformation-speed float] [--projection mode] [--perspective] [--orthographic] [--surface-order order] [--lunes-1] [--lunes-2] [--lunes-4] [--lunes-8] [--hemispheres-1] [--hemispheres-2] [--speed-x float] [--speed-y float] [--speed-z float]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>sphereeversion</i> program shows a sphere eversion, i.e., a smooth deformation (homotopy) that turns a sphere inside out. During the eversion, the deformed sphere is allowed to intersect itself transversally. However, no creases or pinch points are allowed to occur.</p>
<p>The sphere can be deformed with two eversion methods: analytic or corrugations. The analytic sphere eversion method is described in the following paper: Adam Bednorz, Witold Bednorz: &quot;Analytic sphere eversion using ruled surfaces&quot;, Differential Geometry and its Applications 64:59-79, 2019. The corrugations sphere eversion method is described in the video &quot;Outside In&quot; by the Geometry Center (Bill Thurston, Silvio Levy, Delle Maxwell, Tamara Munzner, Nathaniel Thurston, David Ben-Zvi, Matt Headrick, et al.), 1994, and the accompanying booklet: Silvio Levy: &quot;Making Waves - A Guide to the Ideas Behind Outside In&quot;, A K Peters, Wellesley, MA, 1995. See also the section &quot;Brief Description of the Corrugations Sphere Eversion Method&quot; below.</p>
<p>The deformed sphere can be projected to the screen either perspectively or orthographically.</p>
<p>There are three display modes for the sphere: solid, transparent, or random. If random mode is selected, the mode is changed each time an eversion has been completed.</p>
<p>The appearance of the sphere can be as a solid object, as a set of see-through bands, or random. The bands can be parallel bands or meridian bands, i.e., bands that run along the parallels (lines of latitude) or bands that run along the meridians (lines of longitude) of the sphere. If random mode is selected, the appearance is changed each time an eversion has been completed.</p>
<p>For the analytic sphere eversion, it is also possible to display a graticule (i.e., a coordinate grid consisting of parallel and meridian lines) on top of the surface. The graticule mode can be set to on, off, or random. If random mode is selected, the graticule mode is changed each time an eversion has been completed.</p>
<p>The colors with with the sphere is drawn can be set to two-sided, parallel, meridian, earth, or random. In two-sided mode, the sphere is drawn with red on one side and green on the other side (analytic eversion) or with gold on one side and purple on the other side (corrugations eversion). In parallel mode, the sphere is displayed with colors that run from blue to white to orange on one side of the surface and from magenta to black to green on the other side. The colors are aligned with the parallels of the sphere in this mode. In meridian mode, the the sphere is displayed with colors that run from blue to white to orange to black and back to blue on one side of the surface and from magenta to white to green to black and back to magenta on the other side. The colors are aligned with the meridians of the sphere in this mode. In earth mode, the sphere is drawn with a texture of earth by day on one side and with a texture of earth by night on the other side. Initially, the earth by day is on the outside and the earth by night on the inside. After the first eversion, the earth by night will be on the outside. All points of the earth on the inside and outside are at the same positions on the sphere. Since an eversion transforms the sphere into its inverse, the earth by night will appear with all continents mirror reversed. If random mode is selected, the color scheme is changed each time an eversion has been completed.</p>
<p>By default, the sphere is rotated to a new viewing position each time an eversion has been completed. In addition, it is possible to rotate the sphere while it is deforming. The rotation speed for each of the three coordinate axes around which the sphere rotates can be chosen arbitrarily. For best effects, however, it is suggested to rotate only around the z axis while the sphere is deforming.</p>
<p>For the analytic sphere eversion, it is possible to define a surface order of the sphere eversion as random or as a value between 2 and 5. This determines the the complexity of the deformation. For higher surface orders, some z-fighting might occur around the central stage of the eversion, which might lead to some irregular flickering of the displayed surface if it is displayed as a solid object. For odd surface orders, z-fighting will occur very close to the central stage of the eversion since the deformed sphere is a doubly covered Boy surface (for surface order 3) or a doubly covered generalized Boy surface (for surface order 5) in this case. If you find this distracting, you should set the surface order to 2. If a random surface order is selected, the surface order is changed each time an eversion has been completed.</p> <h2>BRIEF DESCRIPTION OF THE CORRUGATIONS SPHERE EVERSION METHOD</h2>
<p>The corrugations sphere eversion method is described in detail in the video and booklet mentioned above. Briefly, the method works as follows: Imagine the sphere cut into eight spherical lunes (spherical biangles). Now imagine each lune to be a belt. The ends of the belt (which correspond to the north and south poles of the sphere) are pushed past each other. This creates a loop in the belt. If the belt were straightened out, it would contain a 360 degree rotation. This rotation can be removed by rotating each end of the belt by 180 degrees. Finally, the belt is pushed to the opposite side of the sphere, which causes the side of the belt that initially was inside the sphere to appear on the outside.</p>
<p>The method described so far only works for a single lune (belt) and not for the entire sphere. To make it work for the entire sphere, corrugations (i.e., waves) must be added to the sphere. This happens in the first phase of the eversion. Then, the method described above is applied to the eight lunes. Finally, the corrugations are removed to obtain the everted sphere.</p>
<p>To see the eversion for a single lune, the option <b>--lunes-1</b> can be used. Using this option, the eversion, as described above, is easier to understand. It is also possible to display two lunes using <b>--lunes-2</b> and four lunes using <b>--lunes-4</b>. Using fewer than eight lunes reduces the visual complexity of the eversion and may help to understand the method.</p>
<p>Furthermore, it is possible to display only one hemisphere using the option <b>--hemispheres-1</b>. This allows to see what is happening in the center of the sphere during the eversion. Note that the north and south half of the sphere move in a symmetric fashion during the eversion. Hence, the eversion is actually composed of 16 semi-lunes (spherical triangles from the equator to the poles) that all deform in the same manner. By specifying <b>--lunes-1 --hemispheres-1</b>, the deformation of one semi-lune can be observed.</p>
<p>Note that the options described above are only intended for educational purposes. They are not used if none of them are explicitly specified.</p>
 <h2>OPTIONS</h2>
<p><i>sphereeversion</i> accepts the following options:</p>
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
<p>The following three options are mutually exclusive. They determine which sphere eversion method is used.</p>
<dl> 
<dt><b>--eversion-method random</b></dt> 
<dd>Use a random sphere eversion method (default).</dd> 
<dt><b>--eversion-method analytic <i>(Shortcut: </i><b>--analytic</b><i>)</i></b></dt> 
<dd>Use the analytic sphere eversion method.</dd> 
<dt><b>--eversion-method corrugations <i>(Shortcut: </i><b>--corrugations</b><i>)</i></b></dt> 
<dd>Use the corrugations sphere eversion method.</dd>
</dl>
<p>The following three options are mutually exclusive. They determine how the deformed sphere is displayed.</p>
<dl> 
<dt><b>--mode random</b></dt> 
<dd>Display the sphere in a random display mode (default).</dd> 
<dt><b>--mode surface <i>(Shortcut: </i><b>--surface</b><i>)</i></b></dt> 
<dd>Display the sphere as a solid surface.</dd> 
<dt><b>--mode transparent <i>(Shortcut: </i><b>--transparent</b><i>)</i></b></dt> 
<dd>Display the sphere as a transparent surface.</dd>
</dl>
<p>The following four options are mutually exclusive. They determine the appearance of the deformed sphere.</p>
<dl> 
<dt><b>--appearance random</b></dt> 
<dd>Display the sphere with a random appearance (default).</dd> 
<dt><b>--appearance solid <i>(Shortcut: </i><b>--solid</b><i>)</i></b></dt> 
<dd>Display the sphere as a solid object.</dd> 
<dt><b>--appearance parallel-bands <i>(Shortcut: </i><b>--parallel-bands</b><i>)</i></b></dt> 
<dd>Display the sphere as see-through bands that lie along the parallels of the sphere.</dd> 
<dt><b>--appearance meridian-bands <i>(Shortcut: </i><b>--meridian-bands</b><i>)</i></b></dt> 
<dd>Display the sphere as see-through bands that lie along the meridians of the sphere.</dd>
</dl>
<p>The following three options are mutually exclusive. They determine whether a graticule is displayed on top of the sphere. These options only have an effect if the analytic sphere eversion method is selected.</p>
<dl> 
<dt><b>--graticule random</b></dt> 
<dd>Randomly choose whether to display a graticule (default).</dd> 
<dt><b>--graticule on</b></dt> 
<dd>Display a graticule.</dd> 
<dt><b>--graticule off</b></dt> 
<dd>Do not display a graticule.</dd>
</dl>
<p>The following five options are mutually exclusive. They determine how to color the deformed sphere.</p>
<dl> 
<dt><b>--colors random</b></dt> 
<dd>Display the sphere with a random color scheme (default).</dd> 
<dt><b>--colors twosided <i>(Shortcut: </i><b>--twosided-colors</b><i>)</i></b></dt> 
<dd>Display the sphere with two colors: red on one side and green on the other side (analytic eversion) or gold on one side and purple on the other side (corrugations eversion).</dd> 
<dt><b>--colors parallel <i>(Shortcut: </i><b>--parallel-colors</b><i>)</i></b></dt> 
<dd>Display the sphere with colors that run from from blue to white to orange on one side of the surface and from magenta to black to green on the other side. The colors are aligned with the parallels of the sphere. If the sphere is displayed as parallel bands, each band will be displayed with a different color.</dd> 
<dt><b>--colors meridian <i>(Shortcut: </i><b>--meridian-colors</b><i>)</i></b></dt> 
<dd>Display the sphere with colors that run from from blue to white to orange to black and back to blue on one side of the surface and from magenta to white to green to black and back to magenta on the other side. The colors are aligned with the meridians of the sphere. If the sphere is displayed as meridian bands, each band will be displayed with a different color.</dd> 
<dt><b>--colors earth <i>(Shortcut: </i><b>--earth-colors</b><i>)</i></b></dt> 
<dd>Display the sphere with a texture of earth by day on one side and with a texture of earth by night on the other side. Initially, the earth by day is on the outside and the earth by night on the inside. After the first eversion, the earth by night will be on the outside. All points of the earth on the inside and outside are at the same positions on the sphere. Since an eversion transforms the sphere into its inverse, the earth by night will appear with all continents mirror reversed.</dd>
</dl>
<p>The following option determines the deformation speed.</p>
<dl> 
<dt><b>--deformation-speed <i>float</i></b></dt> 
<dd>The deformation speed is measured in percent of some sensible maximum speed (default: 10.0).</dd>
</dl>
<p>The following three options are mutually exclusive. They determine how the deformed sphere is projected from 3d to 2d (i.e., to the screen).</p>
<dl> 
<dt><b>--projection random</b></dt> 
<dd>Project the sphere from 3d to 2d using a random projection mode (default).</dd> 
<dt><b>--projection perspective <i>(Shortcut: </i><b>--perspective</b><i>)</i></b></dt> 
<dd>Project the sphere from 3d to 2d using a perspective projection.</dd> 
<dt><b>--projection orthographic <i>(Shortcut: </i><b>--orthographic</b><i>)</i></b></dt> 
<dd>Project the sphere from 3d to 2d using an orthographic projection.</dd>
</dl>
<p>The following option determines the order of the surface to be displayed. This option only has an effect if the analytic sphere eversion method is selected.</p>
<dl> 
<dt><b>--surface-order <i>order</i></b></dt> 
<dd>The surface order can be set to random or to a value between 2 and 5 (default: random). This determines the the complexity of the deformation.</dd>
</dl>
<p>The following four options are mutually exclusive. They determine how many lunes of the sphere are displayed. These options only have an effect if the corrugations sphere eversion method is selected.</p>
<dl> 
<dt><b>--lunes-1</b></dt> 
<dd>Display one of the eight lunes that form the sphere.</dd> 
<dt><b>--lunes-2</b></dt> 
<dd>Display two of the eight lunes that form the sphere.</dd> 
<dt><b>--lunes-4</b></dt> 
<dd>Display four of the eight lunes that form the sphere.</dd> 
<dt><b>--lunes-8</b></dt> 
<dd>Display all eight lunes that form the sphere (default).</dd>
</dl>
<p>The following two options are mutually exclusive. They determine how many hemispheres of the sphere are displayed. These options only have an effect if the corrugations sphere eversion method is selected.</p>
<dl> 
<dt><b>--hemispheres-1</b></dt> 
<dd>Display only one hemisphere of the sphere.</dd> 
<dt><b>--hemispheres-2</b></dt> 
<dd>Display both hemispheres of the sphere (default).</dd>
</dl>
<p>The following three options determine the rotation speed of the deformed sphere around the three possible axes. The rotation speed is measured in degrees per frame. The speeds should be set to relatively small values, e.g., less than 4 in magnitude.</p>
<dl> 
<dt><b>--speed-x <i>float</i></b></dt> 
<dd>Rotation speed around the x axis (default: 0.0).</dd> 
<dt><b>--speed-y <i>float</i></b></dt> 
<dd>Rotation speed around the y axis (default: 0.0).</dd> 
<dt><b>--speed-z <i>float</i></b></dt> 
<dd>Rotation speed around the z axis (default: 0.0).</dd>
</dl> <h2>INTERACTION</h2>
<p>If you run this program in standalone mode, you can rotate the deformed sphere by dragging the mouse while pressing the left mouse button. This rotates the sphere in 3d. To examine the deformed sphere at your leisure, it is best to set all speeds to 0. Otherwise, the deformed sphere will rotate while the left mouse button is not pressed.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>to get the default host and display number.</dd> 
<dt><b>XENVIRONMENT</b></dt> 
<dd>to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.</dd> 
<dt><b>XSCREENSAVER_WINDOW</b></dt> 
<dd>The window ID to use with <i>--root</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>X</b>(1), <b><a href="/docs/linux/man/1-xscreensaver/">xscreensaver</a></b>(1), <br/> https://profs.etsmtl.ca/mmcguffin/eversion/, <br/> http://www.geom.uiuc.edu/docs/outreach/oi/software.html</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 by Carsten Steger. Permission to use, copy, modify, distribute, and sell this software and its documentation for any purpose is hereby granted without fee, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation. No representations are made about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p>
<p>Parts of the code in this program are based on the program &quot;sphereEversion 0.4&quot; by Michael J. McGuffin, which, in turn, is based on the program &quot;Evert&quot; developed by Nathaniel Thurston at the Geometry Center. The modified code is used with permission.</p> <h2>AUTHOR</h2>
<p>Carsten Steger &lt;carsten@mirsanmir.org&gt;, 01-jun-2020.</p>
