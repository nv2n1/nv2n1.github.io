---
title: "i.evapo.pm(1)"
name: "i-evapo-pm"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-evapo-pm/"
description: "i.evapo.pm – Computes potential evapotranspiration calculation with hourly Penman-Monteith."
---

<p><i></i><b>i.evapo.pm</b> - Computes potential evapotranspiration calculation with hourly Penman-Monteith.</p> <h2>KEYWORDS</h2>
<p>imagery, evapotranspiration</p> <h2>SYNOPSIS</h2>
<p>i.evapo.pm i.evapo.pm --help i.evapo.pm [-zn] elevation=name temperature=name relativehumidity=name windspeed=name netradiation=name cropheight=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-z</b></dt> 
<dd>Set negative evapotranspiration to zero</dd> 
<dt><b>-n</b></dt> 
<dd>Use Night-time</dd> 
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
<dd>Name of input elevation raster map [m a.s.l.]</dd> 
<dt><b>temperature</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input temperature raster map [C]</dd> 
<dt><b>relativehumidity</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input relative humidity raster map [%]</dd> 
<dt><b>windspeed</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input wind speed raster map [m/s]</dd> 
<dt><b>netradiation</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input net solar radiation raster map [MJ/m2/h]</dd> 
<dt><b>cropheight</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input crop height raster map [m]</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map [mm/h]</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.evapo.pm</i>, given the vegetation height (hc), humidity (RU), wind speed at two meters height (WS), temperature (T), digital terrain model (DEM), and net radiation (NSR) raster input maps, calculates the potential evapotranspiration map (EPo).</p>
<p>Optionally the user can activate a flag (-z) that allows him setting to zero all of the negative evapotranspiration cells; in fact these negative values motivated by the condensation of the air water vapour content, are sometime undesired because they can produce computational problems. The usage of the flag -n detect that the module is run in night hours and the appropriate soil heat flux is calculated.</p>
<p>The algorithm implements well known approaches: the hourly Penman-Monteith method as presented in Allen et al. (1998) for land surfaces and the Penman method (Penman, 1948) for water surfaces.</p>
<p>Land and water surfaces are idenfyied by Vh:</p> <ul> <li>where Vh gt 0 vegetation is present and evapotranspiration is calculated;</li> <li>where Vh = 0 bare ground is present and evapotranspiration is calculated;</li> <li>where Vh lt 0 water surface is present and evaporation is calculated.</li>
</ul> <p>For more details on the algorithms see [1,2,3].</p> <h2>NOTES</h2>
<p>Net solar radiation map in MJ/(m2*h) can be computed from the combination of the r.sun , run in mode 1, and the <i>r.mapcalc</i> commands.</p>
<p>The sum of the three radiation components outputted by r.sun (beam, diffuse, and reflected) multiplied by the Wh to Mj conversion factor (0.0036) and optionally by a clear sky factor [0-1] allows the generation of a map to be used as an NSR input for the <i>i.evapo.PM</i> command.</p>
<p>Example: <br/>
</p>
<pre>r.sun -s elevin=dem aspin=aspect slopein=slope lin=2 albedo=alb_Mar \
      incidout=out beam_rad=beam diff_rad=diffuse refl_rad=reflected \
      day=73 time=13:00 dist=100;
r.mapcalc &quot;NSR = 0.0036 * (beam + diffuse + reflected)&quot;
</pre> <h2>REFERENCES</h2>
<p>[1] Cannata M., 2006. GIS embedded approach for Free &amp; Open Source Hydrological Modelling. PhD thesis, Department of Geodesy and Geomatics, Polytechnic of Milan, Italy.</p>
<p>[2] Allen, R.G., L.S. Pereira, D. Raes, and M. Smith. 1998. Crop Evapotranspiration: Guidelines for computing crop water requirements. Irrigation and Drainage Paper 56, Food and Agriculture Organization of the United Nations, Rome, pp. 300</p>
<p>[3] Penman, H. L. 1948. Natural evaporation from open water, bare soil and grass. Proc. Roy. Soc. London, A193, pp. 120-146.</p> <h2>SEE ALSO</h2>
<p>The HydroFOSS project at IST-SUPSI (Institute of Earth Sciences - University school of applied science for the Southern Switzerland) <br/> <i></i> <i>i.evapo.mh,</i> <i>i.evapo.time,</i> <i>r.sun,</i> <i>r.mapcalc</i> <i></i></p> <h2>AUTHORS</h2>
<p>Original version of program: The HydroFOSS project, 2006, IST-SUPSI. (http://istgis.ist.supsi.ch:8001/geomatica/index.php?id=1) <i>Massimiliano Cannata, Scuola Universitaria Professionale della Svizzera Italiana - Istituto Scienze della Terra</i> <br/> <i>Maria A. Brovelli, Politecnico di Milano - Polo regionale di Como</i></p>
<p>Contact: Massimiliano Cannata</p> <h2>SOURCE CODE</h2>
<p>Available at: i.evapo.pm source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
