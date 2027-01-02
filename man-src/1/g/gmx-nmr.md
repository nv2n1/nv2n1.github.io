---
title: "gmx-nmr(1)"
name: "gmx-nmr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmx-nmr/"
description: "gmx-nmr – Analyze nuclear magnetic resonance properties from an energy file"
---

<p>gmx-nmr – Analyze nuclear magnetic resonance properties from an energy file</p> <h2>SYNOPSIS</h2>
<pre><code>gmx nmr [-f [&lt;.edr&gt;]] [-f2 [&lt;.edr&gt;]] [-s [&lt;.tpr&gt;]] [-viol [&lt;.xvg&gt;]]
        [-pairs [&lt;.xvg&gt;]] [-ora [&lt;.xvg&gt;]] [-ort [&lt;.xvg&gt;]]
        [-oda [&lt;.xvg&gt;]] [-odr [&lt;.xvg&gt;]] [-odt [&lt;.xvg&gt;]]
        [-oten [&lt;.xvg&gt;]] [-b &lt;time&gt;] [-e &lt;time&gt;] [-[no]w]
        [-xvg &lt;enum&gt;] [-[no]dp] [-skip &lt;int&gt;] [-[no]aver]
        [-[no]orinst] [-[no]ovec]</code></pre><h2>DESCRIPTION</h2>
<p><b>gmx nmr</b> extracts distance or orientation restraint data from an energy file. The user is prompted to interactively select the desired terms.</p>
<p>When the <b>-viol</b> option is set, the time averaged violations are plotted and the running time-averaged and instantaneous sum of violations are recalculated. Additionally running time-averaged and instantaneous distances between selected pairs can be plotted with the <b>-pairs</b> option.</p>
<p>Options <b>-ora</b>, <b>-ort</b>, <b>-oda</b>, <b>-odr</b> and <b>-odt</b> are used for analyzing orientation restraint data. The first two options plot the orientation, the last three the deviations of the orientations from the experimental values. The options that end on an 'a' plot the average over time as a function of restraint. The options that end on a 't' prompt the user for restraint label numbers and plot the data as a function of time. Option <b>-odr</b> plots the RMS deviation as a function of restraint. When the run used time or ensemble averaged orientation restraints, option <b>-orinst</b> can be used to analyse the instantaneous, not ensemble-averaged orientations and deviations instead of the time and ensemble averages.</p>
<p>Option <b>-oten</b> plots the eigenvalues of the molecular order tensor for each orientation restraint experiment. With option <b>-ovec</b> also the eigenvectors are plotted.</p> <h2>OPTIONS</h2>
<p>Options to specify input files:</p> <dl> 
<dt><b><b>-f</b> [&lt;.edr&gt;] (ener.edr)</b></dt> 
<dd>Energy file</dd> 
<dt><b><b>-f2</b> [&lt;.edr&gt;] (ener.edr) (Optional)</b></dt> 
<dd>Energy file</dd> 
<dt><b><b>-s</b> [&lt;.tpr&gt;] (topol.tpr) (Optional)</b></dt> 
<dd>Portable xdr run input file</dd>
</dl><p>Options to specify output files:</p> <dl> 
<dt><b><b>-viol</b> [&lt;.xvg&gt;] (violaver.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-pairs</b> [&lt;.xvg&gt;] (pairs.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ora</b> [&lt;.xvg&gt;] (orienta.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-ort</b> [&lt;.xvg&gt;] (orientt.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-oda</b> [&lt;.xvg&gt;] (orideva.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-odr</b> [&lt;.xvg&gt;] (oridevr.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-odt</b> [&lt;.xvg&gt;] (oridevt.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd> 
<dt><b><b>-oten</b> [&lt;.xvg&gt;] (oriten.xvg) (Optional)</b></dt> 
<dd>xvgr/xmgr file</dd>
</dl><p>Other options:</p> <dl> 
<dt><b><b>-b</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of first frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-e</b> &lt;time&gt; (0)</b></dt> 
<dd>Time of last frame to read from trajectory (default unit ps)</dd> 
<dt><b><b>-[no]w</b> (no)</b></dt> 
<dd>View output <i>.xvg</i>, <i>.xpm</i>, <i>.eps</i> and <i>.pdb</i> files</dd> 
<dt><b><b>-xvg</b> &lt;enum&gt; (xmgrace)</b></dt> 
<dd>xvg plot formatting: xmgrace, xmgr, none</dd> 
<dt><b><b>-[no]dp</b> (no)</b></dt> 
<dd>Print energies in high precision</dd> 
<dt><b><b>-skip</b> &lt;int&gt; (0)</b></dt> 
<dd>Skip number of frames between data points</dd> 
<dt><b><b>-[no]aver</b> (no)</b></dt> 
<dd>Also print the exact average and rmsd stored in the energy frames (only when 1 term is requested)</dd> 
<dt><b><b>-[no]orinst</b> (no)</b></dt> 
<dd>Analyse instantaneous orientation data</dd> 
<dt><b><b>-[no]ovec</b> (no)</b></dt> 
<dd>Also plot the eigenvectors with <b>-oten</b></dd>
</dl><h2>SEE ALSO</h2>
<p><b>gmx(1)</b></p>
<p>More information about GROMACS is available at &lt;<i>http://www.gromacs.org/</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>2026, GROMACS development team</p>
