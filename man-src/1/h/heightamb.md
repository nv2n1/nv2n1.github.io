---
title: "heightamb(1)"
name: "heightamb"
section: "1"
letter: "h"
url: "/docs/linux/man/1-heightamb/"
description: "heightamb – icompute height ambiguity for flat terrain"
---

<p>heightamb – icompute height ambiguity for flat terrain</p> <h2>DESCRIPTION</h2>
<p>heightamb v1.1, BK software, Bert Kampes, (c)1999-2000</p>
<dl> 
 
<dd>Computes indicative height ambiguity for flat terrain as function of perpendicular baseline. A larger Bperp yields more sensitivity to height, i.e., a decreasing height ambiguity (the height difference corresponding to a 2pi phase difference (a fringe)).</dd>
</dl>
<p>Program parameters (ERS):</p>
<dl> 
<dt>lambda:</dt> 
<dd>0.0565646 [m]</dd> 
<dt>R1:</dt> 
<dd>850000.0 [m]</dd> 
<dt>theta:</dt> 
<dd>23.0 [deg]</dd> 
<dt>theta:</dt> 
<dd>[rad]</dd> 
<dt>terrain slope:</dt> 
<dd>0.0 [rad]</dd>
</dl> <h3>EXAMPLES:</h3>
<dl> 
 
<dd>heightamb heightamb 100 heightamb 25 50 100 200 400 800</dd>
</dl>
<p>Input perp. Baseline [m]:</p>
<p>Bperp = [m] <b>---</b>&gt; Height ambiguity = [m/2pi]</p>
<dl> 
 
<dd>Computes indicative height ambiguity for flat terrain as function of perpendicular baseline. A larger Bperp yields more sensitivity to height, i.e., a decreasing height ambiguity (the height difference corresponding to a 2pi phase difference (a fringe)).</dd>
</dl>
<p>Program parameters (ERS): <b>-------------------------</b></p>
<dl> 
<dt>lambda:</dt> 
<dd>0.0565646 [m]</dd> 
<dt>R1:</dt> 
<dd>850000.0 [m]</dd> 
<dt>theta:</dt> 
<dd>23.0 [deg]</dd> 
<dt>theta:</dt> 
<dd>[rad]</dd> 
<dt>terrain slope:</dt> 
<dd>0.0 [rad]</dd>
</dl> <h3>EXAMPLES:</h3>
<dl> 
 
<dd>heightamb heightamb 100 heightamb 25 50 100 200 400 800</dd>
</dl>
<p>Input perp. Baseline [m]:</p>
<p>Bperp = [m] <b>---</b>&gt; Height ambiguity = [m/2pi]</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>heightamb</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>heightamb</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info heightamb</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
