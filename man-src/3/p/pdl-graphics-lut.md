---
title: "PDL::Graphics::LUT(3)"
name: "pdl-graphics-lut"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-graphics-lut/"
description: "PDL::Graphics::LUT – provides access to a number of look-up tables"
---

<p>PDL::Graphics::LUT – provides access to a number of look-up tables</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL::Graphics::PGPLOT;
 use PDL::Graphics::LUT;
 # what tables are available
 my @tables = lut_names();
 # get the reversed colour table 'smooth',
 # with the gamma intensity ramp
 my ( $l, $r, $g, $b ) = lut_data( 'smooth', 1, 'gamma' );
 # use the table idl5 in ctab
 ctab( lut_data('idl5') );</code></pre><h2>DESCRIPTION</h2>
<p>PDL::Graphics::LUT contains a number of colour look-up tables (in rgb format) and intensity ramps, and provides routines to access this data. The format of the data is suitable for use by ctab.</p>
<p>Unlike the initial release of the package, the data tables are now stored within the PDL distribution as FITS files (see &quot;$tabledir&quot; and &quot;$rampdir&quot;), rather than in the module itself. Changes to these directories will be picked up on the next call to one of the package functions.</p> <h2>FUNCTIONS</h2> <h3><b>lut_names()</b></h3>
<p>Return, as a list, the names of the available colour tables.</p>

<pre> @tables = lut_names();
</pre> <h3><b>lut_ramps()</b></h3>
<p>Return, as a list, the names of the available intensity ramps.</p>

<pre> @ramps = lut_ramps();
</pre> <h3><b>lut_data()</b></h3>
<p>Load in the requested colour table and intensity ramp.</p>

<pre> my ( $l, $r, $g, $b ) = lut_data( $table, [ $reverse, [ $ramp ] ] );
</pre>
<p>Returns the levels and r, g, b components of the colour table $table. If $reverse is 1 (defaults to <b>0</b> if not supplied), then the r, g, and b components are reversed before being returned. If not supplied, $ramp defaults to <b>&quot;ramp&quot;</b> (this is a linear intensity ramp).</p>
<p>The returned values are ndarrays containing values in the range 0 to 1 inclusive, and are floats.</p> <h2>VARIABLES</h2> <h3>$tabledir</h3>
<p>The directory in which the colour tables (in rgb format) are stored.</p> <h3>$rampdir</h3>
<p>The directory in which the intensity ramps are stored.</p> <h3>$suffix</h3>
<p>The suffix for the data files in $tabledir and $rampdir.</p> <h2>FURTHER INFORMATION</h2>
<p>The colour tables were taken from the STARLINK GAIA package, and are provided under the GNU copyleft. See http://star-www.rl.ac.uk/ and http://star-www.dur.ac.uk/~pdraper/ for more details.</p> <h2>AUTHOR</h2>
<p>Doug Burke (djburke@cpan.org), with thanks to Peter Draper/STARLINK for providing the colour-table data, and Christian Soeller and Karl Glazebrook for their help.</p>
<p>All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation under certain conditions. For details, see the file COPYING in the PDL distribution. If this file is separated from the PDL distribution, the copyright notice should be included in the file.</p>
