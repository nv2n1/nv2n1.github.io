---
title: "videogen(1)"
name: "videogen"
section: "1"
letter: "v"
url: "/docs/linux/man/1-videogen/"
description: "videogen – generate Modelines for Xorg servers"
---

<p>videogen – generate Modelines for Xorg servers</p> <h2>SYNOPSIS</h2>
<pre><code>videogen [-v|-q] [-fb|-nfb] [-nv|-nnv] [-f=&lt;file|-&gt;] [-m=mode] [-mdc=n] [-mhf=n] [-mvf=n] [-dvf=n] [-hv=n] [-vv=n] [-hfp=n] [-hbp=n] [-hsp=n] [-vfp=n] [-vbp=n] [-vsp=n]</code></pre><h2>DESCRIPTION</h2>
<p><b>videogen</b> generates Modelines for Xorg servers (or XFree86 servers) to reach the highest possible vertical refresh rate at all resolutions, or to match the refresh rate you desire. As a new feature, it can obey the non-free NVidia driver's timing constraints. It can print the calculated results in the Linux framebuffer device format as well.</p>
<p><b>ATTENTION!</b> You only have to specify the maximum dot clock, the maximum horizontal frequency, the maximum vertical refresh, and of course the modes (resolutions) to generate the appropriate Modelines. The other options are only there for tweaking or solving special problems, there are hardcoded defaults for them which are suitable for the vast majority of cases.</p> <h3>CONFIGURATION FILE</h3>
<p>A configuration file can be used to specify all or part of the parameters needed by <b>videogen</b> to perform its calculations. This can be very comfortable in many cases. You can also specify a configuration file path on the command line other than the default (~/.videogen) or read from stdin which might be helpful if you want to call videogen from another program or from a script.</p>
<p>The general syntax rules are the following: parameters are specified using name=value pairs. The parameter names are matched in a case insensitive manner. Blanks are optional. Multiple name=value pairs can be specified on a single line separated by &quot;;&quot; characters. Any string after a &quot;#&quot; character is treated as a comment up to the end of the line.</p> <h3>COMMAND LINE</h3>
<p>The command line options always override the parameters set in the configuration file. This also applies to the mode list, so when one or more modes are specified on the command line, the entire list of modes read from the configuration file is replaced by these.</p> <h3>OPTIONS</h3>
<p>The command line options are described below together with their configuration file variable counterparts (if present).</p>
<dl> 
<dt><b>-v</b></dt> 
 
<dt><b>-q</b></dt> 
 
<dt><b>verbose=on</b>|<b>off</b></dt> 
<dd>Turn on/off verbose output. FYI <b>-q</b> stands for quiet ;) <br/> (default=on)</dd> 
<dt><b>-fb</b></dt> 
 
<dt><b>-nfb</b></dt> 
 
<dt><b>fbset=on</b>|<b>off</b></dt> 
<dd>Turn on/off fbset (Linux framebuffer timings) mode. In this mode fbset timings are printed instead of Modelines. <br/> (default=off)</dd> 
<dt><b>-nv</b></dt> 
 
<dt><b>-nnv</b></dt> 
 
<dt><b>nvidia=on</b>|<b>off</b></dt> 
<dd>Turn on/off non-free NVidia Linux driver compatibility mode. <br/> (default=on)</dd> 
<dt><b>-f=filespec</b></dt> 
<dd>Use <i>filespec</i> as the configuration file. This accepts <b>-</b> to read the options from the standard input. The &quot;~&quot; character gets expanded to the home directory of the user running videogen. <br/> (default=~/.videogen)</dd> 
<dt><b>-m=</b><i>modespec</i></dt> 
 
<dt><b>mode=</b><i>modespec</i></dt> 
<dd>Adds <i>modespec</i> to the list of modes to calculate a Modeline for. This must be in the form <b>800x600</b> (<i>width</i> x <i>height</i>) and it can be specified more than once to add several modes.</dd> 
<dt><b>-mdc=</b><i>freq</i></dt> 
<dd>Set <i>freq</i> to the maximum dot clock rate of your video card or the bandwidth of your monitor, whichever is lower, in MHz.</dd> 
<dt><b>-mhf=</b><i>freq</i></dt> 
<dd>Set <i>freq</i> to the maximum horizontal refresh frequency of your monitor in kHz.</dd> 
<dt><b>-mvf=</b><i>freq</i></dt> 
<dd>Set <i>freq</i> to the maximum vertical refresh frequency of your monitor in Hz.</dd> 
<dt><b>-dvf=</b><i>freq</i></dt> 
<dd>Set <i>freq</i> to the vertical refresh frequency which you think would be optimal for you, in Hz. The program will try to match this frequency at all resolutions, instead of the maximum frequency that would be technically possible. (optional)</dd> 
<dt><b>-hv=</b><i>percent</i></dt> 
<dd>Set <i>percent</i> to the percentage of the horizontal frame length you want the visible resolution to be. (optional)</dd> 
<dt><b>-vv=</b><i>percent</i></dt> 
<dd>Set <i>percent</i> to the percentage of the vertical frame length you want the visible resolution to be. (optional)</dd> 
<dt><b>-hfp=</b><i>duration</i></dt> 
<dd>Set <i>duration</i> to the horizontal front porch duration of your monitor in clock ticks. (optional)</dd> 
<dt><b>-hbp=</b><i>duration</i></dt> 
<dd>Set <i>duration</i> to the horizontal back porch duration of your monitor in clock ticks. (optional)</dd> 
<dt><b>-hsp=</b><i>duration</i></dt> 
<dd>Set <i>duration</i> to the minimum horizontal sync pulse duration of your monitor. (optional)</dd> 
<dt><b>-vfp=</b><i>duration</i></dt> 
<dd>Set <i>duration</i> to the vertical front porch duration of your monitor in clock ticks. (optional)</dd> 
<dt><b>-vbp=</b><i>duration</i></dt> 
<dd>Set <i>duration</i> to the vertical back porch duration of your monitor in clock ticks. (optional)</dd> 
<dt><b>-vsp=</b><i>duration</i></dt> 
<dd>Set <i>duration</i> to the minimum vertical sync pulse duration of your monitor. (optional)</dd>
</dl> <h3>ERRORS</h3>
<p>You can expect the following error codes to be returned by videogen:</p>
<dl> 
<dt><i>100</i></dt> 
<dd>system error (memory allocation problems, or other)</dd> 
<dt><i>101</i></dt> 
<dd>command line option error</dd> 
<dt><i>102</i></dt> 
<dd>configuration file error</dd> 
<dt><i>103</i></dt> 
<dd>bad resolution error, currently returned when no (valid) modes have been specified anywhere</dd> 
<dt><i>104</i></dt> 
<dd>bad maximum dot clock rate, currently returned when no proper value has been specified anywhere</dd> 
<dt><i>105</i></dt> 
<dd>bad maximum horizontal refresh, currently returned when no proper value has been specified anywhere</dd> 
<dt><i>106</i></dt> 
<dd>bad maximum vertical refresh, currently returned when no proper value has been specified anywhere</dd>
</dl> <h3>FIXED DOT CLOCKS</h3>
<p>If your display adapter does not have a programmable clockchip then you will need to get a list of available clocks somehow and enter these as the maximum dot clock frequency. This way videogen will have to adjust (decrease) the horizontal refresh frequency to get exactly the given dot clock rate. A similar method can be used to match the proper frequencies of a fixed frequency monitor.</p> <h2>FILES</h2>
<dl> 
<dt><i>~/.videogen</i></dt> 
<dd>The default location for the videogen configuration file.</dd> 
<dt><i>/etc/X11/xorg.conf</i></dt> 
<dd>The Xserver configuration file where Modelines generated with <b>videogen</b> can be inserted. Currently this must be done by hand.</dd> 
<dt><i>/etc/X11/XF86Config</i></dt> 
 
<dt><i>/etc/X11/XF86Config-4</i></dt> 
<dd>Names of the Xserver configuration file in older releases of X.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>some_modes</b>(1), <b><a href="/docs/linux/man/1-xorg/">Xorg</a></b>(1), <b><a href="/docs/linux/man/5-xorg-conf/">xorg.conf</a></b>(5), <b><a href="/docs/linux/man/1-xvidtune/">xvidtune</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Szabolcs Rumi &lt;rumi_at_rtfm_dot_hu&gt;</p> <h2>COPYING</h2>
<p>GNU General Public License Version 2 (found in /usr/share/common-licenses on Debian systems)</p>
