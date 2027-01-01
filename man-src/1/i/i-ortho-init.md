---
title: "i.ortho.init(1)"
name: "i-ortho-init"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-ortho-init/"
description: "i.ortho.init – Interactively creates or modifies entries in a camera initial exposure station file for imagery group referenced by a sub-block."
---

<p><i></i><b>i.ortho.init</b> - Interactively creates or modifies entries in a camera initial exposure station file for imagery group referenced by a sub-block.</p> <h2>KEYWORDS</h2>
<p>imagery, orthorectify</p> <h2>SYNOPSIS</h2>
<p>i.ortho.init i.ortho.init --help i.ortho.init [-rp] group=name [xc=float] [yc=float] [zc=float] [xc_sd=float] [yc_sd=float] [zc_sd=float] [omega=float] [phi=float] [kappa=float] [omega_sd=float] [phi_sd=float] [kappa_sd=float] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-r</b></dt> 
<dd>Use initial values at run time</dd> 
<dt><b>-p</b></dt> 
<dd>Print initial values</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>group</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of imagery group for ortho-rectification</dd> 
<dt><b>xc</b>=<i>float</i></dt> 
<dd>Initial Camera Exposure X-coordinate</dd> 
<dt><b>yc</b>=<i>float</i></dt> 
<dd>Initial Camera Exposure Y-coordinate</dd> 
<dt><b>zc</b>=<i>float</i></dt> 
<dd>Initial Camera Exposure Z-coordinate</dd> 
<dt><b>xc_sd</b>=<i>float</i></dt> 
<dd>Apriori X-coordinate standard deviation</dd> 
<dt><b>yc_sd</b>=<i>float</i></dt> 
<dd>Apriori Y-coordinate standard deviation</dd> 
<dt><b>zc_sd</b>=<i>float</i></dt> 
<dd>Apriori Z-coordinate standard deviation</dd> 
<dt><b>omega</b>=<i>float</i></dt> 
<dd>Initial Camera Omega (pitch) degrees</dd> 
<dt><b>phi</b>=<i>float</i></dt> 
<dd>Initial Camera Phi (roll) degrees</dd> 
<dt><b>kappa</b>=<i>float</i></dt> 
<dd>Initial Camera Kappa (yaw) degrees</dd> 
<dt><b>omega_sd</b>=<i>float</i></dt> 
<dd>Apriori Omega (pitch) standard deviation</dd> 
<dt><b>phi_sd</b>=<i>float</i></dt> 
<dd>Apriori Phi (roll) standard deviation</dd> 
<dt><b>kappa_sd</b>=<i>float</i></dt> 
<dd>Apriori Kappa (yaw) standard deviation</dd>
</dl><h2>DESCRIPTION</h2>
<p>Aerial photographs may be either vertical or oblique. Vertical photographs can be truly vertical (nadir), or slightly tilted (less than 3 degree from the vertical). Usually aerial photos are tilted to some degree. We refer to the term <i>vertical photograph</i> up to a tilt of 3 degree. <br/> Oblique aerial photographs are purposely taken with an angle between 3 and 90 degree from the nadir direction.</p>
<p><b>The use of </b><i>i.ortho.init</i> (menu 6) is only required when rectifying a tilted or oblique aerial photo.</p>
<p><i>i.ortho.init</i> creates or modifies entries in a camera initial exposure station file for imagery group referenced by a sub-block. These entries include: the (XC,YC,ZC) standard (e.g. UTM) approximate coordinates of the camera exposure station; initial roll, pitch, and yaw angles (in degrees) of the cameras attitude; and the <i>a priori</i> standard deviations for these parameters. During the imagery program, <i>i.ortho.rectify</i>, the initial camera exposure station file is used for computation of the ortho-rectification parameters. If no initial camera exposure station file exist, the default values are computed from the control points file created in <i>g.gui.image2target</i>.</p>
<p>The following menu is displayed: <br/>
</p>
<pre>        Please provide the following information
    INITIAL XC: Meters                __________
    INITIAL YC: Meters                __________
    INITIAL ZC: Meters                __________
    INITIAL omega (pitch) degrees:    __________
    INITIAL phi  (roll) degrees:      __________
    INITIAL kappa  (yaw) degrees:     __________
    Standard Deviation XC: Meters     __________
    Standard Deviation YC: Meters     __________
    Standard Deviation ZC: Meters     __________
    Std. Dev. omega (pitch) degrees:  __________
    Std. Dev. phi  (roll) degrees:    __________
    Std. Dev. kappa  (yaw) degrees:   __________
        Use these values at run time? (1=yes, 0=no)
     AFTER COMPLETING ALL ANSWERS, HIT &lt;ESC&gt; TO CONTINUE
                  (OR &lt;Ctrl-C&gt; TO CANCEL)
</pre>
<p>The INITIAL values for (XC,YC,ZC) are expressed in standard (e.g. UTM) coordinates, and represent an approximation for the location of the camera at the time of exposure.</p> <ul> <li>X: East aircraft position;</li> <li>Y: North aircraft position;</li> <li>Z: Flight altitude above sea level</li>
</ul> <p>The INITIAL values for (omega,phi,kappa) are expressed in degrees, and represent an approximation for the cameras attitude at the time of exposure.</p> <ul> <li>Omega (pitch): Raising or lowering of the aircraft’s front (turning around the wings’ axis);</li> <li>Phi (roll): Raising or lowering of the wings (turning around the aircraft’s axis);</li> <li>Kappa (yaw): Rotation needed to align the aerial photo to true north: needs to be denoted as +90 degree for clockwise turn and -90 degree for a counterclockwise turn.</li>
</ul> <p>If ground control points are available, the INITIAL values are iteratively corrected. This is particularl useful when the INITIAL values are rather rough estimates.</p>
<p>The standard deviations for (XC,YC,ZC) are expressed in meters, and are used as <i>a priori</i> values for the standard deviations used in computation of the ortho rectification parameters. Higher values improve the refinement of the initial camera exposure. As a rule of thumb, 5% of the estimated target extents should be used.</p>
<p>The standard deviations for (omega,phi,kappa) are expressed in degrees, and are used as <i>a priori</i> values for the standard deviations used in computation of the ortho rectification parameters. As a rule of thumb, 2 degrees should be used.</p>
<p>If <i>Use these values at run time? (1=yes, 0=no)</i> is set to 0, the values in this menu are not used.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>i.ortho.photo,</i> <i>g.gui.photo2image,</i> <i>g.gui.image2target,</i> <i>i.ortho.elev,</i> <i>i.ortho.camera,</i> <i>i.ortho.transform,</i> <i>i.ortho.rectify</i> <i></i></p> <h2>AUTHOR</h2>
<p>Mike Baba, DBA Systems, Inc.</p> <h2>SOURCE CODE</h2>
<p>Available at: i.ortho.init source code (history)</p>
<p>Latest change: Monday Jun 16 12:59:41 2025 in commit: a7933d29f692c91f7ed0826e2f05fc108b9f1653</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
