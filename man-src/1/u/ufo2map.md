---
title: "ufo2map(1)"
name: "ufo2map"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ufo2map/"
description: "ufo2map – UFO: Alien Invasion map compiler"
---

<p>ufo2map – UFO: Alien Invasion map compiler</p> <h2>SYNOPSIS</h2>
<pre><code>ufo2map &lt;param1 &lt;subparam1&gt; &lt;subparam2&gt; &lt;...&gt;&gt; &lt;param2&gt; &lt;...&gt; [map]</code></pre><h2>DESCRIPTION</h2>
<p>This is the UFO: AI map compiler.</p> <h2>OPTIONS</h2> <h3>General options:</h3>
<dl> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>: print (this) help and exit</dd> 
<dt><b>-nice</b> &lt;prio&gt;</dt> 
<dd>: priority level [unix nice level from <b>-20</b> to 19 where 19 is the lowest priority]</dd> 
<dt><b>-nofootstep</b></dt> 
<dd>: don't generate a footstep file</dd> 
<dt><b>-tracefile</b></dt> 
<dd>: generate two csv files describing the floors and walls found by the trace functions</dd> 
<dt><b>-debugfile</b> (TODO)</dt> 
<dd>: generate a trace debug file. The client can load the file to highlight map obstructions</dd> 
<dt><b>-stats</b> <b>--statistics</b></dt> 
<dd>: print statistics and quit. may be used with <b>-check</b> or <b>-fix</b></dd> 
<dt><b>-v</b> <b>--verbosity</b> &lt;int&gt;</dt> 
<dd>: set verbosity. higher &lt;int&gt; gives more output if it is required, this should be the first option 0 - no stdout, 1 - only check/fix messages, 2 - (compile) only mapname 2 - (check/fix) mapname if findings, 4 - normal output, 5 - extra output, 6 - dump (a lot extra from BSPing)</dd> 
<dt><b>-V</b> <b>--version</b></dt> 
<dd>: return Version and Revision level</dd> 
<dt><b>-material</b></dt> 
<dd>: generate a material (.mat) file, do not proceed to compilation</dd>
</dl> <h3>Lighting options:</h3>
<dl> 
<dt><b>-extra</b></dt> 
<dd>: extra light samples</dd> 
<dt><b>-nolighting</b> TYPE</dt> 
<dd>: don't perform the lighting calculations, where TYPE is one of day, night, all default is all</dd> 
<dt><b>-quant</b></dt> 
<dd>: lightquant - lightmap resolution downscale (e.g. 4 = 1 &lt;&lt; 4) (values between 1 and 6)</dd> 
<dt><b>-scale</b></dt> 
<dd>: global light scale factor</dd> 
<dt><b>-saturation</b></dt> 
<dd>: saturation factor (e.g. 1.5 - default is 1.0)</dd> 
<dt><b>-contrast</b></dt> 
<dd>: contrast factor (e.g. 1.05, default is 1.0)</dd> 
<dt><b>-t</b> <b>--threads</b></dt> 
<dd>: thread amount</dd>
</dl> <h3>Binary space partitioning (BSPing) options:</h3>
<dl> 
<dt><b>-block</b> &lt;xl&gt; &lt;yl&gt;</dt> 
<dd>:</dd>
</dl>
<p><b>-blocks</b> &lt;xl&gt; &lt;yl&gt; &lt;xh&gt; &lt;yh&gt;:</p>
<dl> 
<dt><b>-subdivide</b></dt> 
<dd>: subdivide brushes for better light effects (but higher polycount)</dd> 
<dt><b>-surface</b></dt> 
<dd>: surface light scaling (float value)</dd> 
<dt><b>-entity</b></dt> 
<dd>: entity light scaling (float value)</dd> 
<dt><b>-fulldetail</b></dt> 
<dd>: don't treat details (and trans surfaces) as details</dd> 
<dt><b>-info</b></dt> 
<dd>: print bsp file info</dd> 
<dt><b>-micro</b> &lt;float&gt;</dt> 
<dd>: warn if a brush has a volume lower than the specified float. brushes are tested after CSG.</dd> 
<dt><b>-nobackclip</b></dt> 
<dd>: draw downward pointing faces. (so actors cannot see up through floors in first person view). default is to set SURF_NODRAW to downard faces.</dd> 
<dt><b>-nocsg</b></dt> 
<dd>:</dd> 
<dt><b>-gamedir</b></dt> 
<dd>: Add another game dir to the search directories</dd> 
<dt><b>-nodetail</b></dt> 
<dd>: skip detail brushes</dd> 
<dt><b>-nomerge</b></dt> 
<dd>: skip node face merging</dd> 
<dt><b>-noprune</b></dt> 
<dd>: don't prune (or cut) nodes</dd> 
<dt><b>-noshare</b></dt> 
<dd>:</dd> 
<dt><b>-notjunc</b></dt> 
<dd>:</dd> 
<dt><b>-nowater</b></dt> 
<dd>: skip water brushes in compilation</dd> 
<dt><b>-noweld</b></dt> 
<dd>:</dd> 
<dt><b>-onlyents</b></dt> 
<dd>: modify existing bsp file with entities from map file</dd> 
<dt><b>-exportlightmaps</b></dt> 
<dd>: write lightmaps into tga images</dd> 
<dt><b>-verboseentities</b></dt> 
<dd>: also be verbose about submodels (entities)</dd>
</dl> <h3>Mapping options:</h3>
<dl> 
 
<dd>These options operate on map file only. No bsp file is created. Output prefixed by an asterisk (*) indicates operations that would change the map file. <b>-check</b> : check source map, only print information. <b>-fix</b> : same subparameters as <b>-check</b>, changes the source map file.</dd> 
 
<dd>subparameters for <b>-check</b> and <b>-fix</b></dd>
</dl>
<dl> 
<dt>all</dt> 
<dd>: performs all checks and fixes. This is the default.</dd> 
<dt>bru brushes</dt> 
<dd>: includes 'lvl tex mfc mbr'. Performs all checks and fixes associated with brushes.</dd> 
<dt>ent entities</dt> 
<dd>: performs all checks and fixes associated with entities.</dd> 
<dt>con contained</dt> 
<dd>: checks for brushes contained entirely within other brushes. includes coincident duplicates.</dd> 
<dt>isc intersection</dt> 
<dd>: report intersection between optimisable brushes from worldspawn and func_group entities</dd>
<dd>this is not included in all or bru as it is not always a bad thing</dd></dl>
<dl> 
<dt>mbr microbrush &lt;float&gt;</dt> 
<dd>: test for brushes smaller than &lt;float&gt; unit^3. this is done without the csg</dd>
<dd>step, unlike the bsp <b>-micro</b> option. default 1 unit^3.</dd></dl>
<dl> 
<dt>lvl levelflags</dt> 
<dd>: if no levelflags for a brush or entity are set, all of them are set</dd> 
<dt>flv filllevelflags</dt> 
<dd>: ensure set levelflag bits are uninterrupted</dd> 
<dt>ndr nodraws</dt> 
<dd>: assigns SURF_NODRAW to hidden faces</dd> 
<dt>tex textures</dt> 
<dd>: warns when no texture or error texture is assigned.</dd>
<dd>ensures special textures and content/surface flags are consistent.</dd></dl>
<dl> 
<dt>mfc mixedfacecontents</dt> 
<dd>: ensures the contentflags are the same on each face of each brush.</dd> 
<dt>zft zfighting</dt> 
<dd>: intersecting brushes with a common face: prevent textures shimmering together</dd>
</dl>
