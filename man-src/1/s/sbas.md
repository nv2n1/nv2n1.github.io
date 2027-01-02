---
title: "sbas(1)"
name: "sbas"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sbas/"
description: "sbas – sbas"
---

<p>sbas – sbas</p> <h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<dl> 
 
<dd>USAGE: sbas intf.tab scene.tab N S xdim ydim [-atm ni] [-smooth sf] [-wavelength wl] [-incidence inc] [-range <b>-rng]</b> [-rms] [-dem]</dd> 
 
<dd>input:</dd>
</dl>
<dl> 
<dt>intf.tab</dt> 
<dd><b>--</b> list of unwrapped (filtered) interferograms:</dd> 
<dt>format:</dt> 
<dd>unwrap.grd corr.grd ref_id rep_id B_perp</dd> 
<dt>scene.tab</dt> 
<dd><b>--</b> list of the SAR scenes in chronological order</dd> 
<dt>format:</dt> 
<dd>scene_id number_of_days</dd> 
<dt>note:</dt> 
<dd>the number_of_days is relative to a reference date</dd> 
<dt>N</dt> 
<dd><b>--</b> number of the interferograms</dd> 
<dt>S</dt> 
<dd><b>--</b> number of the SAR scenes</dd> 
<dt>xdim and ydim</dt> 
<dd><b>--</b> dimension of the interferograms</dd> 
<dt><b>-smooth</b> sf <b>--</b></dt> 
<dd>smoothing factors, default=0</dd> 
<dt><b>-atm</b> ni <b>--</b></dt> 
<dd>number of iterations for atmospheric correction, default=0(skip atm correction)</dd> 
<dt><b>-wavelength</b> wl <b>--</b></dt> 
<dd>wavelength of the radar wave (m) default=0.236</dd> 
<dt><b>-incidence</b> theta <b>--</b></dt> 
<dd>incidence angle of the radar wave (degree) default=37</dd> 
<dt><b>-range</b> rng <b>--</b></dt> 
<dd>range distance from the radar to the center of the interferogram (m) default=866000</dd> 
<dt><b>-rms</b> <b>--</b></dt> 
<dd>output velocity uncertainty grids (mm/yr): rms.grd</dd> 
<dt><b>-dem</b> <b>--</b></dt> 
<dd>output DEM error (m): dem_err.grd</dd> 
<dt><b>-mmap</b> <b>--</b></dt> 
<dd>use mmap to allocate disk space for less use of memory</dd> 
<dt><b>-robust</b> <b>--</b></dt> 
<dd>only work with <b>-atm</b> turnned on, estimate velocity with records that has atm correction</dd>
<dd>output:</dd></dl>
<dl> 
<dt>disp_##.grd</dt> 
<dd><b>--</b> cumulative displacement time series (mm) grids</dd> 
<dt>vel.grd</dt> 
<dd><b>--</b> linear regressed velocity (mm/yr) grids</dd>
<dd>example:</dd> 
 
<dd>sbas intf.tab scene.tab 88 28 700 1000</dd></dl>
<p>REFERENCES: Berardino P., G. Fornaro, R. Lanari, and E. Sansosti, ???A new algorithm for surface deformation monitoring based on small baseline differential SAR interferograms,??? IEEE Trans. Geosci. Remote Sensing, vol. 40, pp. 2375???2383, Nov. 2002.</p>
<p>Schmidt, D. A., and R. B??rgmann 2003, Time-dependent land uplift and subsidence in the Santa Clara valley, California, from a large interferometric synthetic aperture radar data set, J. Geophys. Res., 108, 2416, doi:10.1029/2002JB002267, B9.</p>
<p>Tong, X. and Schmidt, D., 2016. Active movement of the Cascade landslide complex in Washington from a coherence-based InSAR time series method. Remote Sensing of Environment, 186, pp.405-415.</p>
<p>Tymofyeyeva, E. and Fialko, Y., 2015. Mitigation of atmospheric phase delays in InSAR data, with application to the eastern California shear zone. Journal of Geophysical Research: Solid Earth, 120(8), pp.5952-5963.</p>
<p>Xu, X., Sandwell, D. T., Tymofyeyeva, E., Gonz??lez-Ortega, A., &amp; Tong, X.(2017). Tectonic and anthropogenic deformation at the Cerro Prietogeothermal step-over revealed by Sentinel-1A InSAR. IEEE Transactions onGeoscience and Remote Sensing, 55(9), 5284-5292.</p>
<dl> 
 
<dd>USAGE: sbas intf.tab scene.tab N S xdim ydim [-atm ni] [-smooth sf] [-wavelength wl] [-incidence inc] [-range <b>-rng]</b> [-rms] [-dem]</dd> 
 
<dd>input:</dd>
</dl>
<dl> 
<dt>intf.tab</dt> 
<dd><b>--</b> list of unwrapped (filtered) interferograms:</dd> 
<dt>format:</dt> 
<dd>unwrap.grd corr.grd ref_id rep_id B_perp</dd> 
<dt>scene.tab</dt> 
<dd><b>--</b> list of the SAR scenes in chronological order</dd> 
<dt>format:</dt> 
<dd>scene_id number_of_days</dd> 
<dt>note:</dt> 
<dd>the number_of_days is relative to a reference date</dd> 
<dt>N</dt> 
<dd><b>--</b> number of the interferograms</dd> 
<dt>S</dt> 
<dd><b>--</b> number of the SAR scenes</dd> 
<dt>xdim and ydim</dt> 
<dd><b>--</b> dimension of the interferograms</dd> 
<dt><b>-smooth</b> sf <b>--</b></dt> 
<dd>smoothing factors, default=0</dd> 
<dt><b>-atm</b> ni <b>--</b></dt> 
<dd>number of iterations for atmospheric correction, default=0(skip atm correction)</dd> 
<dt><b>-wavelength</b> wl <b>--</b></dt> 
<dd>wavelength of the radar wave (m) default=0.236</dd> 
<dt><b>-incidence</b> theta <b>--</b></dt> 
<dd>incidence angle of the radar wave (degree) default=37</dd> 
<dt><b>-range</b> rng <b>--</b></dt> 
<dd>range distance from the radar to the center of the interferogram (m) default=866000</dd> 
<dt><b>-rms</b> <b>--</b></dt> 
<dd>output velocity uncertainty grids (mm/yr): rms.grd</dd> 
<dt><b>-dem</b> <b>--</b></dt> 
<dd>output DEM error (m): dem_err.grd</dd> 
<dt><b>-mmap</b> <b>--</b></dt> 
<dd>use mmap to allocate disk space for less use of memory</dd> 
<dt><b>-robust</b> <b>--</b></dt> 
<dd>only work with <b>-atm</b> turnned on, estimate velocity with records that has atm correction</dd>
<dd>output:</dd></dl>
<dl> 
<dt>disp_##.grd</dt> 
<dd><b>--</b> cumulative displacement time series (mm) grids</dd> 
<dt>vel.grd</dt> 
<dd><b>--</b> linear regressed velocity (mm/yr) grids</dd>
<dd>example:</dd> 
 
<dd>sbas intf.tab scene.tab 88 28 700 1000</dd></dl>
<p>REFERENCES: Berardino P., G. Fornaro, R. Lanari, and E. Sansosti, ???A new algorithm for surface deformation monitoring based on small baseline differential SAR interferograms,??? IEEE Trans. Geosci. Remote Sensing, vol. 40, pp. 2375???2383, Nov. 2002.</p>
<p>Schmidt, D. A., and R. B??rgmann 2003, Time-dependent land uplift and subsidence in the Santa Clara valley, California, from a large interferometric synthetic aperture radar data set, J. Geophys. Res., 108, 2416, doi:10.1029/2002JB002267, B9.</p>
<p>Tong, X. and Schmidt, D., 2016. Active movement of the Cascade landslide complex in Washington from a coherence-based InSAR time series method. Remote Sensing of Environment, 186, pp.405-415.</p>
<p>Tymofyeyeva, E. and Fialko, Y., 2015. Mitigation of atmospheric phase delays in InSAR data, with application to the eastern California shear zone. Journal of Geophysical Research: Solid Earth, 120(8), pp.5952-5963.</p>
<p>Xu, X., Sandwell, D. T., Tymofyeyeva, E., Gonz??lez-Ortega, A., &amp; Tong, X.(2017). Tectonic and anthropogenic deformation at the Cerro Prietogeothermal step-over revealed by Sentinel-1A InSAR. IEEE Transactions onGeoscience and Remote Sensing, 55(9), 5284-5292.</p>
