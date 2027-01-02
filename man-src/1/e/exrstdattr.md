---
title: "exrstdattr(1)"
name: "exrstdattr"
section: "1"
letter: "e"
url: "/docs/linux/man/1-exrstdattr/"
description: "exrstdattr – a utility for modifying OpenEXR standard attributes."
---

<p>exrstdattr – a utility for modifying OpenEXR standard attributes.</p> <h2>SYNOPSIS</h2>
<pre><code>exrstdattr [options] infile outfile</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>exrstdattr</b> command. This manual page was written for the Debian distribution because the original program does not have a manual page.</p>
<p><b>exrstdattr</b> reads an OpenEXR image from infile, sets the values of one or more standard attributes in the image's header, and saves the result in outfile. Note that infile and outfile must not refer to the same file (i.e. the program cannot edit an image file &quot;in place&quot;).</p>
 <h2>OPTIONS</h2>
<p>Options for setting attribute values include:</p>
<dl> 
<dt><b>-chromaticities f f f f f f f f</b></dt> 
<dd>CIE xy chromaticities for the red, green and blue primaries, and for the white point (8 floats)</dd> 
<dt><b>-whiteLuminance f</b></dt> 
<dd>white luminance, in candelas per square meter (float, &gt;= 0.0)</dd> 
<dt><b>-xDensity f</b></dt> 
<dd>horizontal output density, in pixels per inch (float, &gt;= 0.0)</dd> 
<dt><b>-owner s</b></dt> 
<dd>name of the owner of the image (string)</dd> 
<dt><b>-comments s</b></dt> 
<dd>additional information about the image (string)</dd> 
<dt><b>-capDate s</b></dt> 
<dd>date when the image was created or captured, in local time (string, formatted as YYYY:MM:DD hh:mm:ss)</dd> 
<dt><b>-utcOffset f</b></dt> 
<dd>offset of local time at capDate from UTC, in seconds (float, UTC == local time + x)</dd> 
<dt><b>-longitude f, -latitude f, -altitude f</b></dt> 
<dd>location where the image was recorded, in degrees east of Greenwich and north of the equator, and in meters above sea level (float)</dd> 
<dt><b>-focus f</b></dt> 
<dd>the camera's focus distance, in meters (float, &gt; 0, or &quot;infinity&quot;)</dd> 
<dt><b>-expTime f</b></dt> 
<dd>exposure time, in seconds (float, &gt;= 0)</dd> 
<dt><b>-aperture f</b></dt> 
<dd>lens apterture, in f-stops (float, &gt;= 0)</dd> 
<dt><b>-isoSpeed f</b></dt> 
<dd>effective speed of the film or image sensor that was used to record the image (float, &gt;= 0)</dd> 
<dt><b>-envmap s</b></dt> 
<dd>indicates that the image is an environment map (string, LATLONG or CUBE)</dd> 
<dt><b>-pixelAspectRatio f</b></dt> 
<dd>width divided by height of a pixel (float, &gt;= 0)</dd> 
<dt><b>-screenWindowWidth f</b></dt> 
<dd>width of the screen window (float, &gt;= 0)</dd> 
<dt><b>-screenWindowCenter f f</b></dt> 
<dd>center of the screen window (2 floats)</dd> 
<dt><b>-h</b></dt> 
<dd>prints these options  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Andrew Lau &lt;netsnipe@users.sourceforge.net&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
