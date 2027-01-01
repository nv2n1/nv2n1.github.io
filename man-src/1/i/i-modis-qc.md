---
title: "i.modis.qc(1)"
name: "i-modis-qc"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-modis-qc/"
description: "i.modis.qc – Extracts quality control parameters from MODIS QC layers."
---

<p><i></i><b>i.modis.qc</b> - Extracts quality control parameters from MODIS QC layers.</p> <h2>KEYWORDS</h2>
<p>imagery, imagery quality assessment, reflectance, land surface temperature, vegetation, satellite, MODIS</p> <h2>SYNOPSIS</h2>
<p>i.modis.qc i.modis.qc --help i.modis.qc input=name output=name productname=string qcname=string [band=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input surface reflectance QC layer [bit array]</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output QC type classification layer</dd> 
<dt><b>productname</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of MODIS product type <br/> Options: <i>mod09Q1, mod09A1, mod09A1s, mod09GA, mod09GAs, mod09CMG, mod09CMGs, mod09CMGi, mod11A1, mod11A2, mod13A2, mcd43B2, mcd43B2q, mod13Q1</i> <br/> <b>mod09Q1</b>: surf. refl. 250m 8-days <br/> <b>mod09A1</b>: surf. refl. 500m 8-days <br/> <b>mod09A1s</b>: surf. refl. 500m 8-days, State QA <br/> <b>mod09GA</b>: surf. refl. 500m daily <br/> <b>mod09GAs</b>: surf. refl. 500m daily, State QA <br/> <b>mod09CMG</b>: surf. refl. 5000m daily <br/> <b>mod09CMGs</b>: surf. refl. 5000m daily, State QA <br/> <b>mod09CMGi</b>: surf. refl. 5000m daily, Internal Climatology <br/> <b>mod11A1</b>: LST 1km daily (Day/Night) <br/> <b>mod11A2</b>: LST 1km 8-days (Day/Night) <br/> <b>mod13A2</b>: VI 1km 16-days <br/> <b>mcd43B2</b>: Brdf-Albedo Quality (Ancillary SDS) 1km 8-days <br/> <b>mcd43B2q</b>: Brdf-Albedo Quality (BRDF SDS) 1km 8-days <br/> <b>mod13Q1</b>: VI 250m 16-days</dd> 
<dt><b>qcname</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of QC type to extract <br/> Options: <i>adjcorr, atcorr, cloud, data_quality, diff_orbit_from_500m, modland_qa, mandatory_qa_11A1, data_quality_flag_11A1, emis_error_11A1, lst_error_11A1, data_quality_flag_11A2, emis_error_11A2, mandatory_qa_11A2, lst_error_11A2, aerosol_quantity, brdf_correction_performed, cirrus_detected, cloud_shadow, cloud_state, internal_cloud_algorithm, internal_fire_algorithm, internal_snow_mask, land_water, mod35_snow_ice, pixel_adjacent_to_cloud, salt_pan, icm_cloudy, icm_clear, icm_high_clouds, icm_low_clouds, icm_snow, icm_fire, icm_sun_glint, icm_dust, icm_cloud_shadow, icm_pixel_is_adjacent_to_cloud, icm_cirrus, icm_pan_flag, icm_criteria_for_aerosol_retrieval, icm_aot_has_clim_val, modland_qa, vi_usefulness, aerosol_quantity, pixel_adjacent_to_cloud, brdf_correction_performed, mixed_clouds, land_water, possible_snow_ice, possible_shadow, platform, land_water, sun_z_angle_at_local_noon, brdf_correction_performed, modland_qa, vi_usefulness, aerosol_quantity, pixel_adjacent_to_cloud, brdf_correction_performed, mixed_clouds, land_water, possible_snow_ice, possible_shadow</i> <br/> <b>adjcorr</b>: mod09: Adjacency Correction <br/> <b>atcorr</b>: mod09: Atmospheric Correction <br/> <b>cloud</b>: mod09: Cloud State <br/> <b>data_quality</b>: mod09: Band-Wise Data Quality Flag <br/> <b>diff_orbit_from_500m</b>: mod09: 250m Band is at Different Orbit than 500m <br/> <b>modland_qa</b>: mod13Q1: MODIS Land General Quality Assessment <br/> <b>mandatory_qa_11A1</b>: mod11A1: MODIS Land General Quality Assessment <br/> <b>data_quality_flag_11A1</b>: mod11A1: Detailed Quality Indications <br/> <b>emis_error_11A1</b>: mod11A1: Average Emissivity Error Classes <br/> <b>lst_error_11A1</b>: mod11A1: Average LST Error Classes <br/> <b>data_quality_flag_11A2</b>: mod11A2: Detailed Quality Indications <br/> <b>emis_error_11A2</b>: mod11A2: Average Emissivity Error Classes <br/> <b>mandatory_qa_11A2</b>: mod11A2: MODIS Land General Quality Assessment <br/> <b>lst_error_11A2</b>: mod11A2: Average LST Error Classes <br/> <b>aerosol_quantity</b>: mod13Q1: Quantity range of Aerosol <br/> <b>brdf_correction_performed</b>: mod13Q1: if BRDF correction performed <br/> <b>cirrus_detected</b>: mod09*s: StateQA Cirrus Detected <br/> <b>cloud_shadow</b>: mod09*s: StateQA Cloud Shadow <br/> <b>cloud_state</b>: mod09*s: StateQA Cloud State <br/> <b>internal_cloud_algorithm</b>: mod09*s: StateQA Internal Cloud Algorithm <br/> <b>internal_fire_algorithm</b>: mod09*s: StateQA Internal Fire Algorithm <br/> <b>internal_snow_mask</b>: mod09*s: StateQA Internal Snow Mask <br/> <b>land_water</b>: mod13Q1: separate land from various water objects <br/> <b>mod35_snow_ice</b>: mod09*s: StateQA mod35 Snow Ice <br/> <b>pixel_adjacent_to_cloud</b>: mod13Q1: if pixel is a cloud neighbour <br/> <b>salt_pan</b>: mod09*s: StateQA Salt Pan (mod09GAs) <br/> <b>icm_cloudy</b>: mod09*i: Internal CM: Cloudy <br/> <b>icm_clear</b>: mod09*i: Internal CM: Clear <br/> <b>icm_high_clouds</b>: mod09*i: Internal CM: High Clouds <br/> <b>icm_low_clouds</b>: mod09*i: Internal CM: Low Clouds <br/> <b>icm_snow</b>: mod09*i: Internal CM: Snow <br/> <b>icm_fire</b>: mod09*i: Internal CM: Fire <br/> <b>icm_sun_glint</b>: mod09*i: Internal CM: Sun Glint <br/> <b>icm_dust</b>: mod09*i: Internal CM: Dust <br/> <b>icm_cloud_shadow</b>: mod09*i: Internal CM: Cloud Shadow <br/> <b>icm_pixel_is_adjacent_to_cloud</b>: mod09*i: Internal CM: Pixel is Adjacent to Cloud <br/> <b>icm_cirrus</b>: mod09*i: Internal CM: Cirrus <br/> <b>icm_pan_flag</b>: mod09*i: Internal CM: Pan Flag <br/> <b>icm_criteria_for_aerosol_retrieval</b>: mod09*i: Internal CM: Criteria for Aerosol Retrieval <br/> <b>icm_aot_has_clim_val</b>: mod09*i: Internal CM: AOT (aerosol optical depth) has clim. val. <br/> <b>vi_usefulness</b>: mod13Q1: Quality estimation of the pixel <br/> <b>mixed_clouds</b>: mod13Q1: if pixel mixed with clouds <br/> <b>possible_snow_ice</b>: mod13Q1: if snow/ice present in pixel <br/> <b>possible_shadow</b>: mod13Q1: if shadow is present in pixel <br/> <b>platform</b>: mcd43B2: Quality of BRDF correction performed <br/> <b>sun_z_angle_at_local_noon</b>: mcd43B2: Quality of BRDF correction performed</dd> 
<dt><b>band</b>=<i>string</i></dt> 
<dd>Band number of MODIS product (mod09Q1=[1,2],mod09A1=[1-7],m[o/y]d09GA=[1-7],m[o/y]d09CMG=[1-7], mcd43B2q=[1-7]) <br/> Options: <i>1, 2, 3, 4, 5, 6, 7</i> <br/> <b>1</b>: Band 1: Red <br/> <b>2</b>: Band 2: NIR <br/> <b>3</b>: Band 3: Blue <br/> <b>4</b>: Band 4: Green <br/> <b>5</b>: Band 5: SWIR 1 <br/> <b>6</b>: Band 6: SWIR 2 <br/> <b>7</b>: Band 7: SWIR 3</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.modis.qc</i> extracts Requested Quality Assessment flags from the following MODIS products: MOD09A1, MOD09Q1, MOD11A1, MOD11A2, MOD13A2, MOD13Q1, MCD43B2. This does include MOD09A1 QA_state_500m layer (see Notes). <br/> Added MOD09GA support in 2016, it follows MOD09A1 and its StateQA, but does not have BRDF State QA, instead has Salt Pan State QA.</p> <h3>MOD09A1 and MOD09Q1</h3>
<pre><i>MOD09A1/Q1: MODLAND QA Bits. bits=[0-1]</i>
</pre> <ul> <li>[00]= class 0: Corrected product produced at ideal quality -- all bands</li> <li>[01]= class 1: Corrected product produced at less than ideal quality -- some or all bands</li> <li>[10]= class 2: Corrected product NOT produced due to cloud effect -- all bands</li> <li>[11]= class 3: Corrected product NOT produced due to other reasons -- some or all bands maybe be fill value (Note that a value of [11] overrides a value of [01])</li>
</ul><pre><i>MOD09Q1: Cloud State. bits=[2-3] </i>
</pre> <ul> <li>[00]= class 0: Clear -- No clouds</li> <li>[01]= class 1: Cloudy</li> <li>[10]= class 2: Mixed</li> <li>[11]= class 3: Not Set ; Assumed Clear</li>
</ul><pre><i>MOD09Q1: Band-wise Data Quality 250m bits=[4-7][8-11]</i>
<i>MOD09A1: Band-wise Data Quality 500m bits=[2-5][6-9][10-13][14-17][18-21][22-25][26-29]</i>
</pre> <ul> <li>[0000]= class 0: highest quality</li> <li>[0111]= class 1: noisy detector</li> <li>[1000]= class 2: dead detector; data interpolated in L1B</li> <li>[1001]= class 3: solar zenith ≥ 86 degrees</li> <li>[1010]= class 4: solar zenith ≥ 85 and &lt; 86 degrees</li> <li>[1011]= class 5: missing input</li> <li>[1100]= class 6: internal constant used in place of climatological data for at least one atmospheric constant</li> <li>[1101]= class 7: correction out of bounds, pixel constrained to extreme allowable value</li> <li>[1110]= class 8: L1B data faulty</li> <li>[1111]= class 9: not processed due to deep ocean or cloud</li> <li>Class 10-15: Combination of bits unused</li>
</ul><pre><i>MOD09A1/Q1: Atmospheric correction bit=[12]/[30]</i>
</pre> <ul> <li>[0]= class 0: Not Corrected product</li> <li>[1]= class 1: Corrected product</li>
</ul><pre><i>MOD09A1/Q1: Adjacency correction bit=[13]/[31]</i>
</pre> <ul> <li>[0]= class 0: Not Corrected product</li> <li>[1]= class 1: Corrected product</li>
</ul><pre><i>MOD09Q1: Different orbit from 500m product, bit=[14]</i>
</pre> <ul> <li>[0]= class 0: same orbit as 500m</li> <li>[1]= class 1: different orbit from 500m</li>
</ul><pre><i>MOD09A1s: Cloud State bits=[0-1]</i>
</pre> <ul> <li>[00]= class 0: clear</li> <li>[01]= class 1: cloudy</li> <li>[10]= class 2: mixed</li> <li>[11]= class 3: not set, assumed clear</li>
</ul><pre><i>MOD09A1s: Cloud shadow bits=[2]</i>
</pre> <ul> <li>[0]= class 0: no</li> <li>[1]= class 1: yes</li>
</ul><pre><i>MOD09A1s: Land/Water Flag bits=[3-5]</i>
</pre> <ul> <li>[000]= class 0: Shallow ocean</li> <li>[001]= class 1: Land</li> <li>[010]= class 2: Ocean coastlines and lake shorelines</li> <li>[011]= class 3: Shallow inland water</li> <li>[100]= class 4: Ephemeral water</li> <li>[101]= class 5: Deep inland water</li> <li>[110]= class 6: Continental/moderate ocean</li> <li>[111]= class 7: Deep ocean</li>
</ul><pre><i>MOD09A1s: Aerosol Quantity bits=[6-7]</i>
</pre> <ul> <li>[00]= class 0: Climatology</li> <li>[01]= class 1: Low</li> <li>[10]= class 2: Average</li> <li>[11]= class 3: High</li>
</ul><pre><i>MOD09A1s: Cirrus detected bits=[8-9]</i>
</pre> <ul> <li>[00]= class 0: None</li> <li>[01]= class 1: Small</li> <li>[10]= class 2: Average</li> <li>[11]= class 3: High</li>
</ul><pre><i>MOD09A1s: Internal Cloud Algorithm Flag bits=[10]</i>
</pre> <ul> <li>[0]= class 0: No cloud</li> <li>[1]= class 1: Cloud</li>
</ul><pre><i>MOD09A1s: Internal Fire Algorithm Flag bits=[11]</i>
</pre> <ul> <li>[0]= class 0: No fire</li> <li>[1]= class 1: Fire</li>
</ul><pre><i>MOD09A1s: MOD35 snow/ice flag bits=[12]</i>
</pre> <ul> <li>[0]= class 0: No</li> <li>[1]= class 1: Yes</li>
</ul><pre><i>MOD09A1s: Pixel adjacent to cloud bits=[13]</i>
</pre> <ul> <li>[0]= class 0: No</li> <li>[1]= class 1: Yes</li>
</ul><pre><i>MOD09A1s: BRDF correction performed bits=[14]</i>
</pre> <ul> <li>[0]= class 0: No</li> <li>[1]= class 1: Yes</li>
</ul><pre><i>MOD09A1s: Internal Snow Mask bits=[15]</i>
</pre> <ul> <li>[0]= class 0: No snow</li> <li>[1]= class 1: Snow</li>
</ul> <h3>MOD11A1</h3>
<pre><i>MOD11A1: Mandatory QA Flags bits=[0-1]</i>
</pre> <ul> <li>[00]= class 0: LST produced, good quality, not necessary to examine more detailed QA</li> <li>[01]= class 1: LST produced, other quality, recommend examination of more detailed QA</li> <li>[10]= class 2: LST not produced due to cloud effects</li> <li>[11]= class 3: LST not produced primarily due to reasons other than cloud</li>
</ul><pre><i>MOD11A1: Data Quality Flag bits=[2-3]</i>
</pre> <ul> <li>[00]= class 0: Good data quality of L1B in bands 31 and 32</li> <li>[01]= class 1: Other quality data</li> <li>[10]= class 2: TBD</li> <li>[11]= class 3: TBD</li>
</ul><pre><i>MOD11A1: Emis Error Flag bits=[4-5]</i>
</pre> <ul> <li>[00]= class 0: Average emissivity error ≤ 0.01</li> <li>[01]= class 1: Average emissivity error ≤ 0.02</li> <li>[10]= class 2: Average emissivity error ≤ 0.04</li> <li>[11]= class 3: Average emissivity error &gt; 0.04</li>
</ul><pre><i>MOD11A1: LST Error Flag bits=[6-7]</i>
</pre> <ul> <li>[00]= class 0: Average LST error ≤ 1</li> <li>[01]= class 1: Average LST error ≤ 2</li> <li>[10]= class 2: Average LST error ≤ 3</li> <li>[11]= class 3: Average LST error &gt; 3</li>
</ul> <h3>MOD11A2</h3>
<pre><i>MOD11A2: Mandatory QA Flags bits=[0-1]</i>
</pre> <ul> <li>[00]= class 0: LST produced, good quality, not necessary to examine more detailed QA</li> <li>[01]= class 1: LST produced, other quality, recommend examination of more detailed QA</li> <li>[10]= class 2: LST not produced due to cloud effects</li> <li>[11]= class 3: LST not produced primarily due to reasons other than cloud</li>
</ul><pre><i>MOD11A2: Data Quality Flag bits=[2-3]</i>
</pre> <ul> <li>[00]= class 0: Good data quality of L1B in 7 TIR bands</li> <li>[01]= class 1: Other quality data</li> <li>[10]= class 2: TBD</li> <li>[11]= class 3: TBD</li>
</ul><pre><i>MOD11A2: Emis Error Flag bits=[4-5]</i>
</pre> <ul> <li>[00]= class 0: Average emissivity error ≤ 0.01</li> <li>[01]= class 1: Average emissivity error ≤ 0.02</li> <li>[10]= class 2: Average emissivity error ≤ 0.04</li> <li>[11]= class 3: Average emissivity error &gt; 0.04</li>
</ul><pre><i>MOD11A2: LST Error Flag bits=[6-7]</i>
</pre> <ul> <li>[00]= class 0: Average LST error ≤ 1</li> <li>[01]= class 1: Average LST error ≤ 2</li> <li>[10]= class 2: Average LST error ≤ 3</li> <li>[11]= class 3: Average LST error &gt; 3</li>
</ul> <h3>MOD13A2</h3>
<pre><i>MOD13A2: Mandatory QA Flags 1km bits[0-1]</i>
</pre> <ul> <li>[00]= class 0: VI produced, good quality</li> <li>[01]= class 1: VI produced, but check other QA</li> <li>[10]= class 2: Pixel produced, but most probably cloud</li> <li>[11]= class 3: Pixel not produced due to other reasons than clouds</li>
</ul><pre><i>MOD13A2: VI Usefulness Flag bits[2-5]</i>
</pre> <ul> <li>[0000]= class 0: Highest quality</li> <li>[0001]= class 1: Lower quality</li> <li>[0010]= class 2: Decreasing quality</li> <li>[0100]= class 3: Decreasing quality</li> <li>[1000]= class 4: Decreasing quality</li> <li>[1001]= class 5: Decreasing quality</li> <li>[1010]= class 6: Decreasing quality</li> <li>[1100]= class 7: Lowest quality</li> <li>[1101]= class 8: Quality so low that it is not useful</li> <li>[1110]= class 9: L1B data faulty</li> <li>[1111]= class 10: Not useful for any other reason/not processed</li>
</ul><pre><i>MOD13A2: Aerosol quantity Flags 1km bits[6-7]</i>
</pre> <ul> <li>[00]= class 0: Climatology</li> <li>[01]= class 1: Low</li> <li>[10]= class 2: Average</li> <li>[11]= class 3: High</li>
</ul><pre><i>MOD13A2: Adjacent cloud detected 1km bit[8]</i>
</pre> <ul> <li>[00]= class 0: No</li> <li>[01]= class 1: Yes</li>
</ul><pre><i>MOD13A2: Atmosphere BRDF correction performed 1km bit[9]</i>
</pre> <ul> <li>[00]= class 0: No</li> <li>[01]= class 1: Yes</li>
</ul><pre><i>MOD13A2: Mixed clouds 1km bit[10]</i>
</pre> <ul> <li>[00]= class 0: No</li> <li>[01]= class 1: Yes</li>
</ul><pre><i>MOD13A2: Land/Water Flags 1km bits[11-13]</i>
</pre> <ul> <li>[000]= class 0: Shallow Ocean</li> <li>[001]= class 1: Land (Nothing else but land)</li> <li>[010]= class 2: Ocean Coastlines and lake shorelines</li> <li>[011]= class 3: Shallow inland water</li> <li>[100]= class 4: Ephemeral water</li> <li>[101]= class 5: Deep inland water</li> <li>[110]= class 6: Moderate or continental ocean</li> <li>[111]= class 7: Deep ocean</li>
</ul><pre><i>MOD13A2: Possible Snow/Ice 1km bits[14]</i>
</pre> <ul> <li>[0]= class 0: No</li> <li>[1]= class 1: Yes</li>
</ul><pre><i>MOD13A2: Possible Shadow 1km bits[15]</i>
</pre> <ul> <li>[0]= class 0: No</li> <li>[1]= class 1: Yes</li>
</ul> <h3>MOD13Q1</h3>
<pre><i>MOD13Q1: Mandatory QA Flags 250m bits[0-1]</i>
</pre> <ul> <li>[00]= class 0: VI produced, good quality</li> <li>[01]= class 1: VI produced, but check other QA</li> <li>[10]= class 2: Pixel produced, but most probably cloud</li> <li>[11]= class 3: Pixel not produced due to other reasons than clouds</li>
</ul><pre><i>MOD13Q1: VI Usefulness Flag 250m bits[2-5]</i>
</pre> <ul> <li>[0000]= class 0: Highest quality</li> <li>[0001]= class 1: Lower quality</li> <li>[0010]= class 2: Decreasing quality</li> <li>[0100]= class 3: Decreasing quality</li> <li>[1000]= class 4: Decreasing quality</li> <li>[1001]= class 5: Decreasing quality</li> <li>[1010]= class 6: Decreasing quality</li> <li>[1100]= class 7: Lowest quality</li> <li>[1101]= class 8: Quality so low that it is not useful</li> <li>[1110]= class 9: L1B data faulty</li> <li>[1111]= class 10: Not useful for any other reason/not processed</li>
</ul><pre><i>MOD13Q1: Aerosol quantity Flags 250m bits[6-7]</i>
</pre> <ul> <li>[00]= class 0: Climatology</li> <li>[01]= class 1: Low</li> <li>[10]= class 2: Average</li> <li>[11]= class 3: High</li>
</ul><pre><i>MOD13Q1: Adjacent cloud detected 250m bit[8]</i>
</pre> <ul> <li>[00]= class 0: No</li> <li>[01]= class 1: Yes</li>
</ul><pre><i>MOD13Q1: Atmosphere BRDF correction performed 250m bit[9]</i>
</pre> <ul> <li>[00]= class 0: No</li> <li>[01]= class 1: Yes</li>
</ul><pre><i>MOD13Q1: Mixed clouds 250m bit[10]</i>
</pre> <ul> <li>[00]= class 0: No</li> <li>[01]= class 1: Yes</li>
</ul><pre><i>MOD13Q1: Land/Water Flags 250m bits[11-13]</i>
</pre> <ul> <li>[000]= class 0: Shallow Ocean</li> <li>[001]= class 1: Land (Nothing else but land)</li> <li>[010]= class 2: Ocean Coastlines and lake shorelines</li> <li>[011]= class 3: Shallow inland water</li> <li>[100]= class 4: Ephemeral water</li> <li>[101]= class 5: Deep inland water</li> <li>[110]= class 6: Moderate or continental ocean</li> <li>[111]= class 7: Deep ocean</li>
</ul><pre><i>MOD13Q1: Possible Snow/Ice 250m bits[14]</i>
</pre> <ul> <li>[0]= class 0: No</li> <li>[1]= class 1: Yes</li>
</ul><pre><i>MOD13Q1: Possible Shadow 250m bits[15]</i>
</pre> <ul> <li>[0]= class 0: No</li> <li>[1]= class 1: Yes</li>
</ul> <h3>MCD43B2</h3>
<pre><i>MCD43B2: Albedo Quality Ancillary Platform Data 1km bits[0-3]</i>
<i>SDS: BRDF_Albedo_Ancillary</i>
</pre> <ul> <li>[0000]= class 0: Satellite Platform: Terra</li> <li>[0001]= class 1: Satellite Platform: Terrra/Aqua</li> <li>[0010]= class 2: Satellite Platform: Aqua</li> <li>[1111]= class 15: Fill Value</li> <li>Classes 3-14: Not used</li>
</ul><pre><i>MCD43B2: Albedo Quality Ancillary Land/Water Data 1km bits[4-7]</i>
<i>SDS: BRDF_Albedo_Ancillary</i>
</pre> <ul> <li>[0000] class 0: Shallow Ocean</li> <li>[0001] class 1: Land (Nothing else but land)</li> <li>[0010] class 2: Ocean and lake shorelines</li> <li>[0011] class 3: Shallow inland water</li> <li>[0100] class 4: Ephemeral water</li> <li>[0101] class 5: Deep inland water</li> <li>[0110] class 6: Moderate or continental ocean</li> <li>[0111] class 7: Deep ocean</li> <li>[1111] class 15: Fill Value</li> <li>Classes 8-14: Not used</li>
</ul><pre><i>MCD43B2: Albedo Quality Ancillary Sun Zenith Angle at Local Solar Noon Data 1km bits[8-14]</i>
<i>SDS: BRDF_Albedo_Ancillary</i>
</pre>
<p>Returns integer value [0-90], 127 is Fill Value</p><pre><i>MCD43B2: Band-wise Albedo Quality Data 1km</i>
<i>SDS: BRDF_Albedo_Band_Quality</i>
</pre>
<p>bits[0-3][4-7][8-11][12-15][16-19][20-23][24-27] <br/>
</p> <ul> <li>[0000]= class 0: best quality, 75% or more with best full inversions</li> <li>[0001]= class 1: good quality, 75% or more with full inversions</li> <li>[0010]= class 2: Mixed, 50% or less full inversions and 25% or less fill values</li> <li>[0011]= class 3: All magnitude inversions or 50% or less fill values</li> <li>[0100]= class 4: 75% or more fill values</li> <li>Classes 5-14: Not Used</li> <li>[1111]= class 15: Fill Value</li>
</ul> <h2>NOTES</h2>
<p>In MOD09A1: It seems that cloud related info is not filled properly in the standard QC (MOD09A1 in this module) since version 3, State-QA 500m images (MOD09A1s in this module) should be used (see Vermote et al., 2008). MOD11A2 quality control (QC) bands do not have a FillValue (No-data) according to MODIS Land Products site. However, the metadata of the QC bands (i.e.: gdalinfo QC_band) shows No-data=0. This value is then transformed into GRASS NULLs when data is imported through r.in.gdal. Applying <i>i.modis.qc</i> on those QC bands will not give the expected range of values in the different QC bits. Therefore, before using <i>i.modis.qc</i>, the user needs to set the NULL value in QC bands back to zero (i.e.: r.null map=QC_band null=0) or just edit the metadata with GDAL utilities before importing into GRASS. This is a known issue for MOD11A2 (8-day LST product), but other MODIS products might be affected as well.</p> <h2>TODO</h2>
<p>Add more daily products.</p> <h2>REFERENCES</h2> <ul> <li>MODIS Products</li> <li>Vermote E.F., Kotchenova S.Y., Ray J.P. MODIS Surface Reflectance User’s Guide. Version 1.2. June 2008. MODIS Land Surface Reflectance Science Computing Facility. Homepage</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>i.vi</i> <i></i></p> <h2>AUTHOR</h2>
<p>Yann Chemin</p> <h2>SOURCE CODE</h2>
<p>Available at: i.modis.qc source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
