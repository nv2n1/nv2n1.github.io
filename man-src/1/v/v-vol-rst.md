---
title: "v.vol.rst(1)"
name: "v-vol-rst"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-vol-rst/"
description: "v.vol.rst – Interpolates point data to a 3D raster map using regularized spline with tension (RST) algorithm."
---

<p><i></i><b>v.vol.rst</b> - Interpolates point data to a 3D raster map using regularized spline with tension (RST) algorithm.</p> <h2>KEYWORDS</h2>
<p>vector, voxel, surface, interpolation, RST, 3D, no-data filling</p> <h2>SYNOPSIS</h2>
<p>v.vol.rst v.vol.rst --help v.vol.rst [-c] input=name [cross_input=name] [wcolumn=name] [tension=float] [smooth=float] [smooth_column=name] [where=sql_query] [deviations=name] [cvdev=name] [maskmap=name] [segmax=integer] [npmin=integer] [npmax=integer] [dmin=float] [wscale=float] [zscale=float] [cross_output=name] [elevation=name] [gradient=name] [aspect_horizontal=name] [aspect_vertical=name] [ncurvature=name] [gcurvature=name] [mcurvature=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Perform a cross-validation procedure without volume interpolation</dd> 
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
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input 3D vector points map</dd> 
<dt><b>cross_input</b>=<i>name</i></dt> 
<dd>Name of input surface raster map for cross-section</dd> 
<dt><b>wcolumn</b>=<i>name</i></dt> 
<dd>Name of column containing w-values attribute to interpolate</dd> 
<dt><b>tension</b>=<i>float</i></dt> 
<dd>Tension parameter <br/> Default: <i>40.</i></dd> 
<dt><b>smooth</b>=<i>float</i></dt> 
<dd>Smoothing parameter <br/> Default: <i>0.1</i></dd> 
<dt><b>smooth_column</b>=<i>name</i></dt> 
<dd>Name of column with smoothing parameters</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword <br/> Example: income &lt; 1000 and population &gt;= 10000</dd> 
<dt><b>deviations</b>=<i>name</i></dt> 
<dd>Name for output deviations vector point map</dd> 
<dt><b>cvdev</b>=<i>name</i></dt> 
<dd>Name for output cross-validation errors vector point map</dd> 
<dt><b>maskmap</b>=<i>name</i></dt> 
<dd>Name of input raster map used as mask</dd> 
<dt><b>segmax</b>=<i>integer</i></dt> 
<dd>Maximum number of points in a segment <br/> Default: <i>50</i></dd> 
<dt><b>npmin</b>=<i>integer</i></dt> 
<dd>Minimum number of points for approximation in a segment (&gt;segmax) <br/> Default: <i>200</i></dd> 
<dt><b>npmax</b>=<i>integer</i></dt> 
<dd>Maximum number of points for approximation in a segment (&gt;npmin) <br/> Default: <i>700</i></dd> 
<dt><b>dmin</b>=<i>float</i></dt> 
<dd>Minimum distance between points (to remove almost identical points)</dd> 
<dt><b>wscale</b>=<i>float</i></dt> 
<dd>Conversion factor for w-values used for interpolation <br/> Default: <i>1.0</i></dd> 
<dt><b>zscale</b>=<i>float</i></dt> 
<dd>Conversion factor for z-values <br/> Default: <i>1.0</i></dd> 
<dt><b>cross_output</b>=<i>name</i></dt> 
<dd>Name for output cross-section raster map</dd> 
<dt><b>elevation</b>=<i>name</i></dt> 
<dd>Name for output elevation 3D raster map</dd> 
<dt><b>gradient</b>=<i>name</i></dt> 
<dd>Name for output gradient magnitude 3D raster map</dd> 
<dt><b>aspect_horizontal</b>=<i>name</i></dt> 
<dd>Name for output gradient horizontal angle 3D raster map</dd> 
<dt><b>aspect_vertical</b>=<i>name</i></dt> 
<dd>Name for output gradient vertical angle 3D raster map</dd> 
<dt><b>ncurvature</b>=<i>name</i></dt> 
<dd>Name for output change of gradient 3D raster map</dd> 
<dt><b>gcurvature</b>=<i>name</i></dt> 
<dd>Name for output Gaussian curvature 3D raster map</dd> 
<dt><b>mcurvature</b>=<i>name</i></dt> 
<dd>Name for output mean curvature 3D raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.vol.rst</i> interpolates values to a 3-dimensional raster map from 3-dimensional point data (e.g. temperature, rainfall data from climatic stations, concentrations from drill holes etc.) given in a 3-D vector point file named <b>input</b>.  The size of the output 3D raster map <b>elevation</b> is given by the current 3D region. Sometimes, the user may want to get a 2-D map showing a modelled phenomenon at a crossection surface. In that case, <b>cross_input</b> and <b>cross_output</b> options must be specified, with the output 2D raster map <b>cross_output</b> containing the crossection of the interpolated volume with a surface defined by <b>cross_input</b> 2D raster map. As an option, simultaneously with interpolation, geometric parameters of the interpolated phenomenon can be computed (magnitude of gradient, direction of gradient defined by horizontal and vertical angles), change of gradient, Gauss-Kronecker curvature, or mean curvature). These geometric parameters are saved as 3D raster maps <b>gradient, aspect_horizontal, aspect_vertical, ncurvature, gcurvature, mcurvature</b>, respectively. Maps <b>aspect_horizontal</b> and <b>aspect_vertical</b> are in degrees.</p>
<p>At first, data points are checked for identical positions and points that are closer to each other than given <b>dmin</b> are removed. Parameters <b>wscale</b> and <b>zscale</b> allow the user to re-scale the w-values and z-coordinates of the point data (useful e.g. for transformation of elevations given in feet to meters, so that the proper values of gradient and curvatures can be computed). Rescaling of z-coordinates (<b>zscale</b>) is also needed when the distances in vertical direction are much smaller than the horizontal distances; if that is the case, the value of <b>zscale</b> should be selected so that the vertical and horizontal distances have about the same magnitude.</p>
<p>Regularized spline with tension method is used in the interpolation. The <b>tension</b> parameter controls the distance over which each given point influences the resulting volume (with very high tension, each point influences only its close neighborhood and the volume goes rapidly to trend between the points). Higher values of tension parameter reduce the overshoots that can appear in volumes with rapid change of gradient. For noisy data, it is possible to define a global smoothing parameter, <b>smooth</b>. With the smoothing parameter set to zero (<b>smooth=0</b>) the resulting volume passes exactly through the data points. When smoothing is used, it is possible to output a vector map <b>deviations</b> containing deviations of the resulting volume from the given data.</p>
<p>The user can define a 2D raster map named <b>maskmap</b>, which will be used as a mask. The interpolation is skipped for 3-dimensional cells whose 2-dimensional projection has a zero value in the mask. Zero values will be assigned to these cells in all output 3D raster maps.</p>
<p>If the number of given points is greater than 700, segmented processing is used. The region is split into 3-dimensional &quot;box&quot; segments, each having less than <b>segmax</b> points and interpolation is performed on each segment of the region. To ensure the smooth connection of segments, the interpolation function for each segment is computed using the points in the given segment and the points in its neighborhood. The minimum number of points taken for interpolation is controlled by <b>npmin</b> , the value of which must be larger than <b>segmax</b> and less than 700. This limit of 700 was selected to ensure the numerical stability and efficiency of the algorithm.</p> <h3>SQL support</h3>
<p>Using the <b>where</b> parameter, the interpolation can be limited to use only a subset of the input vectors. <br/>
</p>
<pre># preparation as in above example
v.vol.rst elevrand_3d wcol=soilrange elevation=soilrange zscale=100 where=&quot;soilrange &gt; 3&quot;
</pre> <h3>Cross validation procedure</h3>
<p>Sometimes it can be difficult to figure out the proper values of interpolation parameters. In this case, the user can use a crossvalidation procedure using <b>-c</b> flag (a.k.a. &quot;jack-knife&quot; method) to find optimal parameters for given data. In this method, every point in the input point file is temporarily excluded from the computation and interpolation error for this point location is computed. During this procedure no output grid files can be simultanuously computed. The procedure for larger datasets may take a very long time, so it might be worth to use just a sample data representing the whole dataset.</p>
<p><i>Example</i> <i>(based on Slovakia3d dataset):</i></p>

<pre>v.info -c precip3d
g.region n=5530000 s=5275000 w=4186000 e=4631000 res=500 -p
v.vol.rst -c input=precip3d wcolumn=precip zscale=50 segmax=700 cvdev=cvdevmap tension=10
v.db.select cvdevmap
v.univar cvdevmap col=flt1 type=point
</pre><p>Based on these results, the parameters will have to be optimized. It is recommended to plot the CV error as curve while modifying the parameters.</p><p>The best approach is to start with <b>tension</b>, <b>smooth</b> and <b>zscale</b> with rough steps, or to set <b>zscale</b> to a constant somewhere between 30-60. This helps to find minimal RMSE values while then finer steps can be used in all parameters. The reasonable range is <b>tension</b>=10...100, <b>smooth</b>=0.1...1.0, <b>zscale</b>=10...100.</p>
<p>In <i>v.vol.rst</i> the tension parameter is much more sensitive to changes than in <i>v.surf.rst</i>, therefore the user should always check the result by visual inspection. Minimizing CV does not always provide the best result, especially when the density of data are insufficient. Then the optimal result found by CV is an oversmoothed surface.</p> <h2>NOTES</h2>
<p>The vector points map must be a 3D vector map (x, y, z as geometry). The module v.in.db can be used to generate a 3D vector map from a table containing x,y,z columns. Also, the input data should be in a projected coordinate system, such as Universal Transverse Mercator. The module does not appear to have support for geographic (Lat/Long) coordinates as of May 2009.</p>
<p><i>v.vol.rst</i> uses regularized spline with tension for interpolation from point data (as described in Mitasova and Mitas, 1993). The implementation has an improved segmentation procedure based on Oct-trees which enhances the efficiency for large data sets.</p>
<p>Geometric parameters - magnitude of gradient (<b>gradient</b>), horizontal (<b>aspect_horizontal</b>) and vertical (<b>aspect_vertical)</b>aspects, change of gradient (<b>ncurvature</b>), Gauss-Kronecker (<b>gcurvature</b>) and mean curvatures (<b>mcurvature</b>) are computed directly from the interpolation function so that the important relationships between these parameters are preserved. More information on these parameters can be found in Mitasova et al., 1995 or Thorpe, 1979.</p>
<p>The program gives warning when significant overshoots appear and higher tension should be used. However, with tension too high the resulting volume will have local maximum in each given point and everywhere else the volume goes rapidly to trend. With a smoothing parameter greater than zero, the volume will not pass through the data points and the higher the parameter the closer the volume will be to the trend. For theory on smoothing with splines see Talmi and Gilat, 1977 or Wahba, 1990.</p>
<p>If a visible connection of segments appears, the program should be rerun with higher <b>npmin</b> to get more points from the neighborhood of given segment.</p>
<p>If the number of points in a vector map is less than 400, <b>segmax</b> should be set to 400 so that segmentation is not performed when it is not necessary.</p>
<p>The program gives a warning when the user wants to interpolate outside the &quot;box&quot; given by minimum and maximum coordinates in the input vector map. To remedy this, zoom into the area encompassing the input vector data points.</p>
<p>For large data sets (thousands of data points), it is suggested to zoom into a smaller representative area and test whether the parameters chosen (e.g. defaults) are appropriate.</p>
<p>The user must run <i>g.region</i> before the program to set the 3D region for interpolation.</p> <h2>EXAMPLES</h2>
<p>Spearfish example (we first simulate 3D soil range data): <br/>
</p>
<pre>g.region -dp
# define volume
g.region res=100 tbres=100 res3=100 b=0 t=1500 -ap3
### First part: generate synthetic 3D data (true 3D soil data preferred)
# generate random positions from elevation map (2D)
r.random elevation.10m vector=elevrand n=200 seed=42
# generate synthetic values
v.to.db elevrand option=coor col=x,y
v.db.select elevrand
# create new 3D map
v.in.db elevrand out=elevrand_3d x=x y=y z=value key=cat
v.info -c elevrand_3d
v.info -t elevrand_3d
# remove the now superfluous ’x’, ’y’ and ’value’ (z) columns
v.db.dropcolumn elevrand_3d col=x
v.db.dropcolumn elevrand_3d col=y
v.db.dropcolumn elevrand_3d col=value
# add attribute to have data available for 3D interpolation
# (Soil range types taken from the USDA Soil Survey)
d.mon wx0
d.rast soils.range
d.vect elevrand_3d
v.db.addcolumn elevrand_3d col=&quot;soilrange integer&quot;
v.what.rast elevrand_3d col=soilrange rast=soils.range
# fix 0 (no data in raster map) to NULL:
v.db.update elevrand_3d col=soilrange value=NULL where=&quot;soilrange=0&quot;
v.db.select elevrand_3d
# optionally: check 3D points in Paraview
v.out.vtk input=elevrand_3d output=elevrand_3d.vtk type=point precision=2
paraview --data=elevrand_3d.vtk
### Second part: 3D interpolation from 3D point data
# interpolate volume to &quot;soilrange&quot; voxel map
v.vol.rst input=elevrand_3d wcol=soilrange elevation=soilrange zscale=100
# visualize I: in GRASS wxGUI
g.gui
# load: 2D raster map: elevation.10m
#       3D raster map: soilrange
# visualize II: export to Paraview
r.mapcalc &quot;bottom = 0.0&quot;
r3.out.vtk -s input=soilrange top=elevation.10m bottom=bottom dp=2 output=volume.vtk
paraview --data=volume.vtk
</pre> <h2>KNOWN ISSUES</h2>
<p><b>deviations</b> file is written as 2D and deviations are not written as attributes.</p> <h2>REFERENCES</h2>
<p>Hofierka J., Parajka J., Mitasova H., Mitas L., 2002, Multivariate Interpolation of Precipitation Using Regularized Spline with Tension. Transactions in GIS  6, pp. 135-150.</p>
<p>Mitas, L., Mitasova, H., 1999, Spatial Interpolation. In: P.Longley, M.F. Goodchild, D.J. Maguire, D.W.Rhind (Eds.), Geographical Information Systems: Principles, Techniques, Management and Applications, Wiley, pp.481-492</p>
<p>Mitas L., Brown W. M., Mitasova H., 1997, Role of dynamic cartography in simulations of landscape processes based on multi-variate fields. Computers and Geosciences, Vol. 23, No. 4, pp. 437-446 (includes CDROM and WWW: www.elsevier.nl/locate/cgvis)</p>
<p>Mitasova H., Mitas L.,  Brown W.M.,  D.P. Gerdes, I. Kosinovsky, Baker, T.1995, Modeling spatially and temporally distributed phenomena: New methods and tools for GRASS GIS. International Journal of GIS, 9 (4), special issue on Integrating GIS and Environmental modeling, 433-446.</p>
<p>Mitasova, H., Mitas, L., Brown, B., Kosinovsky, I., Baker, T., Gerdes, D. (1994): Multidimensional interpolation and visualization in GRASS GIS</p>
<p>Mitasova H. and Mitas L. 1993: Interpolation by Regularized Spline with Tension: I. Theory and Implementation, <i>Mathematical Geology</i> 25, 641-655.</p>
<p>Mitasova H. and Hofierka J. 1993: Interpolation by Regularized Spline with Tension: II. Application to Terrain Modeling and Surface Geometry Analysis, <i>Mathematical Geology</i> 25, 657-667.</p>
<p>Mitasova, H., 1992 : New capabilities for interpolation and topographic analysis in GRASS, GRASSclippings 6, No.2 (summer), p.13.</p>
<p>Wahba, G., 1990 : Spline Models for Observational Data, CNMS-NSF Regional Conference series in applied mathematics, 59, SIAM, Philadelphia, Pennsylvania.</p>
<p>Mitas, L., Mitasova H., 1988 : General variational approach to the interpolation problem, Computers and Mathematics with Applications 16, p. 983</p>
<p>Talmi, A. and Gilat, G., 1977 : Method for Smooth Approximation of Data, Journal of Computational Physics, 23, p.93-123.</p>
<p>Thorpe, J. A. (1979): Elementary Topics in Differential Geometry. Springer-Verlag, New York, pp. 6-94.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>v.in.ascii,</i> <i>r3.mask,</i> <i>v.in.db,</i> <i>v.surf.rst,</i> <i>v.univar</i> <i></i></p> <h2>AUTHOR</h2>
<p>Original version of program (in FORTRAN) and GRASS enhancements: <br/> Lubos Mitas, NCSA, University of Illinois at Urbana-Champaign, Illinois, USA, since 2000 at Department of Physics, North Carolina State University, Raleigh, USA lubos_mitas@ncsu.edu <br/> Helena Mitasova, Department of Marine, Earth and Atmospheric Sciences, North Carolina State University, Raleigh, USA, hmitaso@unity.ncsu.edu</p>
<p>Modified program (translated to C, adapted for GRASS, new segmentation procedure): <br/> Irina Kosinovsky, US Army CERL, Champaign, Illinois, USA <br/> Dave Gerdes, US Army CERL, Champaign, Illinois, USA</p>
<p>Modifications for g3d library, geometric parameters, cross-validation, deviations: <br/> Jaro Hofierka, Department of Geography and Regional Development, University of Presov, Presov, Slovakia, hofierka@fhpv.unipo.sk, http://www.geomodel.sk</p> <h2>SOURCE CODE</h2>
<p>Available at: v.vol.rst source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
