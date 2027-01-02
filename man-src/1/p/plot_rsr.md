---
title: "plot_rsr(1)"
name: "plot_rsr"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plot_rsr/"
description: "plot_rsr – plot relative spectral response for a given sensor band"
---

<p>plot_rsr – plot relative spectral response for a given sensor band</p> <h2>DESCRIPTION</h2>
<p>usage: plot_rsr [-h] [-r MINIMUM_RESPONSE] [-x XLIMITS XLIMITS]</p>
<dl> 
 
<dd>[--title TITLE] (<b>--wavelength</b> WAVELENGTH | <b>--bandname</b> BANDNAME) p s</dd>
</dl>
<p>Plot relative spectral response for a given sensor band</p> <h3>positional arguments:</h3>
<dl> 
<dt>p</dt> 
<dd>The Platform name</dd> 
<dt>s</dt> 
<dd>The sensor/instrument name</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-r</b> MINIMUM_RESPONSE, <b>--minimum_response</b> MINIMUM_RESPONSE</dt> 
<dd>Minimum response: Any response lower than this will be ignored when plotting</dd> 
<dt><b>-x</b> XLIMITS XLIMITS, <b>--xlimits</b> XLIMITS XLIMITS</dt> 
<dd>x-axis boundaries for plot</dd> 
<dt><b>--title</b> TITLE</dt> 
<dd>Plot title</dd> 
<dt><b>--wavelength</b> WAVELENGTH, <b>-w</b> WAVELENGTH</dt> 
<dd>The wavelength in micrometers</dd> 
<dt><b>--bandname</b> BANDNAME, <b>-b</b> BANDNAME</dt> 
<dd>The sensor band name</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>plot_rsr</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>plot_rsr</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info plot_rsr</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
