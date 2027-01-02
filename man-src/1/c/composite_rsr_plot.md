---
title: "composite_rsr_plot(1)"
name: "composite_rsr_plot"
section: "1"
letter: "c"
url: "/docs/linux/man/1-composite_rsr_plot/"
description: "composite_rsr_plot – plot spectral responses for a set of satellite imagers"
---

<p>composite_rsr_plot – plot spectral responses for a set of satellite imagers</p> <h2>DESCRIPTION</h2>
<p>usage: composite_rsr_plot [-h] <b>--platform_name</b></p>
<dl> 
<dt>[PLATFORM_NAME [PLATFORM_NAME ...]] <b>--sensor</b></dt> 
<dd>[SENSOR [SENSOR ...]] [-x XLIMITS XLIMITS] [-t MINIMUM_RESPONSE] [-no_platform_name_in_legend] [--title TITLE] [--wavelength_resolution WAVELENGTH_RESOLUTION] [-o FILENAME] [-v] (<b>--bandname</b> BANDNAME | <b>--wavelength</b> WAVELENGTH | <b>--range</b> [RANGE [RANGE ...]])</dd>
</dl>
<p>Plot spectral responses for a set of satellite imagers</p> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--platform_name</b> [PLATFORM_NAME [PLATFORM_NAME ...]], <b>-p</b> [PLATFORM_NAME [PLATFORM_NAME ...]]</dt> 
<dd>The Platform name</dd> 
<dt><b>--sensor</b> [SENSOR [SENSOR ...]], <b>-s</b> [SENSOR [SENSOR ...]]</dt> 
<dd>The sensor/instrument name</dd> 
<dt><b>-x</b> XLIMITS XLIMITS, <b>--xlimits</b> XLIMITS XLIMITS</dt> 
<dd>x-axis boundaries for plot</dd> 
<dt><b>-t</b> MINIMUM_RESPONSE, <b>--minimum_response</b> MINIMUM_RESPONSE</dt> 
<dd>Minimum response: Any response lower than this will be ignored when plotting</dd> 
<dt><b>-no_platform_name_in_legend</b></dt> 
<dd>No platform name in legend</dd> 
<dt><b>--title</b> TITLE</dt> 
<dd>Plot title</dd> 
<dt><b>--wavelength_resolution</b> WAVELENGTH_RESOLUTION</dt> 
<dd>The step in wavelength (nanometers) when scanning the spectral range trying to find bands</dd> 
<dt><b>-o</b> FILENAME, <b>--filename</b> FILENAME</dt> 
<dd>Output plot file name</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Turn logging on</dd> 
<dt><b>--bandname</b> BANDNAME, <b>-b</b> BANDNAME</dt> 
<dd>The sensor band name</dd> 
<dt><b>--wavelength</b> WAVELENGTH, <b>-w</b> WAVELENGTH</dt> 
<dd>the approximate spectral wavelength in micron</dd> 
<dt><b>--range</b> [RANGE [RANGE ...]], <b>-r</b> [RANGE [RANGE ...]]</dt> 
<dd>The wavelength range for the plot</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>composite_rsr_plot</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>composite_rsr_plot</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info composite_rsr_plot</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
