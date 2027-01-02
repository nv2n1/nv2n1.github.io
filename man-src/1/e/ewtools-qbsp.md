---
title: "ewtools-qbsp(1)"
name: "ewtools-qbsp"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ewtools-qbsp/"
description: "ewtools-qbsp – Compile a Quake BSP file from a MAP source file"
---

<p>ewtools-qbsp – Compile a Quake BSP file from a MAP source file</p>
<p>qbsp - Compile a Quake BSP file from a MAP source file</p> <h2>SYNOPSIS</h2>
<pre><code>qbsp [OPTION]... SOURCFILE [DESTFILE]</code></pre><h2>DESCRIPTION</h2>
<p><b>qbsp</b> is a tool used in the creation of maps for the <b>id Software</b> game <b>Quake</b>. qbsp takes a .map file as input and produces a .bsp file playable in the Quake engine. If the <b>DESTFILE</b> argument is not supplied, the output filename will be chosen by stripping the file extension (if any) from <b>SOURCEFILE</b> and appending the .bsp extension.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-nofill</b></dt> 
<dd>Doesn't perform outside filling</dd>
</dl><dl> 
<dt><b>-filltype auto | inside | outside</b></dt> 
<dd>Whether to fill the map from the outside in (lenient), from the inside out (aggressive), or to automatically decide based on the hull being used.</dd>
</dl><dl> 
<dt><b>-filldetail [n]</b></dt> 
<dd>Whether to fill enclosed pockets of empty space surrounded by solid detail. Default is 1 (enabled).</dd>
</dl><dl> 
<dt><b>-nomerge</b></dt> 
<dd>Don't perform face merging.</dd>
</dl><dl> 
<dt><b>-noedgereuse</b></dt> 
<dd>Don't reuse edges (may be useful for debugging software rendering).</dd>
</dl><dl> 
<dt><b>-noclip</b></dt> 
<dd>Doesn't build clip hulls (only applicable for Q1-like BSP formats).</dd>
</dl><dl> 
<dt><b>-noskip</b></dt> 
<dd>Doesn't remove faces using the <b>skip</b> texture</dd>
</dl><dl> 
<dt><b>-nodetail</b></dt> 
<dd>Treat all detail brushes as structural.</dd>
</dl><dl> 
<dt><b>-onlyents</b></dt> 
<dd>Only updates .map entities</dd>
</dl><dl> 
<dt><b>-verbose</b></dt> 
 
<dt><b>-v</b></dt> 
<dd>Print out more .map information. <p>Note, this switch no longer implies <b>-loghulls</b>; use that if you want to see statistics for collision hulls.</p> </dd>
</dl><dl> 
<dt><b>-loghulls</b></dt> 
<dd>Print log output for collision hulls.</dd>
</dl><dl> 
<dt><b>-logbmodels</b></dt> 
<dd>Print log output for bmodels.</dd>
</dl><dl> 
<dt><b>-quiet</b></dt> 
 
<dt><b>-noverbose</b></dt> 
<dd>Suppress non-important messages (equivalent to <b>-nopercent</b> <b>-nostat</b> <b>-noprogress</b>).</dd>
</dl><dl> 
<dt><b>-log</b></dt> 
<dd>Write log files. Enabled by default.</dd>
</dl><dl> 
<dt><b>-nolog</b></dt> 
<dd>Don't write log files.</dd>
</dl><dl> 
<dt><b>-chop</b></dt> 
<dd>Adjust brushes to remove intersections if possible. Enabled by default.</dd>
</dl><dl> 
<dt><b>-nochop</b></dt> 
<dd>Do not chop intersecting brushes.</dd>
</dl><dl> 
<dt><b>-chopfragment</b></dt> 
<dd>Always do full fragmentation for chop.</dd>
</dl><dl> 
<dt><b>-splitsky</b></dt> 
<dd>Doesn't combine sky faces into one large face.</dd>
</dl><dl> 
<dt><b>-splitspecial</b></dt> 
<dd>Doesn't combine sky and water faces into one large face. This allows for statically lit water.</dd>
</dl><dl> 
<dt><b>-litwater</b></dt> 
 
<dt><b>-splitturb</b></dt> 
<dd>Enable lit liquids. This allows for statically lit water in compatible source ports, which still works but renders as fullbright on non-supporting source ports. The only downside is that water faces will be split up more, as per <b>-subdivide</b>. Enabled by default.</dd>
</dl><dl> 
<dt><b>-transwater</b></dt> 
<dd>In Q1 mode, compiles maps for transparent water (lets vis see through liquids). Enabled by default. Has no effect in Q2 mode, because this is controlled by the mapper in Q2.</dd>
</dl><dl> 
<dt><b>-notranswater</b></dt> 
<dd>Computes portal information for opaque water</dd>
</dl><dl> 
<dt><b>-oldaxis</b></dt> 
<dd>Use the original QBSP texture alignment algorithm. Enabled by default.</dd>
</dl><dl> 
<dt><b>-nooldaxis</b></dt> 
<dd>Use alternate texture alignment algorithm. The default is to use the original QBSP texture alignment algorithm, which required the <b>-oldaxis</b> switch in tyrutils-ericw v0.15.1 and earlier.</dd>
</dl><dl> 
<dt><b>-forcegoodtree</b></dt> 
<dd>Force use of expensive processing for SolidBSP stage. Often results in a more optimal BSP file in terms of file size, at the expense of extra processing time.</dd>
</dl><dl> 
<dt><b>-leaktest</b></dt> 
<dd>Makes it a compile error if a leak is detected.</dd>
</dl><dl> 
<dt><b>-nopercent</b></dt> 
<dd>Prevents output of percent completion information</dd>
</dl><dl> 
<dt><b>-nostat</b></dt> 
<dd>Don't output statistic messages.</dd>
</dl><dl> 
<dt><b>-noprogress</b></dt> 
<dd>Don't output progress messages.</dd>
</dl><dl> 
<dt><b>-nocolor</b></dt> 
<dd>Don't output ANSI color codes (in case the terminal doesn't recognize colors, e.g. TB).</dd>
</dl><dl> 
<dt><b>-q2bsp</b></dt> 
<dd>Target Quake II and the vanilla Q2BSP format, automatically switching to Qbism format if necessary (unless <b>-noallowupgrade</b> is specified.)</dd>
</dl><dl> 
<dt><b>-qbism</b></dt> 
<dd>Target Quake II and use Qbism's extended Quake II BSP format.</dd>
</dl><dl> 
<dt><b>-q2rtx</b></dt> 
<dd>Adjust settings to best support Q2RTX.</dd>
</dl><dl> 
<dt><b>-hexen2</b></dt> 
<dd>Generate a hexen2 bsp. This can be used in addition to <b>-bsp2</b> to avoid clipnode issues.</dd>
</dl><dl> 
<dt><b>-bsp2</b></dt> 
<dd>Create the output BSP file in BSP2 format. Allows the creation of much larger and more complex maps than the original BSP 29 format).</dd>
</dl><dl> 
<dt><b>-2psb</b></dt> 
<dd>Create the output BSP file in 2PSB format. This an earlier version of the BSP2 format, supported by the RMQ engine (and thus is also known as the BSP2rmq or RMQe bsp format). <p>Deprecated since version 1.0: Use <b>-bsp2</b> instead.</p>  </dd>
</dl><dl> 
<dt><b>-allowupgrade</b></dt> 
<dd>Allow formats to &quot;upgrade&quot; to compatible extended formats when a limit is exceeded (e.g. Quake BSP to BSP2, or Quake 2 BSP to Qbism BSP). Enabled by default.</dd>
</dl><dl> 
<dt><b>-noallowupgrade</b></dt> 
<dd>Opt out of <b>-allowupgrade</b>.</dd>
</dl><dl> 
<dt><b>-hlbsp</b></dt> 
<dd>Create the output BSP file in Half-Life's format. Note that the hull size differences prevent this from being generally usable for the vanilla quake gamecode. This cannot be used in combination with the <b>-bsp2</b> argument.</dd>
</dl><dl> 
<dt><b>-add [mapfile]</b></dt> 
<dd>The given map file will be appended to the base map.</dd>
</dl><dl> 
<dt><b>-leakdist [n]</b></dt> 
<dd>Space between leakfile points (default 0, which does not write any inbetween points)</dd>
</dl><dl> 
<dt><b>-subdivide [n]</b></dt> 
<dd>Use different texture subdivision (default 240). Lower values will harm framerates. Higher values may not be supported. DP+FTEQW+QSS support up to 4080 (unless lightmap scaling is in use), but such values will cause other engines to crash-to-console. Use zero to specify no subdivision.</dd>
</dl><dl> 
<dt><b>-nosubdivide</b></dt> 
<dd>Disable subdivision. Requires a compatible source port. See also <b>-subdivide</b>.</dd>
</dl><dl> 
<dt><b>-lmscale n</b></dt> 
<dd>Change global lmscale (force <b>_lmscale</b> key on all entities). Outputs the LMSCALE BSPX lump.</dd>
</dl><dl> 
<dt><b>-software</b></dt> 
<dd>Change settings to allow for (or make adjustments to optimize for the lack of) software support.</dd>
</dl><dl> 
<dt><b>-nosoftware</b></dt> 
<dd>Explicitly drop support for software renderers.</dd>
</dl><dl> 
<dt><b>-wadpath &lt;dir&gt;</b></dt> 
<dd>Search this directory for wad files (default is cwd). Multiple <b>-wadpath</b> args may be used. This argument is ignored for wads specified using an absolute path.</dd>
</dl><dl> 
<dt><b>-xwadpath &lt;dir&gt;</b></dt> 
<dd>Like <b>-wadpath</b>, except textures found using the specified path will NOT be embedded into the bsp (equivelent to <b>-notex</b>, but for only textures from specific wads). You should use this for wads like halflife's standard wad files, but q1bsps require an engine extension and players are not nearly as likely to have the same wad version.</dd>
</dl><dl> 
<dt><b>-path &quot;/path/to/folder&quot; &lt;multiple allowed&gt;</b></dt> 
<dd>Additional paths or archives to add to the search path, mostly for loose files.</dd>
</dl><dl> 
<dt><b>-defaultpaths</b></dt> 
<dd>Whether the compiler should attempt to automatically derive game/base paths for games that support it. Enabled by default.</dd>
</dl><dl> 
<dt><b>-nodefaultpaths</b></dt> 
<dd>Opt out of <b>-defaultpaths</b>.</dd>
</dl><dl> 
<dt><b>-oldrottex</b></dt> 
<dd>Use old method of texturing rotate_ brushes where the mapper aligns textures for the object at (0 0 0).</dd>
</dl><dl> 
<dt><b>-midsplitsurffraction n</b></dt> 
<dd>If 0 (default), use <b>-maxnodesize</b> for deciding when to switch to midsplit bsp heuristic. <p>If 0 &lt; midsplitSurfFraction &lt;= 1, switch to midsplit if the node contains more than this fraction of the model's total surfaces. Try 0.15 to 0.5. Works better than maxNodeSize for maps with a 3D skybox (e.g. +-128K unit maps)</p> </dd>
</dl><dl> 
<dt><b>-midsplitbrushfraction n</b></dt> 
<dd>Switch to cheaper BSP partitioning test if a node contains this % of brushes in the map.</dd>
</dl><dl> 
<dt><b>-maxnodesize [n]</b></dt> 
<dd>Switch to the cheap spatial subdivion bsp heuristic when splitting nodes of this size (in any dimension). This gives much faster qbsp processing times on large maps and should generate better bsp trees as well. From txqbsp-xt, thanks rebb. (default 1024, 0 to disable)</dd>
</dl><dl> 
<dt><b>-wrbrushes</b></dt> 
 
<dt><b>-bspx</b></dt> 
<dd>Includes a list of brushes for brush-based collision. This allows for arbitrary collision sizes in engines that support it, currently only FTEQW.</dd>
</dl><dl> 
<dt><b>-wrbrushesonly</b></dt> 
 
<dt><b>-bspxonly</b></dt> 
<dd><b>-wrbrushes</b> combined with <b>-noclip</b> argument. This is NOT backwards compatible.</dd>
</dl><dl> 
<dt><b>-bmodelcontents</b></dt> 
<dd>Allow bmodels to have contents other than &quot;solid&quot; in Q1 based games, e.g. water in a func_door. This is supported in FTEQW; in winquake, the bmodel will have no collision. <p>Q2 supports this feature natively and this option has no effect.</p> </dd>
</dl><dl> 
<dt><b>-notriggermodels</b></dt> 
<dd>For supported game code only: triggers will not write a model out, and will instead just write out their mins/maxs.</dd>
</dl><dl> 
<dt><b>-notex</b></dt> 
<dd>Write only placeholder textures, to depend upon replacements. This avoids inclusion of third-party copyrighted images inside your maps, but is not backwards compatible but will work in FTEQW and QSS. <p>Note that the textures still need to be available to qbsp.</p> <p>Technical details: <b>LUMP_TEXTURES</b> is still written, but each texture within is the <b>dmiptex_t</b> header only (with no texture data following), with <b>offsets</b> all set to 0.</p> <p>This only has effect in Q1 family games.</p> </dd>
</dl><dl> 
<dt><b>-missing_textures_as_zero_size</b></dt> 
<dd>Writes missing textures (i.e. ones that qbsp can't find) as 0x0 placeholders. <p>This is not backwards compatible and will produce .bsp's that crash unsupporting engines. However, it can be useful when you want to run qbsp + light on a map that you are missing the corresponding .wad for.</p> <p>This only has effect in Q1 family games.</p> </dd>
</dl><dl> 
<dt><b>-notjunc</b></dt> 
<dd>Alias for <b>-tjunc none</b></dd>
</dl><dl> 
<dt><b>-tjunc mwt | none | retopologize | rotate</b></dt> 
<dd>T-junction fix level:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>Don't attempt to fix T-junctions. This is only for engines or formats that prefer micro-cracks over degenerate triangles. If you don't know what that means, don't set this.</dd> 
<dt><b>rotate</b></dt> 
<dd>Allow faces' vertices to be rotated to prevent zero-area triangles.</dd> 
<dt><b>retopologize</b></dt> 
<dd>If a face still has zero-area triangles, allow it to be re-topologized by splitting it into multiple fans.</dd> 
<dt><b>mwt</b></dt> 
<dd>Attempt to triangulate faces (along with their T-junction fixes) using a MWT &lt;https://en.wikipedia.org/wiki/Minimum-weight_triangulation&gt; first, only falling back to the prior two steps if it fails.</dd>
</dl>
<dl> 
<dt><b>-noextendedsurfflags</b></dt> 
<dd>Don't write .texinfo file, even if it would normally be needed (debug)</dd>
</dl><dl> 
<dt><b>-omitdetail</b></dt> 
<dd>Detail brushes are omitted from the compile.</dd>
</dl><dl> 
<dt><b>-omitdetailwall</b></dt> 
<dd><b>func_detail_wall</b> brushes are omitted from the compile.</dd>
</dl><dl> 
<dt><b>-omitdetailillusionary</b></dt> 
<dd><b>func_detail_illusionary</b> brushes are omitted from the compile.</dd>
</dl><dl> 
<dt><b>-omitdetailfence</b></dt> 
<dd><b>func_detail_fence</b> brushes are omitted from the compile.</dd>
</dl><dl> 
<dt><b>-convert &lt;fmt&gt;</b></dt> 
<dd>Convert a .MAP to a different .MAP format. fmt can be:</dd>
</dl> <dl> 
<dt><b>quake</b></dt> 
<dd>Q1 vanilla map format.</dd> 
<dt><b>quake2</b></dt> 
<dd>Q2 vanilla map format.</dd> 
<dt><b>valve</b></dt> 
<dd>Valve 220 map format.</dd> 
<dt><b>bp</b></dt> 
<dd>Brush Primitives format.</dd>
</dl>
<p>Conversions to &quot;quake&quot; or &quot;quake2&quot; format may not be able to match the texture alignment in the source map, other conversions are lossless. The converted map is saved to &lt;source map name&gt;-&lt;fmt&gt;.map.</p><dl> 
<dt><b>-includeskip</b></dt> 
<dd>Emit skip/nodraw faces (default is to discard them). Mainly for Q2RTX.</dd>
</dl><dl> 
<dt><b>-threads n</b></dt> 
<dd>Set number of threads to use. By default, qbsp will attempt to use all available hardware threads.</dd>
</dl><dl> 
<dt><b>-lowpriority</b></dt> 
<dd>Run in a lower priority, to free up headroom for other processes. Enabled by default.</dd>
</dl><dl> 
<dt><b>-aliasdef &lt;aliases.def&gt; [...]</b></dt> 
<dd>Adds alias definition files, which can transform entities in the .map into other entities. <p>For example, given this alias definition file:</p> <p>aliases.def</p> </dd>
</dl> 
<pre>misc_torch1 // source classname
{
&quot;classname&quot; &quot;misc_model&quot; // classname to transform into
&quot;model&quot; &quot;torch1.mdl&quot;
}
misc_torch2
{
&quot;classname&quot; &quot;misc_model&quot;
&quot;model&quot; &quot;torch2.mdl&quot;
}
</pre>
<p>and an input map file:</p> 
<pre>{
&quot;classname&quot; &quot;misc_torch1&quot;
&quot;model&quot; &quot;override.mdl&quot;
}
{
&quot;classname&quot; &quot;misc_torch2&quot;
}
</pre>
<p>the following will be output in the .bsp's entity lump:</p> 
<pre>{
&quot;classname&quot; &quot;misc_model&quot;
&quot;model&quot; &quot;override.mdl&quot; // key/value from map takes precedence
}
{
&quot;classname&quot; &quot;misc_model&quot;
&quot;model&quot; &quot;torch2.mdl&quot; // key/value from alias file
}
</pre>
<dl> 
<dt><b>-texturedefs &quot;path/to/file.def&quot; &lt;multiple allowed&gt;</b></dt> 
<dd>Path to a texture definition file, which can transform textures in the .map into other textures.</dd>
</dl><dl> 
<dt><b>-epsilon n</b></dt> 
<dd>Customize epsilon value for point-on-plane checks.</dd>
</dl><dl> 
<dt><b>-microvolume n</b></dt> 
<dd>Microbrush volume.</dd>
</dl><dl> 
<dt><b>-outsidedebug</b></dt> 
<dd>Write a .map after outside filling showing non-visible brush sides.</dd>
</dl><dl> 
<dt><b>-debugchop</b></dt> 
<dd>Write a .map after ChopBrushes.</dd>
</dl><dl> 
<dt><b>-debugleak</b></dt> 
<dd>Write more diagnostic files for debugging leaks.</dd>
</dl><dl> 
<dt><b>-debugbspbrushes</b></dt> 
<dd>Save bsp brushes after BrushBSP to a .map, for visualizing BSP splits.</dd>
</dl><dl> 
<dt><b>-debugleafvolumes</b></dt> 
<dd>Save bsp leaf volumes after BrushBSP to a .map, for visualizing BSP splits.</dd>
</dl><dl> 
<dt><b>-debugexpand [single hull index] or [mins_x mins_y mins_z maxs_x maxs_y maxs_z]</b></dt> 
<dd>Write expanded hull .map for debugging/inspecting hulls/brush bevelling.</dd>
</dl><dl> 
<dt><b>-keepprt</b></dt> 
<dd>Avoid deleting the .prt file on leaking maps.</dd>
</dl><dl> 
<dt><b>-maxedges n</b></dt> 
<dd>The max number of edges/vertices on a single face before it is split into another face. 0 means unlimited. <p>Default is 0 for Q2, and 64 for Q1.</p> </dd>
</dl><dl> 
<dt><b>-worldextent n</b></dt> 
<dd>Explicitly provide world extents; 0 will auto-detect. Default 0.</dd>
</dl><dl> 
<dt><b>-forceprt1</b></dt> 
<dd>Force a PRT1 output file even if PRT2 is required for vis.</dd>
</dl><dl> 
<dt><b>-objexport</b></dt> 
<dd>Export the map file as .OBJ models during various compilation phases.</dd>
</dl><h2>GAME PATH SPECIFICATION</h2>
<p>To compile a Q2 map, the compilers usually need to be able to locate an installation of the game. e.g. the .map might reference a texture name like <b>e1u1/clip</b>, but qbsp needs to open the corresponding .wal file to look up the content/surface flags (playerclip, etc.) which are then written to the .bsp.</p>
<p>We use the terminology:</p> <dl> 
<dt><b>basedir</b></dt> 
<dd>The directory containing the base game (e.g. <b>id1</b> or <b>baseq2</b>). Can be an absolute path, e.g. <b>c:/quake2/baseq2</b> or <b>c:/quake/id1</b>.</dd> 
<dt><b>gamedir</b></dt> 
<dd>Optional mod directory, e.g. <b>ad</b> or <b>c:/quake/ad</b>. If a gamedir is specified it will be added to the search path at a higher priority than the basedir.</dd>
</dl><p>The common cases are:</p> <ul> <li>place your .map in <b>&lt;quake2&gt;/baseq2/maps</b> and compile it there, qbsp will auto detect the basedir/gamedir.</li> <li>for compiling a .map located elsewhere, use e.g.:</li>
</ul> 
<pre>qbsp -basedir &quot;c:/quake2/baseq2&quot; input.map
</pre>
<p>or</p> 
<pre>qbsp -basedir &quot;c:/quake2/baseq2&quot; -gamedir mymod input.map
</pre>
<dl> 
<dt><b>-gamedir &quot;relative/path&quot; or &quot;C:/absolute/path&quot;</b></dt> 
<dd>Override the default mod base directory. if this is not set, or if it is relative, it will be derived from the input file or the basedir if specified.</dd>
</dl><dl> 
<dt><b>-basedir &quot;relative/path&quot; or &quot;C:/absolute/path&quot;</b></dt> 
<dd>Override the default game base directory. if this is not set, or if it is relative, it will be derived from the input file or the gamedir if specified.</dd>
</dl><dl> 
<dt><b>-filepriority archive | loose</b></dt> 
<dd>Which types of archives (folders/loose files or packed archives) are higher priority and chosen first for path searching.</dd>
</dl><h2>SPECIAL TEXTURE NAMES</h2>
<p>The contents inside a brush depend on the texture name(s) assigned to it.</p>
<p>By default brush contents are solid unless they have a special name. All faces of a brush must have textures which indicate the same contents. Mixed content types will cause qbsp to print an error and exit.</p> <dl> 
<dt><b>*slime</b></dt> 
 
<dt><b>*lava</b></dt> 
 
<dt><b>*</b></dt> 
<dd>In all Q1-like games, names beginning with an asterisk are liquids. A prefix of <b>*slime</b> indicates slime, <b>*lava</b> is for lava, and anything else beginning with <b>*</b> will have contents as water.</dd>
</dl><dl> 
<dt><b>skip</b></dt> 
<dd>Any surfaces assigned a texture name of <i>skip</i> will be compiled into the bsp as invisible surfaces. Solid surfaces will still be solid (e.g. the play can't walk or shoot through them) but they will not be drawn. Water, slime and lava surfaces can be made invisible using the texture names <i>*waterskip</i>, <i>*slimeskip</i> and <i>*lavaskip</i> respectively.</dd>
</dl><dl> 
<dt><b>hint</b></dt> 
<dd>Hint surfaces cause a bsp split and portal to be generated the on the surface plane, after which they are removed from the final bsp - they are neither visible, nor structural. Strategic placement of hint surfaces can be used by a map author to optimise the PVS calculations so as to limit overdraw by the engine (see also: <b>vis</b>(1)). <p>Use a texture with the name <i>hintskip</i> on any surfaces of a hint brush which you don't want to generate bsp splits or portals. All surfaces of a hint brush must use either the <i>hint</i> or <i>hintskip</i> texture name.</p> </dd>
</dl><dl> 
<dt><b>origin</b></dt> 
<dd>An origin brush (all faces textured with &quot;origin&quot;) can be added to a brush entity (but not detail or compiler-internal entities like func_group). Doing so causes all of the brushes in the brush entitiy to be translated so the center of the origin brush lines up with 0 0 0. The entity key &quot;origin&quot; is then automatically set on the brush entity to the original cooridnates of the center of the &quot;origin&quot; brush before it was translated to 0 0 0. <p>In Hexen 2, origin brushes are the native way of marking the center point of the rotation axis for rotating entities.</p> <p>In Quake, origin brushes can be used to make some map hacks easier to set up that would otherwise require placing brushes at the world origin and entering an &quot;origin&quot; value by hand.</p> <p>Note that, unlike the Hipnotic rotation support in QBSP, using origin brushes does not cause the model bounds to be expanded. (With Hipnotic rotation this was to ensure that the model is not vis culled, regardless of its rotated angle.) Origin brushes are useful for more than just rotation, and doing this bounds expansion would break some use cases, so if you're going to rotate a model with an origin brush you might need to expand the bounds of it a bit using clip brushes so it doesn't get vis culled.</p> </dd>
</dl><h3>Half-Life BSP Specific</h3>
<p>If <b>-hlbsp</b> is in use, the following exta texture prefixes are recognized:</p> <dl> 
<dt><b>!slime</b></dt> 
 
<dt><b>!lava</b></dt> 
 
<dt><b>!</b></dt> 
<dd>These act the same as names beginning with <b>*</b> and create liquids.</dd>
</dl><dl> 
<dt><b>!cur_0</b></dt> 
 
<dt><b>!cur_90</b></dt> 
 
<dt><b>!cur_180</b></dt> 
 
<dt><b>!cur_270</b></dt> 
 
<dt><b>!cur_up</b></dt> 
 
<dt><b>!cur_dwn</b></dt> 
<dd>These prefixes generate water with the given current direction: <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Content type</td> <td>Value</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">CONTENTS_CURRENT_0</td> <td>-9</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">CONTENTS_CURRENT_90</td> <td>-10</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">CONTENTS_CURRENT_180</td> <td>-11</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">CONTENTS_CURRENT_270</td> <td>-12</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">CONTENTS_CURRENT_UP</td> <td>-13</td> </tr> <tr> <td style="border-right-style: solid;">CONTENTS_CURRENT_DOWN</td> <td>-14</td> </tr> </table> <p>During the BSP process, they act like water with extra modifier flags.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Different from the vanilla HL compiler, we don't generate faces between different <b>CONTENTS_CURRENT_*</b> textured volumes.</p><h2>EXTERNAL MAP PREFAB SUPPORT</h2>
<p>This qbsp has a prefab system using a point entity named &quot;misc_external_map&quot;. The idea is, each &quot;misc_external_map&quot; imports brushes from an external .map file, applies rotations specified by the &quot;_external_map_angles&quot; key, then translates them to the &quot;origin&quot; key of the &quot;misc_external_map&quot; entity. Finally, the classname of the &quot;misc_external_map&quot; is switched to the one provided by the mapper in the &quot;_external_map_classname&quot; key. (The &quot;origin&quot; key is also cleared to &quot;0 0 0&quot; before saving the .bsp).</p>
<p>The external .map file should consist of worldspawn brushes only, although you can use func_group for editing convenience. Brush entities are merged with the worldspawn brushes during import. All worldspawn keys, and any point entities are ignored. Currently, this means that the &quot;wad&quot; key is not handled, so you need to add any texture wads required by the external .map file to your main map.</p>
<p>Note that you can set other entity keys on the &quot;misc_external_map&quot; to configure the final entity type. e.g. if you set &quot;_external_map_classname&quot; to &quot;func_door&quot;, you can also set a &quot;targetname&quot; key on the &quot;misc_external_map&quot;, or any other keys for &quot;func_door&quot;.</p> <dl> 
<dt><b>_external_map</b></dt> 
<dd>Specifies the filename of the .map to import.</dd>
</dl><dl> 
<dt><b>_external_map_classname</b></dt> 
<dd>What entity you want the external map to turn in to. You can use internal qbsp entity types such as <b>func_detail</b>, or a regular bmodel classname like &quot;func_wall&quot; or &quot;func_door&quot;.</dd>
</dl><dl> 
<dt><b>_external_map_angles</b></dt> 
<dd>Rotation for the prefab, &quot;pitch yaw roll&quot; format. Assuming the exernal map is facing the +X axis, positive pitch is down. Yaw of 180, for example, would rotate it to face -X.</dd>
</dl><dl> 
<dt><b>_external_map_angle</b></dt> 
<dd>Short version of <b>_external_map_angles</b> for when you want to specify just a yaw rotation.</dd>
</dl><dl> 
<dt><b>_external_map_scale</b></dt> 
<dd>Scale factor for the prefab, defaults to 1. Either specify a single value or three scales, &quot;x y z&quot;.</dd>
</dl><h2>DETAIL BRUSH SUPPORT</h2>
<p>This version of qbsp supports detail brushes which are similar in concept to Quake 2's detail brushes. They don't seal the map (previous versions did).</p>
<p>To be compatible with existing Quake 1 mapping tools, detail brushes can be added by creating an entity with classname &quot;func_detail&quot;. When qbsp reads the map file, it will add any brushes included in a func_detail entity into the worldspawn as details and remove the func_detail entity. Any number of func_detail entities can be used (useful for grouping) and all included brushes will be added to the worldspawn.</p>
<p>Here is an example entity definition suitable to add the the .QC files used by BSP Editor:</p> 
<pre>/*QUAKED func_detail (0.5 0.5 0.9) ?
Detail brushes add visual details to
the world, but do not block visibility.
func_detail entities are merged into
the worldspawn entity by the qbsp compiler
and do not appear as separate entities in
the compiled bsp.
*/
</pre>
<p>For WorldCraft in .FGD format (untested):</p> 
<pre>@SolidClass color(128 128 230) = func_detail: &quot;Detail&quot; []
</pre>
<p>For Radiant in .ENT format:</p> 
<pre>&lt;group name=&quot;func_detail&quot; color=&quot;0 .5 .8&quot;&gt;
Detail brushes add visual details to the world, but do not
block visibility. func_detail entities are merged into the
worldspawn entity by the qbsp compiler and do not appear as
separate entities in the compiled bsp.
&lt;/group&gt;
</pre>
<p>What should be written to the .map file is a simple entity with one or more brushes. E.g.:</p> 
<pre>{
&quot;classname&quot; &quot;func_detail&quot;
{
( -176  80  0 ) ( -208  80  0 ) ( -208  48  0 ) COP1_1 0 0 0 1.0 1.0
( -192 -80 64 ) ( -208 -80  0 ) ( -192 -64 64 ) COP1_1 0 0 0 1.0 1.0
( -176 -80  0 ) ( -192 -80 64 ) ( -176 -64  0 ) COP1_1 0 0 0 1.0 1.0
( -16   48  0 ) (  -16  64 64 ) (    0  48  0 ) COP1_1 0 0 0 1.0 1.0
( -16   64 64 ) (  -16  80  0 ) (    0  64 64 ) COP1_1 0 0 0 1.0 1.0
}
}
</pre>
<p>When qbsp detects detail brushes, it outputs a modified portal file format with the header PRT2 (default is PRT1). This portal file contains extra information needed by vis to compute the potentially visible set (PVS) for the map/bsp. So you will also need a vis util capable of processing the PRT2 file format.</p> <h2>COMPILER-INTERNAL BMODELS</h2> <dl> 
<dt><b>func_group</b></dt> 
<dd>Bmodel that has no effect; qbsp moves the brushes back into the worldspawn entity. <p>The usefulness comes from the ability to set Model Entity Keys on the brushes inside the func_group.</p> </dd>
</dl><dl> 
<dt><b>func_detail</b></dt> 
<dd>Solid detail. Can't be seen inside, splits world faces. Doesn't seal map.</dd>
</dl><dl> 
<dt><b>func_detail_illusionary</b></dt> 
<dd>func_detail variant with no collision (players / monsters / gunfire) and doesn't split world faces. Doesn't cast shadows unless enabled with <b>_shadow</b> &quot;1&quot;. Useful for hanging vines. Still creates BSP leafs, which is unavoidable without a new .bsp file format. <p>Intersecting func_detail_illusionary brushes don't clip each other; this is intended to make trees/shrubs/foliage easier with <b>_mirrorinside</b> &quot;1&quot;.</p> </dd>
</dl><dl> 
<dt><b>func_detail_wall</b></dt> 
<dd>func_detail variant that doesn't split world faces. Useful for when you want a decoration touching a floor or wall to not split the floor/wall faces (you'll get some overdraw instead.) If it completely covers up a world face, that face will get clipped away, so it's not suitable for fence textures; see func_detail_fence instead. <p>Intersecting func_detail_wall brushes don't clip each other.</p> </dd>
</dl><dl> 
<dt><b>func_detail_fence</b></dt> 
<dd>Similar to <b>func_detail_wall</b> except it's suitable for fence textures, never clips away world faces. Useful for fences, grates, etc., that are solid and block gunfire. <p>Intersecting func_detail_fence brushes don't clip each other.</p> </dd>
</dl><h2>MODEL ENTITY KEYS</h2> <dl> 
<dt><b>&quot;_lmscale&quot; &quot;n&quot;</b></dt> 
<dd>Generates an LMSHIFT bspx lump for use by a light util. Note that both scaled and unscaled lighting will normally be used.</dd>
</dl>  <h2>Todo</h2>
<p>This is broken since 2.0.0-alpha1 <br/> <br/> <br/> <br/> <br/> <br/>
</p> <dl> 
<dt><b>&quot;_mirrorinside&quot; &quot;n&quot;</b></dt> 
<dd>Set to 1 to save mirrored inside faces for bmodels, so when the player view is inside the bmodel, they will still see the faces. (e.g. for func_water, func_illusionary, <b>func_detail_illusionary</b>, <b>func_detail_fence</b>, etc.)</dd>
</dl><dl> 
<dt><b>&quot;_chop_order&quot; &quot;n&quot;</b></dt> 
<dd>Override the order of brushes in the map file, which affects which face &quot;wins&quot; in the CSG phase when there are multiple overlapping coplanar brushes. Provided since most .map editors don't directly expose the brush order. <p>All brushes are initially 0; setting this to 1 would make a brush appear after anything in the map file, and so clip away coplanar faces from other brushes.</p> <p>For example, you could make a <b>func_group</b> with &quot;_chop_order&quot; &quot;1&quot;, and apply it to a light fixture which is coplanar with a floor or ceiling, to ensure the light fixture is visible in-game, without going to the trouble of cutting a hole in the floor/ceiling for it.</p> </dd>
</dl><dl> 
<dt><b>&quot;_hulls&quot; &quot;n&quot;</b></dt> 
<dd>Bitmap (&quot;Flags&quot; type in FGD) that selects for which hulls collision data will be generated. eg. a decimal value of 11 (0b1011) would generate hull 0, hull 1, and hull 3. Faces are computed using data from hull 0, not generating this hull will prevent a bmodel from being rendered, acting as a CLIP brush only active for the specified hulls. <p>Defaults to 0 which will generate clipnodes for all hulls.</p> </dd>
</dl><dl> 
<dt><b>&quot;_chop&quot; &quot;n&quot;</b></dt> 
<dd>Set to 0 to prevent these brushes from being chopped; this is an alias for setting <b>_chop_order</b> to 1. <p>Deprecated since version 2.0.0: Prefer the more flexible <b>_chop_order</b> instead.</p>  </dd>
</dl><dl> 
<dt><b>&quot;_noclipfaces&quot; &quot;n&quot;</b></dt> 
<dd>Set to 1 to suppress the usual qbsp behaviour where two touching brushes of the same content type will have the touching portion clipped away. <p>This is useful for things that can be seen inside, such as <b>func_detail_illusionary</b>, <b>func_detail_fence</b>, liquids, bmodels, etc.</p> <p>Behaviour is unspecified for coplanar faces; in 0.18 it caused z-fighting, and in 2.0.0-alpha it doesn't currently.</p> </dd>
</dl><h2>OTHER SPECIAL-PURPOSE ENTITIES</h2> <dl> 
<dt><b>func_illusionary_visblocker</b></dt> 
<dd>For creating vis-blocking illusionary brushes (similar to <b>func_detail_illusionary</b> or &quot;func_illusionary&quot;. The player can walk through them.) This gives the same effect as water brushes when the <b>-notranswater</b> flag is used, except the interior of these brushes are saved as CONTENTS_EMPTY. One thing to be aware of is, if the player's view is very close to the faces of these brushes, they might be able to see into the void (depending on the engine). Fitzquake family engines have a workaround for this that is enabled if the brushes are textured with a water texture (&quot;*&quot; prefix).</dd>
</dl><h2>MAP COMPATIBILITY</h2>
<p>In addition to standard Quake 1 .map files, ericw-tools QBSP is compatible with:</p> <ul> <li>Floating point brush coordinates and texture alignments</li> <li>Valve's 220 map format as produced by the <i>Hammer</i> editor</li> <li>Extended texture positioning as supported by the <i>QuArK</i> editor</li> <li>Standard Quake 2 map format (leading paths in texture names are stripped and any extra surface properties are ignored)</li> <li>Brush Primitives produce by Radiant editors (normally a Quake 3 format)</li>
</ul><h2>METADATA FORMATS</h2> <h3>.wal_json</h3>
<p>For Q2 mapping, .wal textures contain metadata specifying the texture's content flags, surface flags, and &quot;value&quot;, which are used if the mapper doesn't override them in the .map file. For example, a lava texture can default to emitting light, having a lava content type, and having a surface warp effect.</p>
<p>The final values get baked into the .bsp and so game engine doesn't need the metadata for anything.</p>
<p>For increased flexibility, we support a JSON metadata format, which can override the .wal's metadata or provide it when using image format like .tga instead of .wal.</p>
<p>To use a .wal_json file, place it in the same directory where the .wal would be, e.g. <b>baseq2/textures/e1u1/water.wal_json</b> would correspond to: <b>baseq2/textures/e1u1/water.png</b>.</p>
<p>All of the values are optional.</p> 
<pre>{
    // valid instances of &quot;contents&quot;; either:
    // - a case-insensitive string containing the textual representation
    //   of the content type
    // - a number
    // - an array of the two above, which will be OR'd together
    &quot;contents&quot;: [ &quot;SOLID&quot;, 8 ],
    &quot;contents&quot;: 24,
    &quot;contents&quot;: &quot;SOLID&quot;,
    // valid instances of &quot;flags&quot;; either:
    // - a case-insensitive string containing the textual representation
    //   of the surface flags
    // - a number
    // - an array of the two above, which will be OR'd together
    &quot;flags&quot;: [ &quot;SKY&quot;, 16 ],
    &quot;flags&quot;: 24,
    &quot;flags&quot;: &quot;SKY&quot;,
    // &quot;value&quot; must be an integer
    &quot;value&quot;: 1234,
    // &quot;animation&quot; must be the name of the next texture in
    // the chain.
    &quot;animation&quot;: &quot;e1u1/comp2&quot;,
    // width/height are allowed to be supplied in order to
    // have the editor treat the surface as if its dimensions
    // are these rather than the ones pulled in from the image
    // itself. they must be integers.
    &quot;width&quot;: 64,
    &quot;height&quot;: 64,
    // color to use for lighting bounces. if specified, this
    // is used instead of averaging the pixels of the image.
    &quot;color&quot;: [255, 128, 64]
}
</pre>
<h2>AUTHOR</h2>
<pre>Eric Wasylishen
Kevin Shanahan (aka Tyrann) - &lt;http://disenchant.net&gt;
Based on source provided by id Software and Greg Lewis</pre>
 <h2>REPORTING BUGS</h2>
<pre>Please post bug reports at
&lt;https://github.com/ericwa/ericw-tools/issues&gt;.
Improvements to the documentation are welcome and encouraged.</pre>
 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2017 Eric Wasylishen
Copyright (C) 2013 Kevin Shanahan
Copyright (C) 1997 Greg Lewis
Copyright (C) 1997 id Software
License GPLv2+: GNU GPL version 2 or later
&lt;&lt;http://gnu.org/licenses/gpl2.html&gt;&gt;.</pre>

<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
