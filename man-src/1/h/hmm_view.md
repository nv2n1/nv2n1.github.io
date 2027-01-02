---
title: "hmm_view(1)"
name: "hmm_view"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmm_view/"
description: "hmm_view – produces a graphical description of the state-transition"
---

<p>hmm_view – produces a graphical description of the state-transition</p> <h2>DESCRIPTION</h2>
<p>produces a graphical description of the state-transition structure of a phylo-HMM, which can be converted to a viewable image using the 'dot' program. (http://www.graphviz.org)</p> <h2>SYNOPSIS</h2>
<pre><code>hmm_view [OPTIONS] &lt;hmm_fname&gt; &lt;cat_map_fname&gt;|&lt;cat_map_str&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-k</b> &lt;nrcats&gt;</dt> 
<dd>Assume a separate version of each state for each of &lt;nrcats&gt; rate categories.</dd> 
<dt><b>-i</b> &lt;icats&gt;</dt> 
<dd>Assume use of indel model for specified category names.</dd> 
<dt><b>-t</b> &lt;tree&gt;</dt> 
<dd>(Required with <b>-i</b>) Tree topology to assume for indel model (.nh file).</dd> 
<dt><b>-C</b> &lt;cats&gt;</dt> 
<dd>Show only the states corresponding to the specified category names.</dd> 
<dt><b>-R</b> &lt;piv&gt;</dt> 
<dd>Reflect the HMM about the specified 'pivot' categories. (Not yet implemented.)</dd> 
<dt><b>-x</b></dt> 
<dd>Don't show unconnected states.</dd>
</dl>
