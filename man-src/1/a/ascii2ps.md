---
title: "ascii2ps(1)"
name: "ascii2ps"
section: "1"
letter: "a"
url: "/docs/linux/man/1-ascii2ps/"
description: "ascii2ps – create a postscript file of the data in the 3 column ASCII input file"
---

<p>ascii2ps – create a postscript file of the data in the 3 column ASCII input file</p> <h2>DESCRIPTION</h2>
<p>ascii2ps v1.1 Doris software, TUDELFT, (c)1999-2009</p>
<dl> 
 
<dd>USAGE:</dd>
</dl>
<dl> 
<dt>ascii2ps</dt> 
<dd>3col_asciifile</dd>
<dd>Create a postscript file of the data in the 3 column ASCII input file containing &quot;lon lat hei&quot; triplets (output of lonlathei2ascii program). GMT is used to interpolate these irregularly distributed data to a grid.</dd> 
 
<dd>This script is intended to be transparent and understandable. Please adapt this script to your own needs. (lambda=longitude). For example, here one could easily set the correct approximate height of the terrain.</dd> 
 
<dd>The output is a postscript file named &quot;temp.ps&quot;.</dd> 
 
<dd>The steps foreseen to be taken are:</dd> 
 
<dd>[before running this, create a three column ascii file with lon lat hei</dd> 
 
<dd>using philamh2ascii program. AND optionally convert this 3 column file to UTM coordinates using ascii2ascii_UTM</dd> 
 
<dd>] 2) Call GMT program xyz2grd to perform interpolation of this data.</dd> 
 
<dd>the number of points in the output grid is 300.</dd> 
 
<dd>3) call GMT program cpt to create a color table 4) call GMT program to create a postscript file 5) call ghostview to view output.</dd></dl>
<dl> 
<dt>This script can serve as an example.</dt> 
<dd>If you want to have another resolution</dd>
<dd>output grid, for example exactly 100x100 meters, then you will have to change this script. With the public domain software PROJ, you can easily convert the WGS coordinates (Doris output) to X,Y values, and then use this script. See the script ascii2ascii_UTM for an example how to do this for WGS to UTM coordinates conversion.</dd> 
 
<dd>DEPENDENCIES:</dd> 
 
<dd>GMT tools (gmtset, minmax, xyz2grd, grd2cpt, psbasemap</dd> 
 
<dd>psscale, grdgradient, psmask, grdimage, pscoast)</dd> 
 
<dd>standard UNIX (echo, csh, rm, etc.) ghostview</dd> 
 
<dd>EXAMPLE:</dd> 
 
<dd>ascii2ps lonlathei.dat</dd> 
 
<dd>ascii2ps xyz_UTM.dat</dd> 
 
<dd>SEE ALSO:</dd> 
 
<dd>cpxfiddle, http://gmt.soest.hawaii.edu/</dd> 
 
<dd>USAGE:</dd></dl>
<dl> 
<dt>ascii2ps</dt> 
<dd>3col_asciifile</dd>
<dd>Create a postscript file of the data in the 3 column ASCII input file containing &quot;lon lat hei&quot; triplets (output of lonlathei2ascii program). GMT is used to interpolate these irregularly distributed data to a grid.</dd> 
 
<dd>This script is intended to be transparent and understandable. Please adapt this script to your own needs. (lambda=longitude). For example, here one could easily set the correct approximate height of the terrain.</dd> 
 
<dd>The output is a postscript file named &quot;temp.ps&quot;.</dd> 
 
<dd>The steps foreseen to be taken are:</dd> 
 
<dd>[before running this, create a three column ascii file with lon lat hei</dd> 
 
<dd>using philamh2ascii program. AND optionally convert this 3 column file to UTM coordinates using ascii2ascii_UTM</dd> 
 
<dd>] 2) Call GMT program xyz2grd to perform interpolation of this data.</dd> 
 
<dd>the number of points in the output grid is 300.</dd> 
 
<dd>3) call GMT program cpt to create a color table 4) call GMT program to create a postscript file 5) call ghostview to view output.</dd></dl>
<dl> 
<dt>This script can serve as an example.</dt> 
<dd>If you want to have another resolution</dd>
<dd>output grid, for example exactly 100x100 meters, then you will have to change this script. With the public domain software PROJ, you can easily convert the WGS coordinates (Doris output) to X,Y values, and then use this script. See the script ascii2ascii_UTM for an example how to do this for WGS to UTM coordinates conversion.</dd> 
 
<dd>DEPENDENCIES:</dd> 
 
<dd>GMT tools (gmtset, minmax, xyz2grd, grd2cpt, psbasemap</dd> 
 
<dd>psscale, grdgradient, psmask, grdimage, pscoast)</dd> 
 
<dd>standard UNIX (echo, csh, rm, etc.) ghostview</dd> 
 
<dd>EXAMPLE:</dd> 
 
<dd>ascii2ps lonlathei.dat</dd> 
 
<dd>ascii2ps xyz_UTM.dat</dd> 
 
<dd>SEE ALSO:</dd> 
 
<dd>cpxfiddle, http://gmt.soest.hawaii.edu/</dd></dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>ascii2ps</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>ascii2ps</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info ascii2ps</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
