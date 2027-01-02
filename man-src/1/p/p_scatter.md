---
title: "p_scatter(1)"
name: "p_scatter"
section: "1"
letter: "p"
url: "/docs/linux/man/1-p_scatter/"
description: "p_scatter – p_scatter"
---

<p>p_scatter – p_scatter</p> <h2>SYNOPSIS</h2>
<pre><code>p_scatter PRM_filelist fileout.grd mode</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<dl> 
<dt>PRM_filelist</dt> 
<dd>- list of aligned SLCs</dd> 
<dt>fileout.grd</dt> 
<dd>- output file either average amplitude or persistent_scatter</dd> 
<dt>mode</dt> 
<dd>- (0) amplitude; (1) persistent_scatter; (2) compute and apply persistent_scatter</dd>
<dd>Computes the average amplitude or persistent scattering function which is mu/(2*sig) The factor of 2 is used do the display_amplitude is not significantly changed.</dd></dl>
<p>Usage: p_scatter PRM_filelist fileout.grd mode</p>
<dl> 
<dt>PRM_filelist</dt> 
<dd>- list of aligned SLCs</dd> 
<dt>fileout.grd</dt> 
<dd>- output file either average amplitude or persistent_scatter</dd> 
<dt>mode</dt> 
<dd>- (0) amplitude; (1) persistent_scatter; (2) compute and apply persistent_scatter</dd>
<dd>Computes the average amplitude or persistent scattering function which is mu/(2*sig) The factor of 2 is used do the display_amplitude is not significantly changed.</dd></dl>
