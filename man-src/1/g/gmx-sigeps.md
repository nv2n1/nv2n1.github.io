---
title: "gmx-sigeps(1)"
name: "gmx-sigeps"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-sigeps/"
description: "gmx-sigeps – Convert c6/12 or c6/cn combinations to and from sigma/epsilon"
---

<p>gmx-sigeps – Convert c6/12 or c6/cn combinations to and from sigma/epsilon</p> <h2>SYNOPSIS</h2>
<pre><code>gmx sigeps [-o [&lt;.xvg&gt;]] [-[no]w] [-xvg &lt;enum&gt;] [-c6 &lt;real&gt;]
           [-cn &lt;real&gt;] [-pow &lt;int&gt;] [-sig &lt;real&gt;] [-eps &lt;real&gt;]
           [-A &lt;real&gt;] [-B &lt;real&gt;] [-C &lt;real&gt;] [-qi &lt;real&gt;]
           [-qj &lt;real&gt;] [-sigfac &lt;real&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx sigeps</b> is a simple utility that converts C6/C12 or C6/Cn combinations to sigma and epsilon, or vice versa. It can also plot the potential in file. In addition, it makes an approximation of a Buckingham potential to a Lennard-Jones potential.</p> <h2>OPTIONS</h2>
<p>Options to specify output files:</p> <dl> 
<dt><b><b>-o</b> [&lt;.xvg&gt;] (potje.xvg)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-c6</b> &lt;real&gt; (0.001)</b></dt> 
<dd>C6</dd> 
<dt><b><b>-cn</b> &lt;real&gt; (1e-06)</b></dt> 
<dd>Constant for repulsion</dd> 
<dt><b><b>-pow</b> &lt;int&gt; (12)</b></dt> 
<dd>Power of the repulsion term</dd> 
<dt><b><b>-sig</b> &lt;real&gt; (0.3)</b></dt> 
<dd>sigma</dd> 
<dt><b><b>-eps</b> &lt;real&gt; (1)</b></dt> 
<dd>epsilon</dd> 
<dt><b><b>-A</b> &lt;real&gt; (100000)</b></dt> 
<dd>Buckingham A</dd> 
<dt><b><b>-B</b> &lt;real&gt; (32)</b></dt> 
<dd>Buckingham B</dd> 
<dt><b><b>-C</b> &lt;real&gt; (0.001)</b></dt> 
<dd>Buckingham C</dd> 
<dt><b><b>-qi</b> &lt;real&gt; (0)</b></dt> 
<dd>qi</dd> 
<dt><b><b>-qj</b> &lt;real&gt; (0)</b></dt> 
<dd>qj</dd> 
<dt><b><b>-sigfac</b> &lt;real&gt; (0.7)</b></dt> 
<dd>Factor in front of sigma for starting the plot</dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
