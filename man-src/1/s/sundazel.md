---
title: "sundazel(1)"
name: "sundazel"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sundazel/"
description: "sundazel – Compute the time of Solar passage"
---

<p>sundazel – Compute the time of Solar passage</p> <h2>SYNOPSIS</h2>
<pre><code>sundazel [&lt;option&gt;] [&lt;yyyymmdd&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>sundazel computes the local time of the Sun's passage through the specified apparent longitude or latitude in a user-defined coordinate system, for the specified location on the specified date (default today).</p>
<p>The Sun's apparent hour angle, azimuth, elevation, and the longitude and latitude in user coordinates are also printed, in degrees. Refraction is accounted for.</p>
<p>sundazel may also be used to compute the time of sunrise and set, the Sun's right ascension and declination, and the Equation of Time.</p> <h2>OPTIONS</h2>
<p><b>-p</b> &lt;option&gt;</p>
<dl> 
 
<dd>The Solar passage required and, if relevant, the coordinate value in degrees:</dd>
</dl>
<dl> 
<dt>sunrise</dt> 
<dd>Sunrise.</dd> 
<dt>sunset</dt> 
<dd>Sunset.</dd> 
<dt>lng=&lt;lng&gt;</dt> 
<dd>Longitude of the Sun in the user-defined coordinate system.</dd> 
<dt>lat=&lt;lat&gt;</dt> 
<dd>Latitude of the Sun in the user-defined coordinate system.</dd>
</dl>
<p><b>-l</b> &lt;lng&gt;,&lt;lat&gt;</p>
<dl> 
 
<dd>Longitude and latitude of the observer.</dd>
</dl>
<p><b>-t</b> &lt;tz&gt;</p>
<dl> 
 
<dd>The observer's time zone, positive east of Greenwich (hr).</dd>
</dl>
<p><b>-u</b> &lt;az&gt;,&lt;el&gt;,&lt;zlng&gt;</p>
<dl> 
 
<dd>Azimuth and elevation of the pole of the user-defined coordinate system, and the longitude of the zenith (deg). See below.</dd>
</dl>
<dl> 
<dt><b>-n</b></dt> 
<dd>Set the user-defined coordinate system as one with pole due north on the horizon, with zero of longitude at the zenith.</dd> 
<dt><b>-w</b></dt> 
<dd>Set the user-defined coordinate system as one with pole due west on the horizon, with zero of longitude at the zenith.</dd> 
<dt><b>-v</b></dt> 
<dd>Also print the Sun's right ascension, declination (deg), and the Equation of Time (min).</dd>
</dl>
<p>The user-defined coordinate system is a right-handed spherical coordinate system with its pole at the specified azimuth and elevation, and with zenith having the specified longitude. If omitted, the default is a right-handed system with its pole at the zenith and prime meridian due north, i.e. similar to azimuth and elevation except that longitude increases in the reverse sense to azimuth, i.e. from north through west rather than north through east.</p>
<p>Setting a range of azimuth or elevation often provides a poor criterion for timing the passage of the Sun, for example in determining when it shines directly through a skylight, or when an awning casts a shadow on a particular point on the ground. In such cases the projection of the skylight or awning from the ground onto the sky should be considered. Some other coordinate system may provide a better fit to the region of the sky thereby defined. For example, the passage of the Sun across a skylight oriented at azimuth alpha might be handled via a coordinate system with pole on the horizon at that azimuth and considering the Sun's passage through a range of longitude in this system. Perhaps better might be to use a coordinate system with pole at alpha-90 and considering a range of latitude.</p>
<p>Sunrise and sunset correspond to first/last contact of the Sun's limb on the horizon, corresponding to apparent elevation <b>-0</b>.27 deg (true elevation <b>-0</b>.79 deg). If no options are specified, the default is to calculate the time of sunset. If more than one p option is specified, only the last is effective.</p>
