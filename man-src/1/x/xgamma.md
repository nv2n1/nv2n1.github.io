---

title: "xgamma(1)"
name: "xgamma"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xgamma/"
description: "xgamma – Alter a monitor's gamma correction through the X server"
---

<p>xgamma – Alter a monitor's gamma correction through the X server</p> <h2>SYNOPSIS</h2>
<pre><code>xgamma [-display display] [-screen screen]
    [-quiet] [-version] [-gamma f.f | [[-rgamma f.f] [-ggamma f.f] [-bgamma
    f.f]]]</code></pre><h2>DESCRIPTION</h2>
<p><b>xgamma</b> allows X users to query and alter the gamma correction of a monitor via the X video mode extension (XFree86-VidModeExtension).</p>
<p>Note that the <b>xgamma</b> utility is obsolete and deficient, <b>xrandr</b> should be used with drivers that support the <b>XRandr</b> extension.</p>
<p>If no value for the gamma correction is given via the <i>-gamma</i> or <i>-rgamma</i>/<i>-ggamma</i>/<i>-bgamma</i> options, <b>xgamma</b> prints the current gamma correction of the display.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-display <i>display</i></b></dt> 
<dd>This argument allows you to specify the server to connect to; see <i><a href="/docs/linux/man/7-x/">X</a>(7)</i>.</dd> 
<dt><b>-screen <i>screen</i></b></dt> 
<dd>When multiple displays are configured as a single logical display, this option allows you to select the screen you wish to change.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Silence the normal output of <b>xgamma</b></dd> 
<dt><b>-help</b></dt> 
<dd>Print out the `Usage:' command syntax summary.</dd> 
<dt><b>-version</b></dt> 
<dd>Print out the program version and exit.</dd> 
<dt><b>-gamma f.f</b></dt> 
<dd>The gamma correction can either be defined as a single value, or separately for the red, green and blue components. This argument specifies the gamma correction as a single value.</dd> 
<dt><b>-rgamma f.f</b></dt> 
<dd>This argument specifies the red component of the gamma correction.</dd> 
<dt><b>-ggamma f.f</b></dt> 
<dd>This argument specifies the green component of the gamma correction.</dd> 
<dt><b>-bgamma f.f</b></dt> 
<dd>This argument specifies the blue component of the gamma correction.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>To get default host and display number.</dd>
</dl> <h2>BUGS</h2>
<p>This client changes the internal values of the gamma correction for the Xserver. Whether or not these values are respected depends on the video drivers.</p>
<p>The gamma values are passed to the Xserver with 3 decimal places of accuracy.</p> <h2>SEE ALSO</h2>
<p>xvidtune(1), <a href="/docs/linux/man/1-xrandr/">xrandr</a>(1)</p> <h2>AUTHORS</h2>
<p>Kaleb S. Keithley, X Consortium. <br/> David Dawes, David Bateman</p>
