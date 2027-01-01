---
title: "r.geomorphon(1)"
name: "r-geomorphon"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-geomorphon/"
description: "r.geomorphon – Calculates geomorphons (terrain forms) and associated geometry using machine vision approach."
---

<p><i></i><b>r.geomorphon</b> - Calculates geomorphons (terrain forms) and associated geometry using machine vision approach.</p> <h2>KEYWORDS</h2>
<p>raster, geomorphons, terrain patterns, machine vision geomorphometry</p> <h2>SYNOPSIS</h2>
<p>r.geomorphon r.geomorphon --help r.geomorphon [-me] elevation=name [forms=name] [ternary=name] [positive=name] [negative=name] [intensity=name] [exposition=name] [range=name] [variance=name] [elongation=name] [azimuth=name] [extend=name] [width=name] search=integer skip=integer flat=float dist=float [comparison=string] [coordinates=east,north] [profiledata=name] [profileformat=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-m</b></dt> 
<dd>Use meters to define search units (default is cells)</dd> 
<dt><b>-e</b></dt> 
<dd>Use extended form correction</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>elevation</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input elevation raster map</dd> 
<dt><b>forms</b>=<i>name</i></dt> 
<dd>Most common geomorphic forms</dd> 
<dt><b>ternary</b>=<i>name</i></dt> 
<dd>Code of ternary patterns</dd> 
<dt><b>positive</b>=<i>name</i></dt> 
<dd>Code of binary positive patterns</dd> 
<dt><b>negative</b>=<i>name</i></dt> 
<dd>Code of binary negative patterns</dd> 
<dt><b>intensity</b>=<i>name</i></dt> 
<dd>Rasters containing mean relative elevation of the form</dd> 
<dt><b>exposition</b>=<i>name</i></dt> 
<dd>Rasters containing maximum difference between extend and central cell</dd> 
<dt><b>range</b>=<i>name</i></dt> 
<dd>Rasters containing difference between max and min elevation of the form extend</dd> 
<dt><b>variance</b>=<i>name</i></dt> 
<dd>Rasters containing variance of form boundary</dd> 
<dt><b>elongation</b>=<i>name</i></dt> 
<dd>Rasters containing local elongation</dd> 
<dt><b>azimuth</b>=<i>name</i></dt> 
<dd>Rasters containing local azimuth of the elongation</dd> 
<dt><b>extend</b>=<i>name</i></dt> 
<dd>Rasters containing local extend (area) of the form</dd> 
<dt><b>width</b>=<i>name</i></dt> 
<dd>Rasters containing local width of the form</dd> 
<dt><b>search</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Outer search radius <br/> Default: <i>3</i></dd> 
<dt><b>skip</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Inner search radius <br/> Default: <i>0</i></dd> 
<dt><b>flat</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Flatness threshold (degrees) <br/> Default: <i>1</i></dd> 
<dt><b>dist</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Flatness distance, zero for none <br/> Default: <i>0</i></dd> 
<dt><b>comparison</b>=<i>string</i></dt> 
<dd>Comparison mode for zenith/nadir line-of-sight search <br/> Options: <i>anglev1, anglev2, anglev2_distance</i> <br/> Default: <i>anglev1</i></dd> 
<dt><b>coordinates</b>=<i>east,north</i></dt> 
<dd>Coordinates to profile</dd> 
<dt><b>profiledata</b>=<i>name</i></dt> 
<dd>Profile output file name (&quot;-&quot; for stdout)</dd> 
<dt><b>profileformat</b>=<i>string</i></dt> 
<dd>Profile output format <br/> Options: <i>json, yaml, xml</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.geomorphon</i> calculates terrain forms using machine-vison technique called geomorphons.</p> <h3>What is geomorphon:</h3>
<p>Geomorphon is a new concept of presentation and analysis of terrain forms. This concept utilises 8-tuple pattern of the visibility neighbourhood and breaks well known limitation of standard calculus approach where all terrain forms cannot be detected in a single window size. The pattern arises from a comparison of a focus pixel with its eight neighbors starting from the one located to the east and continuing counterclockwise producing ternary operator. For example, a tuple {+,-,-,-,0,+,+,+} describes one possible pattern of relative measures {higher, lower, lower, lower, equal, higher, higher, higher} for pixels surrounding the focus pixel. It is important to stress that the visibility neighbors are <b>not necessarily an immediate neighbors</b> of the focus pixel in the grid, but the pixels determined from <b>the line-of-sight</b> principle along the eight principal directions. This principle relates surface relief and horizontal distance by means of so-called zenith and nadir angles along the eight principal compass directions. The ternary operator converts the information contained in all the pairs of zenith and nadir angles into the ternary pattern (8-tuple). The result depends on the values of two parameters: search radius (L) and relief threshold (d). The search radius is the maximum allowable distance for calculation of zenith and nadir angles. The relief threshold is a minimum value of difference between LOSs angle (zenith and nadir) that is considered significantly different from the horizon. Two lines-of-sight are necessary due to zenith LOS only, does not detect positive forms correctly.</p>
<p>There are 3**8 = 6561 possible ternary patterns (8-tuples). By removing all patterns that are the result of either rotation or reflection of other patterns, a set of 498 patterns remains, referred to as geomorphons. This is a comprehensive and exhaustive set of idealized landforms that are independent of the size, relief, and orientation of the actual landform.</p>
<p>Form recognition depends on two free parameters: <b>Search radius</b> and <b>flatness threshold</b>. Using larger values of L and is tantamount to terrain classification from a higher and wider perspective, whereas using smaller values of L and is tantamount to terrain classification from a local point of view. A character of the map depends on the value of L. Using small value of L results in the map that correctly identifies landforms if their size is smaller than L; landforms having larger sizes are broken down into components. Using larger values of L allows simultaneous identification of landforms on variety of sizes in expense of recognition smaller, second-order forms. There are two additional parameters: <b>skip radius</b> used to eliminate impact of small irregularities. On the contrary <b>flatness distance</b> eliminates the impact of very high distance (in meters) of search radius which may not detect elevation difference if this is at very far distance. Important especially with low resolution DEMS.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b></dt> 
<dd>All distance parameters (search, skip, flat distances) are supplied as meters instead of cells (default). To avoid situation when supplied distances is smaller than one cell program first check if supplied distance is longer than one cell in both NS and WE directions. For LatLong projection only NS distance checked, because in latitude angular unit comprise always bigger or equal distance than longitude one. If distance is supplied in cells, For all projections is recalculated into meters according formula: number_of_cells*resolution_along_NS_direction. It is important if geomorphons are calculated for large areas in LatLong projection.</dd> 
<dt><b>elevation</b></dt> 
<dd>Digital elevation model. Data can be of any type and any projection. During calculation DEM is stored as floating point raster.</dd> 
<dt><b>search</b></dt> 
<dd>Determines length on the geodesic distances in all eight directions where line-of-sight is calculated. To speed up calculation is determines only these cells which centers falls into the distance.</dd> 
<dt><b>skip</b></dt> 
<dd>Determines length on the geodesic distances at the beginning of calculation all eight directions where line-of-sight is yet calculated. To speed up calculation this distance is always recalculated into number of cell which are skipped at the beginning of every line-of-sight and is equal in all direction. This parameter eliminates forms of very small extend, smaller than skip parameter.</dd> 
<dt><b>flat</b></dt> 
<dd>The difference (in degrees) between zenith and nadir line-of-sight which indicate flat direction. If higher threshold produce more flat maps. If resolution of the map is low (more than 1 km per cell) threshold should be very small (much smaller than 1 degree) because on such distance 1 degree of difference means several meters of high difference.</dd> 
<dt><b>dist</b></dt> 
<dd>Flat distance. This is additional parameter defining the distance above which the threshold starts to decrease to avoid problems with pseudo-flat line-of-sights if real elevation difference appears on the distance where its value is higher (TO BE CORRECTED).</dd> 
<dt><b>comparison</b></dt> 
<dd>Comparison mode for zenith/nadir line-of-sight search. &quot;anglev1&quot; is the original r.geomorphon comparison mode. &quot;anglev2&quot; is an improved mode, which better handles angle thresholds and zenith/nadir angles that are exactly equal. &quot;anglev2_distance&quot; in addition to that takes the zenith/nadir distances into account when the angles are exactly equal.</dd> 
<dt><b>forms</b></dt> 
<dd>Returns geomorphic map with 10 most popular terrestrial forms. Legend for forms, its definition by the number of <i>+</i> and <i>-</i> and its idealized visualisation are presented at the image.</dd>
</dl> <h3>Forms represented by geomorphons:</h3>
<dl> 
<dt><b>ternary</b></dt> 
<dd>returns code of one of 498 unique ternary patterns for every cell. The code is a decimal representation of 8-tuple minimalised patterns written in ternary system. Full list of patterns is available in source code directory as patterns.txt. This map can be used to create alternative form classification using supervised approach.</dd> 
<dt><b>positive</b> and <b>negative</b></dt> 
<dd>returns codes binary patterns for zenith (positive) and nadir (negative) line of sights. The code is a decimal representation of 8-tuple minimalised patterns written in binary system. Full list of patterns is available in source code directory as patterns.txt.</dd> 
<dt><b>coordinates</b></dt> 
<dd>The central point of a single geomorphon to profile. The central point must be within the computational region, which should be large enough to accommodate the search radius. Setting the region larger than that will not produce more accurate data, but in the current implementation will slow the computation down. For the best results remember to align the region to the raster cells. Profiling is mutually exclusive with any raster outputs, but other parameters and flags (such as <b>elevation</b>, <b>search</b>, <b>comparison</b>, <b>-m</b> and <b>-e</b>) work as usual.</dd> 
<dt><b>profiledata</b></dt> 
<dd>The output file name for the complete profile data, &quot;-&quot; means to write to the standard output. The data is in a machine-readable format and it includes assorted values describing the computation context and parameters, as well as its intermediate and final results.</dd> 
<dt><b>profileformat</b></dt> 
<dd>Format of the profile data: &quot;json&quot;, &quot;yaml&quot; or &quot;xml&quot;.</dd>
</dl>
<p><i>NOTE: parameters below are experimental. The usefulness of these parameters are currently under investigation.</i></p>
<dl> 
<dt><b>intensity</b></dt> 
<dd>returns average difference between central cell of geomorphon and eight cells in visibility neighbourhood. This parameter shows local (as is visible) exposition/abasement of the form in the terrain.</dd> 
<dt><b>range</b></dt> 
<dd>returns difference between minimum and maximum values of visibility neighbourhood.</dd> 
<dt><b>variance</b></dt> 
<dd>returns variance (difference between particular values and mean value) of visibility neighbourhood.</dd> 
<dt><b>extend</b></dt> 
<dd>returns area of the polygon created by the 8 points where line-of-sight cuts the terrain (see image in description section).</dd> 
<dt><b>azimuth</b></dt> 
<dd>returns orientation of the polygon constituting geomorphon. This orientation is currently calculated as a orientation of least square fit line to the eight verticles of this polygon.</dd> 
<dt><b>elongation</b></dt> 
<dd>returns proportion between sides of the bounding box rectangle calculated for geomorphon rotated to fit least square line.</dd> 
<dt><b>width</b></dt> 
<dd>returns length of the shorter side of the bounding box rectangle calculated for geomorphon rotated to fit least square line.</dd>
</dl> <h2>NOTES</h2>
<p>From computational point of view there are no limitations of input DEM and free parameters used in calculation. However, in practice there are some issues on DEM resolution and search radius. Low resolution DEM especially above 1 km per cell requires smaller than default flatness threshold. On the other hand, only forms with high local elevation difference will be detected correctly. It results from fact that on very high distance (of order of kilometers or higher) even relatively high elevation difference will be recognized as flat. For example at the distance of 8 km (8 cells with 1 km resolution DEM) an relative elevation difference of at least 136 m is required to be noticed as non-flat. Flatness distance threshold may be helpful to avoid this problem.</p> <h2>EXAMPLES</h2> <h3>Geomorphon calculation: extraction of terrestrial landforms</h3>
<p>Geomorphon calculation example using the EU DEM 25m: <br/>
</p>
<pre>g.region raster=eu_dem_25m -p
r.geomorphon elevation=eu_dem_25m forms=eu_dem_25m_geomorph
# verify terrestrial landforms found in DEM
r.category eu_dem_25m_geomorph
 1  flat
 2  peak
 3  ridge
 4  shoulder
 5  spur
 6  slope
 7  hollow
 8  footslope
 9  valley
 10 pit
</pre> <h3>Extraction of peaks</h3>
<p>Using the resulting terrestrial landforms map, single landforms can be extracted, e.g. the peaks, and converted into a vector point map: <br/>
</p>
<pre>r.mapcalc expression=&quot;eu_dem_25m_peaks = if(eu_dem_25m_geomorph == 2, 1, null())&quot;
r.thin input=eu_dem_25m_peaks output=eu_dem_25m_peaks_thinned
r.to.vect input=eu_dem_25m_peaks_thinned output=eu_dem_25m_peaks type=point
v.info input=eu_dem_25m_peaks
</pre> <h2>REFERENCES</h2> <ul> <li>Stepinski, T., Jasiewicz, J., 2011, Geomorphons - a new approach to classification of landform, in : Eds: Hengl, T., Evans, I.S., Wilson, J.P., and Gould, M., Proceedings of Geomorphometry 2011, Redlands, 109-112 (PDF)</li> <li>Jasiewicz, J., Stepinski, T., 2013, Geomorphons - a pattern recognition approach to classification and mapping of landforms, Geomorphology, vol. 182, 147-156 (DOI: 10.1016/j.geomorph.2012.11.005)</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>r.param.scale</i> <i></i></p> <h2>AUTHORS</h2>
<p>Jarek Jasiewicz, Tomek Stepinski (merit contribution)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.geomorphon source code (history)</p>
<p>Latest change: Monday Nov 17 13:07:11 2025 in commit: 66c1733a055484761c1c25bdec937ebf0b31f00e</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
