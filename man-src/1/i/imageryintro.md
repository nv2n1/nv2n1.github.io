---
title: "imageryintro(1)"
name: "imageryintro"
section: "1"
letter: "i"
url: "/docs/linux/man/1-imageryintro/"
description: "imageryintro"
---

<h2>Image processing in GRASS</h2> <h3>Image processing in general</h3>
<p>GRASS provides a powerful suite of tools for the processing and analysis of geospatial raster data, including satellite imagery and aerial photography. Its image processing capabilities encompass a broad range of preprocessing operations, such as data import, georeferencing, radiometric calibration, and atmospheric correction. It is particularly suited for handling Earth observation data, enabling the analysis of multispectral and temporal datasets. GRASS supports advanced functionalities such as image classification, sensor fusion, and point cloud statistics. The calculation of vegetation indices further enables analyses of environmental, agricultural, and land cover dynamics. An extensive collection of addons further enhances its image processing capabilities, particularly in the context of Earth observation and remote sensing applications. <b>Digital numbers and physical values (reflection/radiance-at-sensor):</b></p>
<p>Satellite imagery is commonly stored in Digital Numbers (DN) for minimizing the storage volume, i.e. the originally sampled analog physical value (color, temperature, etc) is stored a discrete representation in 8-16 bits. For example, Landsat data are stored in 8bit values (i.e., ranging from 0 to 255); other satellite data may be stored in 10 or 16 bits. Having data stored in DN, it implies that these data are not yet the observed ground reality. Such data are called &quot;at-satellite&quot;, for example the amount of energy sensed by the sensor of the satellite platform is encoded in 8 or more bits. This energy is called radiance-at-sensor. To obtain physical values from DNs, satellite image providers use a linear transform equation (y = a * x + b) to encode the radiance-at-sensor in 8 to 16 bits. DNs can be turned back into physical values by applying the reverse formula (x = (y - b) / a).</p>
<p>The GRASS module i.landsat.toar easily transforms Landsat DN to radiance-at-sensor (top of atmosphere, TOA). The equivalent module for ASTER data is i.aster.toar. For other satellites, r.mapcalc can be employed.</p>
<p><b>Reflection/radiance-at-sensor and surface reflectance</b></p>
<p>When radiance-at-sensor has been obtained, still the atmosphere influences the signal as recorded at the sensor. This atmospheric interaction with the sun energy reflected back into space by ground/vegetation/soil needs to be corrected. The need of removing atmospheric artifacts stems from the fact that the atmospheric conditions are changing over time. Hence, to gain comparability between Earth surface images taken at different times, atmospheric need to be removed converting at-sensor values which are top of atmosphere to surface reflectance values.</p>
<p>In GRASS, there are two ways to apply atmospheric correction for satellite imagery. A simple, less accurate way for Landsat is with i.landsat.toar, using the DOS correction method. The more accurate way is using i.atcorr (which supports many satellite sensors). The atmospherically corrected sensor data represent surface reflectance, which ranges theoretically from 0% to 100%. Note that this level of data correction is the proper level of correction to calculate vegetation indices.</p>
<p>In GRASS, image data are identical to raster data. However, a couple of commands are explicitly dedicated to image processing. The geographic boundaries of the raster/imagery file are described by the north, south, east, and west fields. These values describe the lines which bound the map at its edges. These lines do NOT pass through the center of the grid cells at the edge of the map, but along the edge of the map itself.</p>
<p>As a general rule in GRASS:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>Raster/imagery output maps have their bounds and resolution equal to those of the current region.</dd> 
<dt><b>2</b></dt> 
<dd>Raster/imagery input maps are automatically cropped/padded and rescaled (using nearest-neighbor resampling) to match the current region.</dd>
</dl> <h3>Imagery import</h3>
<p>The module r.in.gdal offers a common interface for many different raster and satellite image formats. Additionally, it also offers options such as on-the-fly project creation or extension of the default region to match the extent of the imported raster map. For special cases, other import modules are available. Always the full map is imported. Imagery data can be group (e.g. channel-wise) with i.group.</p>
<p>For importing scanned maps, the user will need to create a x,y-project, scan the map in the desired resolution and save it into an appropriate raster format (e.g. tiff, jpeg, png, pbm) and then use r.in.gdal to import it. Based on reference points the scanned map can be rectified to obtain geocoded data.</p> <h3>Semantic label information</h3>
<p>Semantic labels are a description which can be stored as metadata. To print available semantic labels relevant for multispectral satellite data, use i.band.library. r.semantic.label allows assigning of these satellite imagery band references as defined in i.band.library. Semantic labels are also used in signature files of imagery classification tools. Therefore, signature files of one imagery or raster group can be used to classify a different group with identical semantic labels. <br/> <i></i> <i>New enhanced classification workflow involving semantic labels.</i> <i></i> With r.support any sort of semantic label the user wishes may be added (i.e., not only those registered in <i>i.band.library</i>). Semantic labels are supported also by the temporal GRASS modules.</p> <h3>Image processing operations</h3>
<p>GRASS raster/imagery map processing is always performed in the current region settings (see g.region), i.e. the current region extent and current raster resolution is used. If the resolution differs from that of the input raster map(s), on-the-fly resampling is performed (nearest neighbor resampling). If this is not desired, the input map(s) has/have to be resampled beforehand with one of the dedicated modules.</p> <h3>Geocoding of imagery data</h3>
<p>GRASS is able to geocode raster and image data of various types:</p> <ul> <li>unreferenced scanned maps by defining four corner points (i.group, i.target, g.gui.gcp, i.rectify)</li> <li>unreferenced satellite data from optical and Radar sensors by defining a certain number of ground control points (i.group, i.target, g.gui.gcp, i.rectify)</li> <li>interactive graphical Ground Control Point (GCP) manager</li> <li>orthophoto generation based on DEM: i.ortho.photo</li> <li>digital handheld camera geocoding: modified procedure for i.ortho.photo</li>
</ul> <h3>Visualizing (true) color composites</h3>
<p>To quickly combine the first three channels to a near natural color image, the GRASS command d.rgb can be used or the graphical GIS manager (wxGUI). It assigns each channel to a color which is then mixed while displayed. With a bit more work of tuning the grey scales of the channels, nearly perfect colors can be achieved. Channel histograms can be shown with d.histogram.</p> <h3>Calculation of vegetation indices</h3>
<p>An example for indices derived from multispectral data is the NDVI (normalized difference vegetation index). To study the vegetation status with NDVI, the Red and the Near Infrared channels (NIR) are taken as used as input for simple map algebra in the GRASS command r.mapcalc (ndvi = 1.0 * (nir - red)/(nir + red)). With r.colors an optimized &quot;ndvi&quot; color table can be assigned afterward. Also other vegetation indices can be generated likewise.</p> <h3>Calibration of thermal channel</h3>
<p>The encoded digital numbers of a thermal infrared channel can be transformed to degree Celsius (or other temperature units) which represent the temperature of the observed land surface. This requires a few algebraic steps with r.mapcalc which are outlined in the literature to apply gain and bias values from the image metadata.</p> <h3>Image classification</h3>
<p>Single and multispectral data can be classified to user defined land use/land cover classes. In case of a single channel, segmentation will be used. GRASS supports the following methods:</p> <dl> 
<dt>•</dt> 
<dd>Radiometric classification:</dd>
</dl> <ul> <li>Unsupervised classification (i.cluster, i.maxlik) using the Maximum Likelihood classification method</li> <li>Supervised classification (i.gensig or g.gui.iclass, i.maxlik) using the Maximum Likelihood classification method</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Combined radiometric/geometric (segmentation based) classification:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Supervised classification (i.gensigset, i.smap)</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Object-oriented classification:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Unsupervised classification (segmentation based: i.segment)</dd>
</dl><p>Kappa statistic can be calculated to validate the results (r.kappa). Covariance/correlation matrices can be calculated with r.covar.</p><p>Note - signatures generated for one scene are suitable for classification of other scenes as long as they consist of same raster bands (semantic labels match). This comes handy when classifying multiple scenes from a single sensor taken in different areas or different times.</p> <h3>Image fusion</h3>
<p>In case of using multispectral data, improvements of the resolution can be gained by merging the panchromatic channel with color channels. GRASS provides the HIS (i.rgb.his, i.his.rgb) and the Brovey and PCA transform (i.pansharpen) methods.</p> <h3>Radiometric corrections</h3>
<p>Atmospheric effects can be removed with i.atcorr. Correction for topographic/terrain effects is offered in i.topo.corr. Clouds in LANDSAT data can be identified and removed with i.landsat.acca. Calibrated digital numbers of LANDSAT and ASTER imagery may be converted to top-of-atmosphere radiance or reflectance and temperature (i.aster.toar, i.landsat.toar).</p> <h3>Time series processing</h3>
<p>GRASS also offers support for time series processing (r.series). Statistics can be derived from a set of coregistered input maps such as multitemporal satellite data. The common univariate statistics and also linear regression can be calculated.</p> <h3>Evapotranspiration modeling</h3>
<p>In GRASS, several types of evapotranspiration (ET) modeling methods are available:</p> <ul> <li>Reference ET: Hargreaves (i.evapo.mh), Penman-Monteith (i.evapo.pm);</li> <li>Potential ET: Priestley-Taylor (i.evapo.pt);</li> <li>Actual ET: i.evapo.time.</li>
</ul><p>Evaporative fraction: i.eb.evapfr, i.eb.hsebal01.</p><h3>Energy balance</h3>
<p>Emissivity can be calculated with i.emissivity. Several modules support the calculation of the energy balance:</p> <ul> <li>Actual evapotranspiration for diurnal period (i.eb.eta);</li> <li>Evaporative fraction and root zone soil moisture (i.eb.evapfr);</li> <li>Sensible heat flux iteration (i.eb.hsebal01);</li> <li>Net radiation approximation (i.eb.netrad);</li> <li>Soil heat flux approximation (i.eb.soilheatflux).</li>
</ul> <h3>See also</h3> <ul> <li>GRASS Wiki page: Image processing</li> <li>The GRASS 4 <i>Image</i> <i>Processing manual</i></li> <li>Introduction into raster data processing</li> <li>Introduction into 3D raster data (voxel) processing</li> <li>Introduction into vector data processing</li> <li>Introduction into temporal data processing</li> <li>Database management</li> <li>Projections and spatial transformations</li>
</ul> <h2>SOURCE CODE</h2>
<p>Available at: Image processing in GRASS source code (history)</p>
<p>Accessed: Friday May 08 10:38:23 2026</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
