---
title: "ascii2ascii_UTM(1)"
name: "ascii2ascii_utm"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ascii2ascii_utm/"
description: "ascii2ascii_UTM – transforms (lat,lon,h) files into UTM coordinates"
---

<p>ascii2ascii_UTM – transforms (lat,lon,h) files into UTM coordinates</p> <h2>DESCRIPTION</h2>
<p>ascii2ascii_UTM v1.0 Doris software, bert kampes, (c)1999-2003</p>
<dl> 
 
<dd>USAGE:</dd>
</dl>
<dl> 
<dt>ascii2ascii_UTM</dt> 
<dd>ascii3column +zone=utmzone</dd> 
<dt>This program transforms the WGS84 &quot;longitude</dt> 
<dd>latitude height&quot; 3 column</dd>
<dd>ascii file of Doris (created with philamh2ascii) to UTM coordinates using proj. (longitude=lambda, latitude=phi) First use program lonlathei2ascii to create the 3 column ascii input file.</dd> 
 
<dd>THe UTM zone needs to be specified as in the example. Alternatively, one could specify +lon_0=-114 for example (see proj manual).</dd></dl>
<dl> 
<dt>This script can serve as an example.</dt> 
<dd>If you want to have another projection,</dd>
<dd>see the manual of proj and cs2cs how to do this.</dd> 
 
<dd>EXAMPLE:</dd></dl>
<dl> 
<dt>ascii2ascii_UTM lonlathei.dat +utm_zone=33</dt> 
<dd>xyz_utm.dat</dd>
<dd>See also: http://www.remotesensing.org/proj</dd> 
 
<dd>USAGE:</dd></dl>
<dl> 
<dt>ascii2ascii_UTM</dt> 
<dd>ascii3column +zone=utmzone</dd> 
<dt>This program transforms the WGS84 &quot;longitude</dt> 
<dd>latitude height&quot; 3 column</dd>
<dd>ascii file of Doris (created with philamh2ascii) to UTM coordinates using proj. (longitude=lambda, latitude=phi) First use program lonlathei2ascii to create the 3 column ascii input file.</dd> 
 
<dd>THe UTM zone needs to be specified as in the example. Alternatively, one could specify +lon_0=-114 for example (see proj manual).</dd></dl>
<dl> 
<dt>This script can serve as an example.</dt> 
<dd>If you want to have another projection,</dd>
<dd>see the manual of proj and cs2cs how to do this.</dd> 
 
<dd>EXAMPLE:</dd></dl>
<dl> 
<dt>ascii2ascii_UTM lonlathei.dat +utm_zone=33</dt> 
<dd>xyz_utm.dat</dd>
<dd>See also: http://www.remotesensing.org/proj</dd></dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>ascii2ascii_UTM</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>ascii2ascii_UTM</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info ascii2ascii_UTM</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
