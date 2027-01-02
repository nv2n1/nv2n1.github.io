---
title: "ewtools-light(1)"
name: "ewtools-light"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ewtools-light/"
description: "ewtools-light – Caclulate lightmap data for a Quake BSP file"
---

<p>ewtools-light – Caclulate lightmap data for a Quake BSP file</p>
<p>light - Caclulate lightmap data for a Quake BSP file</p> <h2>SYNOPSIS</h2>
<pre><code>light [OPTION]... BSPFILE</code></pre><h2>DESCRIPTION</h2>
<p><b>light</b> reads a Quake .bsp file and calculates light and shadow information based on the entity definitions contained in the .bsp. The .bsp file is updated with the new light data upon completion, overwriting any existing lighting data.</p> <h2>OPTIONS</h2>
<p>Note, any of the Worldspawn Keys listed in the next section can be supplied as command-line options, which will override any setting in worldspawn.</p> <h3>Logging</h3> <dl> 
<dt><b>-log</b></dt> 
<dd>Write log files. Enabled by default.</dd>
</dl><dl> 
<dt><b>-nolog</b></dt> 
<dd>Don't write log files.</dd>
</dl><dl> 
<dt><b>-verbose</b></dt> 
 
<dt><b>-v</b></dt> 
<dd>Verbose output.</dd>
</dl><dl> 
<dt><b>-nopercent</b></dt> 
<dd>Don't output percentage messages.</dd>
</dl><dl> 
<dt><b>-nostat</b></dt> 
<dd>Don't output statistic messages.</dd>
</dl><dl> 
<dt><b>-noprogress</b></dt> 
<dd>Don't output progress messages.</dd>
</dl><dl> 
<dt><b>-nocolor</b></dt> 
<dd>Don't output color codes (for TB, etc).</dd>
</dl><dl> 
<dt><b>-quiet</b></dt> 
 
<dt><b>-noverbose</b></dt> 
<dd>Suppress non-important messages (equivalent to <b>-nopercent</b> <b>-nostat</b> <b>-noprogress</b>)</dd>
</dl><h3>Game</h3> <dl> 
<dt><b>-gamedir &quot;relative/path&quot; or &quot;C:/absolute/path&quot;</b></dt> 
<dd>Override the default mod base directory. if this is not set, or if it is relative, it will be derived from the input file or the basedir if specified.</dd>
</dl><dl> 
<dt><b>-basedir &quot;relative/path&quot; or &quot;C:/absolute/path&quot;</b></dt> 
<dd>Override the default game base directory. if this is not set, or if it is relative, it will be derived from the input file or the gamedir if specified.</dd>
</dl><dl> 
<dt><b>-filepriority archive | loose</b></dt> 
<dd>Which types of archives (folders/loose files or packed archives) are higher priority and chosen first for path searching.</dd>
</dl><dl> 
<dt><b>-path &quot;/path/to/folder&quot; &lt;multiple allowed&gt;</b></dt> 
<dd>Additional paths or archives to add to the search path, mostly for loose files.</dd>
</dl><dl> 
<dt><b>-q2rtx</b></dt> 
<dd>Adjust settings to best support Q2RTX.</dd>
</dl><dl> 
<dt><b>-defaultpaths</b></dt> 
<dd>Whether the compiler should attempt to automatically derive game/base paths for games that support it. Enabled by default.</dd>
</dl><dl> 
<dt><b>-nodefaultpaths</b></dt> 
<dd>Opt out of <b>-defaultpaths</b>.</dd>
</dl><h3>Performance</h3> <dl> 
<dt><b>-lowpriority [0]</b></dt> 
<dd>Run in a lower priority, to free up headroom for other processes.</dd>
</dl><dl> 
<dt><b>-threads n</b></dt> 
<dd>Set number of threads explicitly. By default light will attempt to detect the number of CPUs/cores available.</dd>
</dl><dl> 
<dt><b>-extra</b></dt> 
<dd>Calculate extra samples (2x2) and average the results for smoother shadows.</dd>
</dl><dl> 
<dt><b>-extra4</b></dt> 
<dd>Calculate even more samples (4x4) and average the results for smoother shadows.</dd>
</dl><dl> 
<dt><b>-gate n</b></dt> 
<dd>Set a minimum light level, below which can be considered zero brightness. This can dramatically speed up processing when there are large numbers of lights with inverse or inverse square falloff. In most cases, values less than 1.0 will cause no discernible visual differences. Default 0.001.</dd>
</dl><dl> 
<dt><b>-sunsamples [n]</b></dt> 
<dd>Set the number of samples to use for <b>_sunlight_penumbra</b> and <b>_sunlight2</b> (sunlight2 may use more or less because of how the suns are set up in a sphere). Default 100.</dd>
</dl><dl> 
<dt><b>-surflight_subdivide [n]</b></dt> 
<dd>Configure spacing of all surface lights. Default 16 units. Value must be between 1 and 8192. In the future I'd like to make this configurable per-surface-light.</dd>
</dl><dl> 
<dt><b>-emissivequality low | high</b></dt> 
<dd>For emissive surfaces (both direct light and bounced light), use a single point in the middle of the face (low) or subdivide the face into multiple points, which provides anti-aliased results and more shadows, at the cost of compile time. When using &quot;high&quot;, you can use <i>surflight_subdivide</i> to control the point spacing for better anti-aliasing. Default is low.</dd>
</dl><h3>Output format options</h3> <dl> 
<dt><b>-lit</b></dt> 
<dd>Force generation of a .lit file, even if your map does not have any coloured lights. By default, light will automatically generate the .lit file when needed.</dd>
</dl><dl> 
<dt><b>-world_units_per_luxel n</b></dt> 
<dd>Enables output of DECOUPLED_LM BSPX lump.</dd>
</dl><dl> 
<dt><b>-onlyents</b></dt> 
<dd>Updates the entities lump in the bsp. You should run this after running qbsp with -onlyents, if your map uses any switchable lights. All this does is assign style numbers to each switchable light.</dd>
</dl><dl> 
<dt><b>-litonly</b></dt> 
<dd>Generate a .lit file that is compatible with the .bsp without modifying the .bsp. This is meant for tweaking lighting or adding colored lights when you can't modify an existing .bsp (e.g. for multiplayer maps.) Typically you would make a temporary copy of the .bsp, update the lights in the entity lump (e.g. with &quot;qbsp -onlyents&quot;), then re-light it with &quot;light -litonly&quot;. Engines may enforce a restriction that you can't make areas brighter than they originally were (cheat protection). Also, styled lights (flickering/switchable) can't be added in new areas or have their styles changed.</dd>
</dl><dl> 
<dt><b>-nolighting</b></dt> 
<dd>Do all of the stuff required for lighting to work without actually performing any lighting calculations. This is mainly for engines that don't use the light data, but still need switchable lights, etc.</dd>
</dl><dl> 
<dt><b>-nolights</b></dt> 
<dd>Ignore light entities (only sunlight/minlight).</dd>
</dl><dl> 
<dt><b>-facestyles n</b></dt> 
<dd>Max amount of styles per face; requires BSPX lump if &gt; 4.</dd>
</dl><dl> 
<dt><b>-exportobj</b></dt> 
<dd>Export an .OBJ for inspection.</dd>
</dl><dl> 
<dt><b>-lmshift n</b></dt> 
<dd>Force a specified lmshift to be applied to the entire map; this is useful if you want to re-light a map with higher quality BSPX lighting without the sources. Will add the LMSHIFT lump to the BSP.</dd>
</dl><h3>Postprocessing options</h3> <dl> 
<dt><b>-soft [n]</b></dt> 
<dd>Perform post-processing on the lightmap which averages adjacent samples to smooth shadow edges. If n is specified, the algorithm will take 'n' samples on each side of the sample point and replace the original value with the average. e.g. a value of 1 results in averaging a 3x3 square centred on the original sample. 2 implies a 5x5 square and so on. If -soft is specified, but n is omitted, a value will be the level of oversampling requested. If no oversampling, then the implied value is 1. <b>-extra</b> implies a value of 2 and <b>-extra4</b> implies 3. Default 0 (off).</dd>
</dl><h3>Debug modes</h3> <dl> 
<dt><b>-dirtdebug</b></dt> 
<dd>Implies <b>_dirt</b> &quot;1&quot;, and renders just the dirtmap against a fullbright background, ignoring all lights in the map. Useful for previewing and turning the dirt settings.</dd>
</dl><dl> 
<dt><b>-phongdebug</b></dt> 
<dd>Write normals to lit file for debugging phong shading.</dd>
</dl><dl> 
<dt><b>-bouncedebug</b></dt> 
<dd>Write bounced lighting only to the lightmap for debugging / previewing -bounce.</dd>
</dl><dl> 
<dt><b>-bouncelightsdebug</b></dt> 
<dd>Only save bounced emitters lighting to the lightmap.</dd>
</dl><dl> 
<dt><b>-surflight_dump</b></dt> 
<dd>Saves the lights generated by surfacelights to a &quot;mapname-surflights.map&quot; file.</dd>
</dl><dl> 
<dt><b>-visapprox auto | none | rays | vis</b></dt> 
<dd>Change approximate visibility algorithm.</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd>choose default based on format</dd> 
<dt><b>vis</b></dt> 
<dd>use BSP vis data (slow but precise).</dd> 
<dt><b>rays</b></dt> 
<dd>use sphere culling with fired rays (fast but may miss faces).</dd> 
<dt><b>none</b></dt> 
<dd>Disable approximate visibility culling of lights, which has a small chance of introducing artifacts where lights cut off too soon.</dd>
</dl>
<dl> 
<dt><b>-novisapprox</b></dt> 
<dd>Alias for <b>-visapprox none</b></dd>
</dl><dl> 
<dt><b>-phongdebug_obj</b></dt> 
<dd>Save map as .obj with phonged normals.</dd>
</dl><dl> 
<dt><b>-debugoccluded</b></dt> 
<dd>Save luxel occlusion data to lightmap.</dd>
</dl><dl> 
<dt><b>-debugneighbours</b></dt> 
<dd>Save neighboring faces data to lightmap (requires <b>-debugface</b>).</dd>
</dl><dl> 
<dt><b>-debugmottle</b></dt> 
<dd>Save mottle pattern (used by Q2 minlight, when opted in with <b>_minlight_mottle</b>) to lightmap.</dd>
</dl><dl> 
<dt><b>-debugface x y z</b></dt> 

</dl><dl> 
<dt><b>-debugvert x y z</b></dt> 

</dl><dl> 
<dt><b>-highlightseams</b></dt> 

</dl><h3>Experimental options</h3> <dl> 
<dt><b>-addmin</b></dt> 
<dd>Changes the behaviour of <i>minlight</i>. Instead of increasing low light levels to the global minimum, add the global minimum light level to all style 0 lightmaps. This may help reducing the sometimes uniform minlight effect.</dd>
</dl><dl> 
<dt><b>-lit2</b></dt> 
<dd>Force generation of a .lit2 file, even if your map does not have any coloured lights.</dd>
</dl><dl> 
<dt><b>-lux</b></dt> 
<dd>Generate a .lux file storing average incoming light directions for surfaces. Usable by FTEQW with &quot;r_deluxemapping 1&quot;.</dd>
</dl><dl> 
<dt><b>-bspxlux</b></dt> 
<dd>Writes lux data into the bsp itself.</dd>
</dl><dl> 
<dt><b>-lmscale n</b></dt> 
<dd>Equivalent to &quot;_lightmap_scale&quot; worldspawn key.</dd>
</dl><dl> 
<dt><b>-bspxlit</b></dt> 
<dd>Writes rgb data into the bsp itself.</dd>
</dl><dl> 
<dt><b>-bspx</b></dt> 
<dd>Writes both rgb and directions data into the bsp itself.</dd>
</dl><dl> 
<dt><b>-bspxonly</b></dt> 
<dd>Writes both rgb and directions data <i>only</i> into the bsp itself.</dd>
</dl><dl> 
<dt><b>-hdr</b></dt> 
<dd>Write .lit file with e5bgr9 data.</dd>
</dl><dl> 
<dt><b>-bspxhdr</b></dt> 
<dd>Writes e5bgr9 data into the bsp itself.</dd>
</dl><dl> 
<dt><b>-novanilla</b></dt> 
<dd>Fallback scaled lighting will be omitted. Standard grey lighting will be omitted if there are coloured lights. Implies <b>-bspxlit</b>. <b>-lit</b> will no longer be implied by the presence of coloured lights.</dd>
</dl><dl> 
<dt><b>-wrnormals</b></dt> 
<dd>Writes normal data into the bsp itself.</dd>
</dl><dl> 
<dt><b>-arghradcompat</b></dt> 
<dd>Enable compatibility for Arghrad-specific keys.</dd>
</dl><dl> 
<dt><b>-radlights &quot;filename.rad&quot;</b></dt> 
<dd>Loads a &lt;surfacename&gt; &lt;r&gt; &lt;g&gt; &lt;b&gt; &lt;intensity&gt; file.</dd>
</dl><dl> 
<dt><b>-lightgrid</b></dt> 
<dd>Generates a lightgrid and writes it to a bspx lump (LIGHTGRID_OCTREE).</dd>
</dl><dl> 
<dt><b>-lightgrid_dist x y z</b></dt> 
<dd>Distance between lightgrid sample points, in world units. Controls lightgrid size.</dd>
</dl><dl> 
<dt><b>-lightgrid_format octree</b></dt> 
<dd>Lightgrid BSPX lump to use. Currently there is only one supported format, octree.</dd>
</dl><h2>MODEL ENTITY KEYS</h2> <h3>Worldspawn Keys</h3>
<p>The following keys can be added to the <i>worldspawn</i> entity:</p> <dl> 
<dt><b>&quot;light&quot; &quot;n&quot;</b></dt> 
 
<dt><b>&quot;_minlight&quot; &quot;n&quot;</b></dt> 
<dd>Set a global minimum light level of &quot;n&quot; across the whole map. This is an easy way to eliminate completely dark areas of the level, however you may lose some contrast as a result, so use with care. Default 0. <p><b>Note:</b></p> </dd>
</dl> <p>In Q2 mode, minlight uses a 0..1 range.</p><dl> 
<dt><b>&quot;_minlight_color&quot; &quot;r g b&quot;</b></dt> 
 
<dt><b>&quot;_mincolor&quot; &quot;r g b&quot;</b></dt> 
<dd>Specify red(r), green(g) and blue(b) components for the colour of the minlight. RGB component values are between 0 and 255 (between 0 and 1 is also accepted). Default is white light (&quot;255 255 255&quot;).</dd>
</dl><dl> 
<dt><b>&quot;_maxlight&quot; &quot;n&quot;</b></dt> 

</dl><dl> 
<dt><b>&quot;_dist&quot; &quot;n&quot;</b></dt> 
<dd>Scales the fade distance of all lights by a factor of n. If n &gt; 1 lights fade more quickly with distance and if n &lt; 1, lights fade more slowly with distance and light reaches further.</dd>
</dl><dl> 
<dt><b>&quot;_range&quot; &quot;n&quot;</b></dt> 
<dd>Scales the brightness range of all lights without affecting their fade discance. Values of n &gt; 0.5 makes lights brighter and n &lt; 0.5 makes lights less bright. The same effect can be achieved on individual lights by adjusting both the &quot;light&quot; and &quot;wait&quot; attributes.</dd>
</dl><dl> 
<dt><b>&quot;_sunlight&quot; &quot;n&quot;</b></dt> 
 
<dt><b>&quot;_sun_light&quot; &quot;n&quot;</b></dt> 
<dd>Set the brightness of the sunlight coming from an unseen sun in the sky. Sky brushes (or more accurately bsp leafs with sky contents) will emit sunlight at an angle specified by the &quot;_sun_mangle&quot; key. Default 0.</dd>
</dl><dl> 
<dt><b>&quot;_anglescale&quot; &quot;n&quot;</b></dt> 
 
<dt><b>&quot;_anglesense&quot; &quot;n&quot;</b></dt> 
<dd>Set the scaling of sunlight brightness due to the angle of incidence with a surface (more detailed explanation in the &quot;_anglescale&quot; light entity key below).</dd>
</dl><dl> 
<dt><b>&quot;_sunlight_mangle&quot; &quot;yaw pitch roll&quot;</b></dt> 
 
<dt><b>&quot;_sun_mangle&quot; &quot;yaw pitch roll&quot;</b></dt> 
 
<dt><b>&quot;_sun_angle&quot; &quot;yaw pitch roll&quot;</b></dt> 
<dd>Specifies the direction of sunlight using yaw, pitch and roll in degrees. Yaw specifies the angle around the Z-axis from 0 to 359 degrees and pitch specifies the angle from 90 (shining straight up) to -90 (shining straight down from above). Roll has no effect, so use any value (e.g. 0). Default is straight down (&quot;0 -90 0&quot;).</dd>
</dl><dl> 
<dt><b>&quot;_sun2&quot; &quot;n&quot;</b></dt> 

</dl><dl> 
<dt><b>&quot;_sun2_color&quot; &quot;x y z&quot;</b></dt> 

</dl><dl> 
<dt><b>&quot;_sun2_mangle&quot; &quot;x y z&quot;</b></dt> 

</dl><dl> 
<dt><b>&quot;_sunlight_penumbra&quot; &quot;n&quot;</b></dt> 
<dd>Specifies the penumbra width, in degrees, of sunlight. Useful values are 3-4 for a gentle soft edge, or 10-20+ for more diffuse sunlight. Default is 0.</dd>
</dl><dl> 
<dt><b>&quot;_sunlight_color&quot; &quot;r g b&quot;</b></dt> 
 
<dt><b>&quot;_sun_color&quot; &quot;r g b&quot;</b></dt> 
<dd>Specify red(r), green(g) and blue(b) components for the colour of the sunlight. RGB component values are between 0 and 255 (between 0 and 1 is also accepted). Default is white light (&quot;255 255 255&quot;).</dd>
</dl><dl> 
<dt><b>&quot;_sunlight2&quot; &quot;n&quot;</b></dt> 
<dd>Set the brightness of a dome of lights arranged around the upper hemisphere. (i.e. ambient light, coming from above the horizon). Default 0.</dd>
</dl><dl> 
<dt><b>&quot;_sunlight_color2&quot; &quot;r g b&quot;</b></dt> 
 
<dt><b>&quot;_sunlight2_color&quot; &quot;r g b&quot;</b></dt> 
<dd>Specifies the colour of _sunlight2, same format as &quot;_sunlight_color&quot;. Default is white light (&quot;255 255 255&quot;).</dd>
</dl><dl> 
<dt><b>&quot;_sunlight3&quot; &quot;n&quot;</b></dt> 
<dd>Same as &quot;_sunlight2&quot;, but for the bottom hemisphere (i.e. ambient light, coming from below the horizon). Combine &quot;_sunlight2&quot; and &quot;_sunlight3&quot; to have light coming equally from all directions, e.g. for levels floating in the clouds. Default 0.</dd>
</dl><dl> 
<dt><b>&quot;_sunlight_color3&quot; &quot;r g b&quot;</b></dt> 
 
<dt><b>&quot;_sunlight3_color&quot; &quot;r g b&quot;</b></dt> 
<dd>Specifies the colour of &quot;_sunlight3&quot;. Default is white light (&quot;255 255 255&quot;).</dd>
</dl><dl> 
<dt><b>&quot;_dirt&quot; &quot;n&quot;</b></dt> 
 
<dt><b>&quot;_dirty&quot; &quot;n&quot;</b></dt> 
<dd>1 enables dirtmapping (ambient occlusion) on all lights, borrowed from q3map2. This adds shadows to corners and crevices. You can override the global setting for specific lights with the &quot;_dirt&quot; light entity key or &quot;_sunlight_dirt&quot;, &quot;_sunlight2_dirt&quot;, and &quot;_minlight_dirt&quot; worldspawn keys. Default is no dirtmapping (-1).</dd>
</dl><dl> 
<dt><b>&quot;_sunlight_dirt&quot; &quot;n&quot;</b></dt> 
<dd>1 enables dirtmapping (ambient occlusion) on sunlight, -1 to disable (making it illuminate the dirtmapping shadows). Default is to use the value of &quot;_dirt&quot;.</dd>
</dl><dl> 
<dt><b>&quot;_sunlight2_dirt&quot; &quot;n&quot;</b></dt> 
<dd>1 enables dirtmapping (ambient occlusion) on sunlight2/3, -1 to disable. Default is to use the value of &quot;_dirt&quot;.</dd>
</dl><dl> 
<dt><b>&quot;_minlight_dirt&quot; &quot;n&quot;</b></dt> 
<dd>1 enables dirtmapping (ambient occlusion) on minlight, -1 to disable. Default is to use the value of &quot;_dirt&quot;.</dd>
</dl><dl> 
<dt><b>&quot;_dirtmode&quot; &quot;n&quot;</b></dt> 
<dd>Choose between ordered (0, default) and randomized (1) dirtmapping.</dd>
</dl><dl> 
<dt><b>&quot;_dirtdepth&quot; &quot;n&quot;</b></dt> 
<dd>Maximum depth of occlusion checking for dirtmapping, default 128.</dd>
</dl><dl> 
<dt><b>&quot;_dirtscale&quot; &quot;n&quot;</b></dt> 
<dd>Scale factor used in dirt calculations, default 1. Lower values (e.g. 0.5) make the dirt fainter, 2.0 would create much darker shadows.</dd>
</dl><dl> 
<dt><b>&quot;_dirtgain&quot; &quot;n&quot;</b></dt> 
<dd>Exponent used in dirt calculation, default 1. Lower values (e.g. 0.5) make the shadows darker and stretch further away from corners.</dd>
</dl><dl> 
<dt><b>&quot;_dirtangle&quot; &quot;n&quot;</b></dt> 
<dd>Cone angle in degrees for occlusion testing, default 88. Allowed range 1-90. Lower values can avoid unwanted dirt on arches, pipe interiors, etc.</dd>
</dl><dl> 
<dt><b>&quot;_gamma&quot; &quot;n&quot;</b></dt> 
<dd>Adjust brightness of final lightmap. Default 1, &gt;1 is brighter, &lt;1 is darker.</dd>
</dl><dl> 
<dt><b>&quot;_lightmap_scale&quot; &quot;n&quot;</b></dt> 
<dd>Forces all surfaces+submodels to use this specific lightmap scale. Removes &quot;LMSHIFT&quot; field.</dd>
</dl><dl> 
<dt><b>&quot;_bounce&quot; &quot;n&quot;</b></dt> 
<dd>Non-zero enables bounce lighting, disabled by default. The value is the maximum number of bounces to perform.</dd>
</dl><dl> 
<dt><b>&quot;_bouncescale&quot; &quot;n&quot;</b></dt> 
<dd>Scales brightness of bounce lighting, default 1.</dd>
</dl><dl> 
<dt><b>&quot;_bouncecolorscale&quot; &quot;n&quot;</b></dt> 
<dd>Weight for bounce lighting to use texture colors from the map: 0=ignore map textures (default), 1=multiply bounce light color by texture color.</dd>
</dl><dl> 
<dt><b>&quot;_bouncelightsubdivision&quot; &quot;n&quot;</b></dt> 

</dl><dl> 
<dt><b>&quot;_surflightscale&quot; &quot;n&quot;</b></dt> 
<dd>Scales the surface light emission from Q2 surface lights (excluding sky faces) by this amount.</dd>
</dl><dl> 
<dt><b>&quot;_surflight_atten&quot; &quot;n&quot;</b></dt> 
<dd>Float, default 1.0.</dd>
</dl>  <h3>Todo</h3>
<p>Document this. <br/> <br/> <br/> <br/> <br/> <br/>
</p> <dl> 
<dt><b>&quot;_surflightskyscale&quot; &quot;n&quot;</b></dt> 
<dd>Scales the surface light emission from Q2 sky faces by this amount.</dd>
</dl><dl> 
<dt><b>&quot;_surflightsubdivision&quot; &quot;n&quot;</b></dt> 
 
<dt><b>&quot;_choplight&quot; &quot;n&quot;</b></dt> 

</dl><dl> 
<dt><b>&quot;_bouncestyled&quot; &quot;n&quot;</b></dt> 
<dd>1 allows styled lights to bounce (e.g. flickering or switchable lights). Default is 1.</dd>
</dl><dl> 
<dt><b>&quot;_spotlightautofalloff&quot; &quot;n&quot;</b></dt> 
<dd>When set to 1, spotlight falloff is calculated from the distance to the targeted info_null. Ignored when &quot;_falloff&quot; is not 0. Default 0.</dd>
</dl><dl> 
<dt><b>&quot;_surflight_radiosity&quot; &quot;n&quot;</b></dt> 
<dd>Whether to use Q1-style surface subdivision (0) or Q2-style surface radiosity.</dd>
</dl><dl> 
<dt><b>&quot;_sky_surface&quot; &quot;x y z&quot;</b></dt> 
 
<dt><b>&quot;_sun_surface&quot; &quot;x y z&quot;</b></dt> 

</dl><dl> 
<dt><b>&quot;_compilerstyle_start&quot; &quot;n&quot;</b></dt> 

</dl><dl> 
<dt><b>&quot;_compilerstyle_max&quot; &quot;n&quot;</b></dt> 

</dl><dl> 
<dt><b>&quot;_surflight_minlight_scale&quot; &quot;n&quot;</b></dt> 
<dd>Scale factor for automatic minlight on an emissive face, derived from the light color being emitted. <p>This is intended to prevent, e.g., a light fixture texture which is configured as a surface light, from being completely black.</p> <p>Default 1.0, can set to 0.0 to disable minlight.</p> </dd>
</dl><h3>Model Entity Keys</h3>
<p>The following keys can be used on any entity with a brush model.</p>
<p>If used on func_detail* or func_group, a full qbsp pass need to be run.</p> <dl> 
<dt><b>&quot;_minlight&quot; &quot;n&quot;</b></dt> 
<dd>Set the minimum light level for any surface of the brush model. Default 0. <p><b>Note:</b></p> </dd>
</dl> <p>Q2 uses a 0..1 scale for this key</p><dl> 
<dt><b>&quot;_minlight_mottle&quot; &quot;n&quot;</b></dt> 
 
<dt><b>&quot;_minlightMottle&quot; &quot;n&quot;</b></dt> 
<dd>Whether minlight should have a mottled pattern. Defaults to 0.</dd>
</dl><dl> 
<dt><b>&quot;_minlight_exclude&quot; &quot;texname&quot;</b></dt> 
 
<dt><b>&quot;_minlight_exclude2&quot; &quot;texname&quot;</b></dt> 
 
<dt><b>&quot;_minlight_exclude3&quot; &quot;texname&quot;</b></dt> 
<dd>Faces with the given texture are excluded from receiving minlight on this brush model.</dd>
</dl><dl> 
<dt><b>&quot;_minlight_color&quot; &quot;r g b&quot;</b></dt> 
 
<dt><b>&quot;_mincolor&quot; &quot;r g b&quot;</b></dt> 
<dd>Specify red(r), green(g) and blue(b) components for the colour of the minlight. RGB component values are between 0 and 255 (between 0 and 1 is also accepted). Default is white light (&quot;255 255 255&quot;).</dd>
</dl><dl> 
<dt><b>&quot;_shadow&quot; &quot;n&quot;</b></dt> 
<dd>If n is 1, this model will cast shadows on other models and itself (i.e. &quot;_shadow&quot; implies &quot;_shadowself&quot;). Note that this doesn't magically give Quake dynamic lighting powers, so the shadows will not move if the model moves. Set to -1 on func_detail/func_group to prevent them from casting shadows. Default 0.</dd>
</dl><dl> 
<dt><b>&quot;_shadowself&quot; &quot;n&quot;</b></dt> 
 
<dt><b>&quot;_selfshadow&quot; &quot;n&quot;</b></dt> 
<dd>If n is 1, this model will cast shadows on itself if one part of the model blocks the light from another model surface. This can be a better compromise for moving models than full shadowing. Default 0.</dd>
</dl><dl> 
<dt><b>&quot;_shadowworldonly&quot; &quot;n&quot;</b></dt> 
<dd>If n is 1, this model will cast shadows on the world only (not other bmodels).</dd>
</dl><dl> 
<dt><b>&quot;_switchableshadow&quot; &quot;n&quot;</b></dt> 
<dd>If n is 1, this model casts a shadow that can be switched on/off using QuakeC. To make this work, a lightstyle is automatically assigned and stored in a key called &quot;switchshadstyle&quot;, which the QuakeC will need to read and call the &quot;lightstyle()&quot; builtin with &quot;a&quot; or &quot;m&quot; to switch the shadow on or off. Entities sharing the same targetname, and with &quot;_switchableshadow&quot; set to 1, will share the same lightstyle. <p>These models are only able to block style 0 light (i.e., non-flickering or switchable lights). Flickering or switchable lights will shine through the switchable shadow casters, regardless of whether the shadow is off or on.</p> <p><b>See also:</b></p> </dd>
</dl> <p>The light entity key <b>_switchableshadow_target</b> allows using switchable shadows in ID1 Quake, without custom QC, although the setup is more awkward.</p><dl> 
<dt><b>&quot;_dirt&quot; &quot;n&quot;</b></dt> 
<dd>For brush models, -1 prevents dirtmapping on the brush model. Useful if the bmodel touches or sticks into the world, and you want to prevent those areas from turning black. Default 0.</dd>
</dl><dl> 
<dt><b>&quot;_phong&quot; &quot;n&quot;</b></dt> 
<dd>1 enables phong shading on this model with a default _phong_angle of 89 (softens columns etc).</dd>
</dl><dl> 
<dt><b>&quot;_phong_angle&quot; &quot;n&quot;</b></dt> 
<dd>Enables phong shading on faces of this model with a custom angle. Adjacent faces with normals this many degrees apart (or less) will be smoothed. Consider setting &quot;_anglescale&quot; to &quot;1&quot; on lights or worldspawn to make the effect of phong shading more visible. Use the &quot;-phongdebug&quot; command-line flag to save the interpolated normals to the lightmap for previewing (use &quot;r_lightmap 1&quot; or &quot;gl_lightmaps 1&quot; in your engine to preview.)</dd>
</dl><dl> 
<dt><b>&quot;_phong_angle_concave&quot; &quot;n&quot;</b></dt> 
<dd>Optional key for setting a different angle threshold for concave joints. A pair of faces will either use &quot;_phong_angle&quot; or &quot;_phong_angle_concave&quot; as the smoothing threshold, depending on whether the joint between the faces is concave or not. &quot;_phong_angle(_concave)&quot; is the maximum angle (in degrees) between the face normals that will still cause the pair of faces to be smoothed. The minimum setting for &quot;_phong_angle_concave&quot; is 1, this should make all concave joints non-smoothed (unless they're less than 1 degree apart, almost a flat plane.) If it's 0 or unset, the same value as &quot;_phong_angle&quot; is used.</dd>
</dl><dl> 
<dt><b>&quot;_phong_group&quot; &quot;n&quot;</b></dt> 
<dd>Integer specifying a &quot;smoothing group ID&quot; for phong shading. Default 0, faces with a _phong_group will only smooth with faces with a matching _phong_group. <p>Equivalent to the Q2 .map format's &quot;value&quot; field.</p> </dd>
</dl><dl> 
<dt><b>&quot;_lightignore&quot; &quot;n&quot;</b></dt> 
<dd>1 makes a model receive minlight only, ignoring all lights / sunlight. Could be useful on rotators / trains. <p><b>See also:</b></p> </dd>
</dl> <p>Lighting Channels for a more powerful version of this</p><dl> 
<dt><b>&quot;_light_twosided&quot; &quot;n&quot;</b></dt> 
<dd>Set to 1 to enable receiving light from either side. <p>Default is 0 execept on liquids (Q1 <b>*</b>, Q2 contents LAVA/SLIME/WATER), where it defaults to 1.</p> </dd>
</dl><dl> 
<dt><b>&quot;_light_alpha&quot; &quot;n&quot;</b></dt> 
<dd>Float, range 0-1. Allows customizing the opacity of this face when it's acting as &quot;stained glass&quot;.</dd>
</dl>  <h3>Todo</h3>
<p>Document default, and which conditions cause a face to be &quot;stained glass&quot; <br/> <br/> <br/> <br/> <br/> <br/>
</p> <dl> 
<dt><b>&quot;_litwater&quot; &quot;n&quot;</b></dt> 
 
<dt><b>&quot;_splitturb&quot; &quot;n&quot;</b></dt> 
<dd>Overrides the worldspawn/command line option <b>qbsp -litwater</b> for these specific brushes.</dd>
</dl><dl> 
<dt><b>&quot;_surflight_atten&quot; &quot;n&quot;</b></dt> 
<dd>Overrides the worldspawn key <b>_surflight_atten</b> for these brushes.</dd>
</dl><dl> 
<dt><b>&quot;_surflight_rescale&quot; &quot;n&quot;</b></dt> 
<dd>Integer, 0 or 1. <p>If 1, rescales any surface light emitted by these brushes to emit 50% light at 90 degrees from the surface normal. Otherwise, use a more natural angle falloff of 0% at 90 degrees.</p> <p>Default is 0 on sky faces, otherwise 1.</p> </dd>
</dl><dl> 
<dt><b>&quot;_surflight_color&quot; &quot;r g b&quot;</b></dt> 
<dd>Customize the emissive color of a surface light. <p>Default is to use the average texture color.</p> </dd>
</dl><dl> 
<dt><b>&quot;_surflight_style&quot; &quot;n&quot;</b></dt> 
<dd>Override the surface light lightstyle number for light emitted from these brushes.</dd>
</dl><dl> 
<dt><b>&quot;_surflight_targetname&quot; &quot;name&quot;</b></dt> 
<dd>Override the surface light targetname for light emitted from these brushes.</dd>
</dl><dl> 
<dt><b>&quot;_surflight_minlight_scale&quot; &quot;n&quot;</b></dt> 
<dd>Overrides the worldspawn setting <b>_surflight_minlight_scale</b></dd>
</dl><dl> 
<dt><b>&quot;_bounce&quot; &quot;n&quot;</b></dt> 
<dd>Set to -1 to prevent this model from bouncing light (i.e. prevents its brushes from emitting bounced light they receive from elsewhere.) Only has an effect if &quot;_bounce&quot; is enabled in worldspawn.</dd>
</dl><dl> 
<dt><b>&quot;_autominlight&quot; &quot;n&quot;</b></dt> 
<dd>&quot;Autominlight&quot; is a feature for automatically choosing a suitable minlight color for a bmodel entity (e.g. a func_door), by averaging incoming light at the center of the bmodel bounding box. <p>Default behaviour is to apply autominlight on occluded luxels only (e.g., for a door that opens vertically upwards, it would apply to the bottom face of the door, which is initially pressed against the ground).</p> <p>A value of &quot;-1&quot; disables the feature (occluded luxels will be solid black), and &quot;1&quot; enables it as a minlight color even on non-occluded luxels.</p> </dd>
</dl><dl> 
<dt><b>&quot;_autominlight_target&quot; &quot;name&quot;</b></dt> 
<dd>For autominlight, instead of using the center of the model bounds as the sample point, searches for an entity with its &quot;targetname&quot; key set to &quot;name&quot;, and use that entity's origin (typically you'd use an &quot;info_null&quot; for this).</dd>
</dl><dl> 
<dt><b>&quot;_world_units_per_luxel&quot; &quot;n&quot;</b></dt> 
<dd>When <b>-world_units_per_luxel</b> is in use, customizes the lightmap scale on this entity.</dd>
</dl><dl> 
<dt><b>&quot;_surflight_group&quot; &quot;n&quot;</b></dt> 
<dd>Integer. Default 0. <p>Can be set to a nonzero value to make these brushes emit as surface lights only from a light template with a matching <b>_surflight_group</b> value.</p> </dd>
</dl><dl> 
<dt><b>&quot;_lightcolorscale&quot; &quot;n&quot;</b></dt> 
<dd>Saturation control as a postprocessing step on these specific faces' lightmaps. <p>Default 1.0, 0.0 is fully desaturated to greyscale.</p> </dd>
</dl><h2>LIGHT ENTITY KEYS</h2>
<p>Light entity keys can be used in any entity with a classname starting with the first five letters &quot;light&quot;. E.g. &quot;light&quot;, &quot;light_globe&quot;, &quot;light_flame_small_yellow&quot;, etc.</p> <h3>Point Lights</h3> <dl> 
<dt><b>&quot;light&quot; &quot;[r g b] [n]&quot;</b></dt> 
<dd>The common form is one value, n, which sets the light intensity. Negative values are also allowed and will cause the entity to subtract light cast by other entities. Default 300. <p>For Half-Life compatibility, you can specify a color here before the light value, in the same format as <b>_color</b>.</p> <p><b>_color</b> takes priority if a color is set in both places.</p> </dd>
</dl><dl> 
<dt><b>&quot;wait&quot; &quot;n&quot;</b></dt> 
<dd>Scale the fade distance of the light by &quot;n&quot;. Values of n &gt; 1 make the light fade more quickly with distance, and values &lt; 1 make the light fade more slowly (and thus reach further). Default 1.</dd>
</dl><dl> 
<dt><b>&quot;delay&quot; &quot;n&quot;</b></dt> 
<dd>Select an attenuation formaula for the light:</dd>
</dl> 
<pre>0 =&gt; Linear attenuation (default)
1 =&gt; 1/x attenuation
2 =&gt; 1/(x^2) attenuation
3 =&gt; No attenuation (same brightness at any distance)
4 =&gt; &quot;local minlight&quot; - No attenuation and like minlight,
      it won't raise the lighting above it's light value.
      Unlike minlight, it will only affect surfaces within
      line of sight of the entity.
5 =&gt; 1/(x^2) attenuation, but slightly more attenuated and
      without the extra bright effect that &quot;delay 2&quot; has
      near the source.
</pre>
<dl> 
<dt><b>&quot;_falloff&quot; &quot;n&quot;</b></dt> 
<dd>Sets the distance at which the light drops to 0, in map units. <p>In this mode, &quot;wait&quot; is ignored and &quot;light&quot; only controls the brightness at the center of the light, and no longer affects the falloff distance.</p> <p>Only supported on linear attenuation (delay 0) lights currently.</p> </dd>
</dl><dl> 
<dt><b>&quot;_color&quot; &quot;r g b&quot;</b></dt> 
<dd>Specify red(r), green(g) and blue(b) components for the colour of the light. RGB component values are between 0 and 255 (between 0 and 1 is also accepted). Default is white light (&quot;255 255 255&quot;).</dd>
</dl><dl> 
<dt><b>&quot;targetname&quot; &quot;name&quot;</b></dt> 
<dd>Turns the light into a switchable light, toggled by another entity targeting it's name.</dd>
</dl><dl> 
<dt><b>&quot;style&quot; &quot;n&quot;</b></dt> 
<dd>Set the animated light style. Default 0.</dd>
</dl><dl> 
<dt><b>&quot;_anglescale&quot; &quot;n&quot;</b></dt> 
 
<dt><b>&quot;_anglesense&quot; &quot;n&quot;</b></dt> 
<dd>Sets a scaling factor for how much influence the angle of incidence of light on a surface has on the brightness of the surface. <i>n</i> must be between 0.0 and 1.0. Smaller values mean less attenuation, with zero meaning that angle of incidence has no effect at all on the brightness. Default 0.5.</dd>
</dl><dl> 
<dt><b>&quot;_dirtscale&quot; &quot;n&quot;</b></dt> 
 
<dt><b>&quot;_dirtgain&quot; &quot;n&quot;</b></dt> 
<dd>Override the global &quot;_dirtscale&quot; or &quot;_dirtgain&quot; settings to change how this light is affected by dirtmapping (ambient occlusion). See descriptions of these keys in the worldspawn section.</dd>
</dl><dl> 
<dt><b>&quot;_dirt&quot; &quot;n&quot;</b></dt> 
<dd>Overrides the worldspawn setting of &quot;_dirt&quot; for this particular light. -1 to disable dirtmapping (ambient occlusion) for this light, making it illuminate the dirtmapping shadows. 1 to enable ambient occlusion for this light. Default is to defer to the worldspawn setting.</dd>
</dl><dl> 
<dt><b>&quot;_deviance&quot; &quot;n&quot;</b></dt> 
<dd>Split up the light into a sphere of randomly positioned lights within radius &quot;n&quot; (in world units). Useful to give shadows a wider penumbra. &quot;_samples&quot; specifies the number of lights in the sphere. The &quot;light&quot; value is automatically scaled down for most lighting formulas (except linear and non-additive minlight) to attempt to keep the brightness equal. Default is 0, do not split up lights.</dd>
</dl><dl> 
<dt><b>&quot;_samples&quot; &quot;n&quot;</b></dt> 
<dd>Number of lights to use for &quot;_deviance&quot;. Default 16 (only used if &quot;_deviance&quot; is set).</dd>
</dl><dl> 
<dt><b>&quot;_bouncescale&quot; &quot;n&quot;</b></dt> 
<dd>Scales the amount of light that is contributed by bounces. Default is 1.0, 0.0 disables bounce lighting for this light.</dd>
</dl><dl> 
<dt><b>&quot;_nostaticlight&quot; &quot;n&quot;</b></dt> 
<dd>Set to 1 to make the light compiler ignore this entity (prevents it from casting any light). e.g. could be useful with rtlights.</dd>
</dl><dl> 
<dt><b>&quot;_switchableshadow_target&quot; &quot;name&quot;</b></dt> 
<dd>Calculate lighting with and without bmodels with a &quot;targetname&quot; equal to &quot;name&quot;, and stores the resulting switchable shadow data in a light style which is stored in this light entity's &quot;style&quot; key. <p>You should give this light a <b>targetname</b> and typically set &quot;spawnflags&quot; &quot;1&quot; (start off).</p> <p>Implies <b>_nostaticlight</b> (this entity itself does not cast any light).</p> <p><b>Hint:</b></p> </dd>
</dl> <p>If your mod supports it, you should prefer to use bmodel key <b>_switchableshadow</b> to enable switchable shadows.</p><h3>Spotlights</h3>
<p>Supports all keys from Point Lights in addition to the following:</p> <dl> 
<dt><b>&quot;target&quot; &quot;name&quot;</b></dt> 
<dd>Turns the light into a spotlight, with the direction of light being towards another entity with it's &quot;targetname&quot; key set to &quot;name&quot;.</dd>
</dl><dl> 
<dt><b>&quot;mangle&quot; &quot;yaw pitch roll&quot;</b></dt> 
<dd>Turns the light into a spotlight and specifies the direction of light using yaw, pitch and roll in degrees. Yaw specifies the angle around the Z-axis from 0 to 359 degrees and pitch specifies the angle from 90 (straight up) to -90 (straight down). Roll has no effect, so use any value (e.g. 0). Often easier than the &quot;target&quot; method.</dd>
</dl><dl> 
<dt><b>&quot;angle&quot; &quot;n&quot;</b></dt> 
<dd>Specifies the angle in degrees for a spotlight cone. Default 40.</dd>
</dl><dl> 
<dt><b>&quot;_softangle&quot; &quot;n&quot;</b></dt> 
<dd>Specifies the angle in degrees for an inner spotlight cone (must be less than the &quot;angle&quot; cone. Creates a softer transition between the full brightness of the inner cone to the edge of the outer cone. Default 0 (disabled).</dd>
</dl><h3>Surface Lights</h3> <dl> 
<dt><b>&quot;_surface&quot; &quot;texturename&quot;</b></dt> 
<dd>Makes surfaces with the given texture name emit light, by using this light as a template which is copied across those surfaces. Lights are spaced about 128 units (though possibly closer due to bsp splitting) apart and positioned 2 units above the surfaces. <p>To restrict this surface light config to a subset of brushes with the &quot;texturename&quot; texture applied, see the <b>_surflight_group</b> key.</p> </dd>
</dl><dl> 
<dt><b>&quot;_surface_offset&quot; &quot;n&quot;</b></dt> 
<dd>Controls the offset lights are placed above surfaces for <b>_surface</b>. Default 2.</dd>
</dl><dl> 
<dt><b>&quot;_surface_spotlight&quot; &quot;n&quot;</b></dt> 
<dd>For a surface light template (i.e. a light with <b>_surface</b> set), setting this to &quot;1&quot; makes each instance into a spotlight, with the direction of light pointing along the surface normal. In other words, it automatically sets &quot;mangle&quot; on each of the generated lights.</dd>
</dl><dl> 
<dt><b>&quot;_surface_radiosity&quot; &quot;n&quot;</b></dt> 
<dd>Whether to use Q1-style surface subdivision (0) or Q2-style surface radiosity (1) on this light specifically. <p>Use in conjunction with <b>_surface</b>.</p> <p>The default can be changed for all surface lights in a map with worldspawn key <b>_surflight_radiosity</b>.</p> </dd>
</dl><dl> 
<dt><b>&quot;_surflight_group&quot; &quot;n&quot;</b></dt> 
<dd>Integer, default 0. <p>For use with <b>_surface</b> lights.</p> <p>Can be set to a nonzero value to restrict this surface light template to only emit from brushes with a matching <b>_surflight_group</b> value.</p> </dd>
</dl><h3>Projected Texture Lights</h3> <dl> 
<dt><b>&quot;_project_texture&quot; &quot;texture&quot;</b></dt> 
<dd>Specifies that a light should project this texture. The texture must be used in the map somewhere.</dd>
</dl>  <h3>Todo</h3>
<p>This is a qbsp limitation which could be fixed <br/> <br/> <br/> <br/> <br/> <br/>
</p> <dl> 
<dt><b>&quot;_project_mangle&quot; &quot;yaw pitch roll&quot;</b></dt> 
<dd>Specifies the yaw/pitch/roll angles for a texture projection (overriding mangle).</dd>
</dl><dl> 
<dt><b>&quot;_project_fov&quot; &quot;n&quot;</b></dt> 
<dd>Specifies the fov angle for a texture projection. Default 90.</dd>
</dl><h3>Sun Light</h3>
<p>Also called directional light. Emitted from sky faces.</p> <dl> 
<dt><b>&quot;_sun&quot; &quot;n&quot;</b></dt> 
<dd>Set to 1 to make this entity a sun, as an alternative to using the sunlight worldspawn keys.</dd>
</dl><dl> 
<dt><b>&quot;target&quot; &quot;t&quot;</b></dt> 
<dd>If the light targets an info_null entity, the direction towards that entity sets sun direction. The light itself is disabled, so it can be placed anywhere in the map.</dd>
</dl><dl> 
<dt><b>&quot;mangle&quot; &quot;yaw pitch roll&quot;</b></dt> 
<dd>Alternate way of specifying sunlight direction. <p>Equivalent to worldspawn key <b>_sunlight_mangle</b>.</p> </dd>
</dl><dl> 
<dt><b>&quot;light&quot; &quot;n&quot;</b></dt> 
<dd>Equivalent to worldspawn key <b>_sunlight</b>.</dd>
</dl><dl> 
<dt><b>&quot;_color&quot; &quot;r g b&quot;</b></dt> 
<dd>Equivalent to worldspawn key <b>_sunlight_color</b>.</dd>
</dl><dl> 
<dt><b>&quot;deviance&quot; &quot;n&quot;</b></dt> 
<dd>Equivalent to worldspawn key <b>_sunlight_penumbra</b>.</dd>
</dl><dl> 
<dt><b>&quot;_dirt&quot; &quot;n&quot;</b></dt> 
<dd>Equivalent to worldspawn key <b>_sunlight_dirt</b>.</dd>
</dl><dl> 
<dt><b>&quot;_anglescale&quot; &quot;n&quot;</b></dt> 
<dd>Equivalent to worldspawn key <b>_anglescale</b>.</dd>
</dl><dl> 
<dt><b>&quot;style&quot; &quot;n&quot;</b></dt> 
<dd>Flicker style for styled sunlight.</dd>
</dl><dl> 
<dt><b>&quot;targetname&quot; &quot;name&quot;</b></dt> 
<dd>Targetname for switchable sunlight.</dd>
</dl><dl> 
<dt><b>&quot;_suntexture&quot; &quot;texname&quot;</b></dt> 
<dd>This sunlight is only emitted from faces with this texture name. Default is to be emitted from all sky textures.</dd>
</dl><h3>Sky Light</h3>
<p>Hemisphere shaped light emitted from sky faces.</p> <dl> 
<dt><b>&quot;_sunlight2&quot; &quot;n&quot;</b></dt> 
<dd>Set to 1 to make this entity control the upper dome lighting emitted from sky faces, as an alternative to the worldspawn key <b>_sunlight2</b>. The light entity itself is disabled, so it can be placed anywhere in the map.</dd>
</dl><dl> 
<dt><b>&quot;_sunlight3&quot; &quot;n&quot;</b></dt> 
<dd>Same as <b>_sunlight2</b>, but makes this sky light come from the lower hemisphere.</dd>
</dl><dl> 
<dt><b>&quot;light&quot; &quot;n&quot;</b></dt> 
<dd>Sets the dome light brightness. Equivalent to worldspawn key <b>_sunlight2</b>.</dd>
</dl><dl> 
<dt><b>&quot;_color&quot; &quot;r g b&quot;</b></dt> 
<dd>Sets the dome light color. Equivalent to worldspawn key <b>_sunlight2_color</b>.</dd>
</dl><dl> 
<dt><b>&quot;_dirt&quot; &quot;n&quot;</b></dt> 
<dd>Equivalent to worldspawn key <b>_sunlight2_dirt</b>.</dd>
</dl><dl> 
<dt><b>&quot;_anglescale&quot; &quot;n&quot;</b></dt> 
<dd>Equivalent to worldspawn key <b>_anglescale</b>.</dd>
</dl><dl> 
<dt><b>&quot;style&quot; &quot;n&quot;</b></dt> 
<dd>Flicker style for styled sky light.</dd>
</dl><dl> 
<dt><b>&quot;targetname&quot; &quot;name&quot;</b></dt> 
<dd>Targetname for switchable skylight.</dd>
</dl><dl> 
<dt><b>&quot;_suntexture&quot; &quot;texname&quot;</b></dt> 
<dd>This sky light is only emitted from faces with this texture name. Default is to be emitted from all sky textures.</dd>
</dl><h2>LIGHTING CHANNELS</h2>
<p>Lighting channels allow custom lighting setups where certain light entities only affect certain bmodels. Useful for lighting rotators, doors, etc.</p>
<p><b>Note:</b></p> <p>Currently, bounced light, surface lights, and sunlight are always on channel 1.</p><h3>Light Keys</h3> <dl> 
<dt><b>&quot;_light_channel_mask&quot; &quot;n&quot;</b></dt> 
<dd>Mask of lighting channels that the light casts on. <p>In order for this light to cast light on a bmodel, there needs to be a least 1 bit in common between <b>_light_channel_mask</b> and the receiving bmodel's <b>_object_channel_mask</b> (i.e. the bitwise AND must be nonzero).</p> <p>Default 1.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Lightgrids only receive light channel mask 1.</p><dl> 
<dt><b>&quot;_shadow_channel_mask&quot; &quot;n&quot;</b></dt> 
<dd>This is the mask of lighting channels that will block this entity's light rays. If the the bitwise AND of this and another bmodel's <b>_object_channel_mask</b> is nonzero, the light ray is stopped. <p>This is an advanced option, for making bmodels only cast shadows for specific lights (but not others).</p> <p>Defaults to <b>_light_channel_mask</b></p> </dd>
</dl><h3>Model Keys</h3> <dl> 
<dt><b>&quot;_object_channel_mask&quot; &quot;n&quot;</b></dt> 
<dd>Mask of lighting channels that this bmodel receives light on, blocks light on, and tests for AO on. <p>Default 1.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Changing this from 1 will disable bouncing light off of this bmodel.</p><p><b>Note:</b></p> <p>Changing this from 1 implicitly enables <b>_shadow</b>.</p><p><b>Note:</b></p> <p>Changing to 2, for example, will cause the bmodel to initially be solid black. You'll need to add minlight or lights with <b>_light_channel_mask</b> <b>2</b>.</p><h2>OTHER INFORMATION</h2>
<p>The <b>\b</b> escape sequence toggles red text on/off, you can use this in any strings in the map file. e.g. <b>&quot;message&quot; &quot;Here is \bsome red</b> <b>text\b...&quot;</b></p> <h2>AUTHOR</h2>
<pre>Eric Wasylishen
Kevin Shanahan (aka Tyrann) - &lt;http://disenchant.net&gt;
David Walton (aka spike)
Based on source provided by id Software</pre>
 <h2>REPORTING BUGS</h2>
<pre>Please post bug reports at
&lt;https://github.com/ericwa/ericw-tools/issues&gt;.
Improvements to the documentation are welcome and encouraged.</pre>
 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2017 Eric Wasylishen
Copyright (C) 2013 Kevin Shanahan
Copyright (C) 1997 id Software
License GPLv2+: GNU GPL version 2 or later
&lt;&lt;http://gnu.org/licenses/gpl2.html&gt;&gt;.</pre>

<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
