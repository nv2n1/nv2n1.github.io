---
title: "phoc.ini(5)"
name: "phoc-ini"
section: "5"
letter: "p"
url: "/docs/linux/man/5-phoc-ini/"
description: "phoc.ini – Configuration file for phoc"
---

<p>phoc.ini - Configuration file for phoc</p> <h2>DESCRIPTION</h2>
<p>Most of <b>phoc</b>'s configuration is read from GSettings. Output and core settings are read from <b>phoc.ini</b>. The configuration file is searched in phoc's current working directory. It's path can also be given on the command line via the <i>-C</i> option.</p>
<p>The phoc.ini file is composed of multiple sections which can be in any order. If values are not given then built in defaults are used. The main purpose of <i>phoc.ini</i> is to specify output configuration and layouts. Each section has the form:</p> 
<pre>[SectionHeader]
key1 = value1
key2 = value2
</pre>
<p>Lines starting with <i>#</i> are considered comments and are ignored. The section headers might contain a colon in which case the part after the colon specifies the configuration item e.g.</p> 
<pre>[output:DSI-1]
</pre>
<p>is the configuration section for the output <i>DSI-1</i>.</p>
<p>The available section headers are:</p> <ul> <li><i>core</i>: core options</li> <li><i>output</i>: output configuration</li>
</ul><p>Modifications to this file require a compositor restart to take effect.</p> <h2>CORE SECTION</h2>
<p>The core section can appear only once and has a single option:</p> <dl> 
<dt>•</dt> 
<dd><b>xwayland=[true|immediate|false]</b>: Whether to enable XWayland. With <i>true</i> XWayland is activated when, needed. <i>immediate</i> launches it immediately and <i>false</i> turns it off.</dd>
</dl><h2>OUTPUT SECTION</h2>
<p>The output section can appear multiple times with different configuration items</p> 
<pre>[output:ITEM]
</pre>
<p><i>ITEM</i> is either the DRM connector name like <i>DSI-1</i> or <i>DP-2</i> <i>or</i> the make, model and serial as obtained from EDID separated by <i>%</i>: <i>[output:A Vendor%The Model%Serial]</i>. Make, model and serial can be specified as <i>*</i> to match any value. The configuration options are:</p> <ul> <li><i>enable=[true|false]</i>: Whether the output should be enabled</li> <li><i>x</i>, <i>y</i>: The <i>x</i> and <i>y</i> position in the output layout. This can be used to arrange outputs. The default is to use automatic layout (new outputs are added to the right of the current layout).</li> <li><i>scale</i>: The outputs scale. The default <i>auto</i> calculates the scale based on the screen size.</li> <li><i>rotate</i>: The rotation. Valid values are <i>normal</i>, <i>90</i>, <i>180</i>, <i>270</i>, <i>flipped</i>, <i>flipped-90</i>, <i>flipped-180</i> and <i>flipped-270</i>. The default is to use <i>normal</i> orientation.</li> <li><i>mode</i>: The mode to use. The mode must be a valid mode for this output. See e.g. the output of <i>wlr-randr</i>. The default is to use the outputs preferred mode.</li> <li><i>modeline</i>: A custom video mode. This is only valid for the DRM backend</li> <li><i>scale-filter</i>: Filter to use to scale down textures. Valid values are <i>bilinear</i>, <i>nearest</i> and <i>auto</i>. The later selects <i>bilinear</i> for fractional and <i>nearest</i> for integer scales automatically. If unset <i>auto</i> is assumed.</li> <li><i>drm-panel-orientation</i>: If <i>true</i> applies the panel orientation read from the DRM connector (if available). Defaults to <i>true</i>.</li> <li><i>phys_width</i>, <i>phys_height</i>: The physical dimensions of the display in <i>mm</i>.</li> <li><i>adaptive-sync</i>: If set to <i>enabled</i>, enables variable refresh rate, <i>disabled</i> or absent disables it.</li>
</ul><p>Example:</p> 
<pre>[output:DSI-1]
scale = 2
[output:Some Vendor%Some Model%*]
scale = 1
rotate = 90
x = 300
</pre>
<h2>See also</h2>
<p><b>phoc(1)</b> <b>wlr-randr(1)</b></p>
