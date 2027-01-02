---
title: "ewtools-vis(1)"
name: "ewtools-vis"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ewtools-vis/"
description: "ewtools-vis – Compute visibility (PVS) for a Quake BSP file"
---

<p>ewtools-vis – Compute visibility (PVS) for a Quake BSP file</p>
<p>vis - Compute visibility (PVS) for a Quake BSP file</p> <h2>SYNOPSIS</h2>
<pre><code>vis [OPTION]... BSPFILE</code></pre><h2>DESCRIPTION</h2>
<p><b>vis</b> is a tool used in the creation of maps for the game Quake. vis looks for a .prt file by stripping the file extension from BSPFILE (if any) and appending &quot;.prt&quot;. vis then calculates the potentially visible set (PVS) information before updating the .bsp file, overwriting any existing PVS data.</p>
<p>This vis tool supports the PRT2 format for Quake maps with detail brushes. See the qbsp documentation for details.</p>
<p>Compiling a map (without the -fast parameter) can take a long time, even days or weeks in extreme cases. Vis will attempt to write a state file every five minutes so that progress will not be lost in case the computer needs to be rebooted or an unexpected power outage occurs.</p> <h2>OPTIONS</h2> <h3>Logging</h3> <dl> 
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
</dl><h3>Performance</h3> <dl> 
<dt><b>-lowpriority [0]</b></dt> 
<dd>Run in a lower priority, to free up headroom for other processes.</dd>
</dl><dl> 
<dt><b>-threads n</b></dt> 
<dd>Set number of threads explicitly. By default vis will attempt to detect the number of CPUs/cores available.</dd>
</dl><dl> 
<dt><b>-fast</b></dt> 
<dd>Skip detailed calculations and calculate a very loose set of PVS data. Sometimes useful for a quick test while developing a map.</dd>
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
</dl><h3>Output</h3> <dl> 
<dt><b>-noambientsky</b></dt> 
<dd>Disable ambient sound generation for textures with names beginning with 'SKY'.</dd>
</dl><dl> 
<dt><b>-noambientwater</b></dt> 
<dd>Disable ambient sound generation for textures with names beginning with <b>*WATER</b> or <b>*04WATER</b>.</dd>
</dl><dl> 
<dt><b>-noambientslime</b></dt> 
<dd>Disable ambient sound generation for textures with names beginning with <b>*SLIME</b>.</dd>
</dl><dl> 
<dt><b>-noambientlava</b></dt> 
<dd>Disable ambient sound generation for textures with names beginning with <b>*LAVA</b>.</dd>
</dl><dl> 
<dt><b>-noambient</b></dt> 
<dd>Disable all ambient sound generation. <p><b>See also:</b></p> </dd>
</dl> <p><b>_noambient</b> for selectively disabling ambient sounds.</p><dl> 
<dt><b>-noautoclean</b></dt> 
<dd>Don't remove extra files on successful completion. Default is to remove them.</dd>
</dl><h3>Advanced</h3> <dl> 
<dt><b>-level n</b></dt> 
<dd>Select a test level from 0 to 4 for detailed visibility calculations. Lower levels are not necessarily faster in in all cases. It is not recommended that you change the default level unless you are experiencing problems. Default 4.</dd>
</dl><dl> 
<dt><b>-visdist n</b></dt> 
<dd>Allow culling of areas further than n units.</dd>
</dl><dl> 
<dt><b>-nostate</b></dt> 
<dd>Ignore saved state files, for forced re-runs.</dd>
</dl><dl> 
<dt><b>-phsonly</b></dt> 
<dd>Re-calculate the PHS of a Quake II BSP without touching the PVS.</dd>
</dl><h2>MODEL ENTITY KEYS</h2> <dl> 
<dt><b>&quot;_noambient&quot; &quot;1&quot;</b></dt> 
<dd>Disables ambient sound emission from these specific brushes.</dd>
</dl><h2>AUTHOR</h2>
<pre>Kevin Shanahan (aka Tyrann) - &lt;http://disenchant.net&gt;
Eric Wasylishen
Based on source provided by id Software</pre>
 <h2>REPORTING BUGS</h2>
<pre>Please post bug reports at
&lt;https://github.com/ericwa/tyrutils-ericw/issues&gt;.
Improvements to the documentation are welcome and encouraged.</pre>
 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2017 Eric Wasylishen
Copyright (C) 2013 Kevin Shanahan
Copyright (C) 1997 id Software
License GPLv2+: GNU GPL version 2 or later
&lt;&lt;http://gnu.org/licenses/gpl2.html&gt;&gt;.</pre>

<p>This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
