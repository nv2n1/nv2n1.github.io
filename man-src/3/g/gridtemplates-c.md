---
title: "gridtemplates.c(3)"
name: "gridtemplates-c"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gridtemplates-c/"
description: "gridtemplates.c – Returns grid template information for a specified Grid Definition Template for Section 3 - the Grid Definition Section (GDS)."
---

<p>gridtemplates.c – Returns grid template information for a specified Grid Definition Template for Section 3 - the Grid Definition Section (GDS).</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'</code></pre><h3>Functions</h3><p>gtemplate * extgridtemplate (g2int number, g2int *template) This subroutine generates the remaining octet map for a given Grid Definition Template, if required. int g2c_get_gdt_len (int grid_template_num, int *maplen) Get initial length (number of entries) in static part of Grid Definition Template. int g2c_get_grid_template (int grid_template_num, int *maplen, int *map, int *needext) Get grid template information. int g2c_get_grid_template_extension (int grid_template_num, int *template, int *extlen, int *ext) Get grid template extension information. static g2int getgridindex (g2int number) This function returns the index of specified Grid Definition Template in array templates for [Section 3 - the Grid Definition Section (GDS)](https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_sect3.shtml). gtemplate * getgridtemplate (g2int number) This subroutine returns grid template information for a specified Grid Definition Template for [Section 3 - the Grid Definition Section (GDS)](https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_sect3.shtml).</p><h3>Variables</h3><p>static const struct gridtemplate templatesgrid [G2C_MAX_GDS_TEMPLATE] Templates grid.</p><h2>Detailed Description</h2>
<p>Returns grid template information for a specified Grid Definition Template for Section 3 - the Grid Definition Section (GDS).</p>
<p>Each Template has three parts:</p>
<dl> 
<dt>1.</dt> 
<dd>The number of entries in the template (mapgridlen).</dd> 
<dt>2.</dt> 
<dd>A map of the template (mapgrid), which contains the number of octets in which to pack each of the template values.</dd> 
<dt>3.</dt> 
<dd>A logical value (needext) that indicates whether the Template needs to be extended.</dd>
</dl>
<p>In some cases the number of entries in a template can vary depending upon values specified in the &quot;static&quot; part of the template. (See Template 3.120 as an example).</p>

<p><b>Note</b></p>
<p>Array mapgrid contains the number of octets in which the corresponding template values will be stored. A negative value in mapgrid is used to indicate that the corresponding template entry can contain negative values. This information is used later when packing (or unpacking) the template data values. Negative data values in GRIB are stored with the left most bit set to one, and a negative number of octets value in mapgrid indicates that this possibility should be considered. The number of octets used to store the data value in this case would be the absolute value of the negative value in mapgrid.</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2001-06-28 Gilbert Initial 2007-08-16 Vuong Added GDT 3.204 Curvilinear Orthogonal Grid 2008-07-08 Vuong Added GDT 3.32768 Rotate Lat/Lon E-grid (Arakawa) 2009-01-14 Vuong Changed structure name template to gtemplate 2010-05-11 Vuong Added GDT 3.32769 Rotate Lat/Lon Non-E Staggered grid (Arakawa) 2013-08-06 Vuong Added GDT 3.4, 3.5, 3.12, 3.101, 3.140 2022-10-16 Hartnett Added <b>g2c_get_grid_template()</b>. 2025-01-06 Stahl Added GDT 3.13, 3.23, 3.33, 3.61, 3.62, 3.63, 3.150</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2001-06-28</p>
<p>Definition in file <b>gridtemplates.c</b>.</p> <h2>Function Documentation</h2> <h3><b>gtemplate</b> * extgridtemplate (<b>g2int</b> number, <b>g2int</b> * template)</h3>
<p>This subroutine generates the remaining octet map for a given Grid Definition Template, if required. Some Templates can vary depending on data values given in an earlier part of the Template, and it is necessary to know some of the earlier entry values to generate the full octet map of the Template.</p>

<p>This function allocates memory for the extension. The pointer ext in the gtemplate struct must be freed to prevent memory leaks.</p>

<p><b>Parameters</b></p>
<p><i>number</i> The number of the Grid Definition Template that is being requested.
<br/>
<i>template</i> The grid definition template array.</p>
<p><b>Returns</b></p>
<p>Pointer to the returned template struct. Returns NULL pointer, if template not found.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2000-05-09</p>
<p>Definition at line <b>241</b> of file <b>gridtemplates.c</b>.</p>
<p>References <b>getgridindex()</b>, and <b>getgridtemplate()</b>.</p>
<p>Referenced by <b>g2_addgrid()</b>, <b>g2_unpack3()</b>, and <b>g2c_get_grid_template_extension()</b>.</p> <h3>int g2c_get_gdt_len (int grid_template_num, int * maplen)</h3>
<p>Get initial length (number of entries) in static part of Grid Definition Template.</p>
<p><b>Parameters</b></p>
<p><i>grid_template_num</i> The Grid template number.
<br/>
<i>maplen</i> Pointer that gets the length of the map. Ignored if NULL.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_ENOTEMPLATE</b> Template not found.</li>
</ul> <p><b>Author</b></p>
<p>Alyson Stahl</p>
<p><b>Date</b></p>
<p>01/21/25</p>
<p>Definition at line <b>433</b> of file <b>gridtemplates.c</b>.</p>
<p>References <b>G2C_ENOTEMPLATE</b>, <b>G2C_MAX_GDS_TEMPLATE</b>, <b>G2C_NOERROR</b>, and <b>templatesgrid</b>.</p> <h3>int g2c_get_grid_template (int grid_template_num, int * maplen, int * map, int * needext)</h3>
<p>Get grid template information. The grid template consists of a template map, its length, and, for some templates, an extra extension map, and its length. If an extension is needed, use <b>g2c_get_grid_template_extension()</b> to get it.</p>

<p><b>Parameters</b></p>
<p><i>grid_template_num</i> The grid template number.
<br/>
<i>maplen</i> Pointer that gets the length of the map. Ignored if NULL.
<br/>
<i>map</i> Pointer that gets the map as an array of int. Memory must be allocated by caller. Ignored if NULL.
<br/>
<i>needext</i> Pointer that a non-zero value if an extension to this template is needed. Ignored if NULL.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_ENOTEMPLATE</b> Template not found.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>10/16/22</p>
<p>Definition at line <b>391</b> of file <b>gridtemplates.c</b>.</p>
<p>References <b>G2C_ENOTEMPLATE</b>, <b>G2C_MAX_GDS_TEMPLATE</b>, <b>G2C_NOERROR</b>, and <b>templatesgrid</b>.</p>
<p>Referenced by <b>g2c_rw_section3_metadata()</b>.</p> <h3>int g2c_get_grid_template_extension (int grid_template_num, int * template, int * extlen, int * ext)</h3>
<p>Get grid template extension information.</p>
<p><b>Parameters</b></p>
<p><i>grid_template_num</i> The grid template number.
<br/>
<i>template</i> Pointer to array that contains the template values.
<br/>
<i>extlen</i> Pointer that gets the length of the extension. Ignored if NULL.
<br/>
<i>ext</i> Pointer that gets template extension array, if there is one. Memory must be allocated by the caller. Ignored if NULL.</p>
<p><b>Returns</b></p> <ul> <li><b>G2C_NOERROR</b> No error.</li> <li><b>G2C_EINVAL</b> Invalid input.</li> <li><b>G2C_ENOTEMPLATE</b> Template not found.</li> <li><b>G2C_ENOMEM</b> Out of memory.</li>
</ul> <p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>10/16/22</p>
<p>Definition at line <b>316</b> of file <b>gridtemplates.c</b>.</p>
<p>References <b>gtemplate::ext</b>, <b>extgridtemplate()</b>, <b>gtemplate::extlen</b>, <b>G2C_EINVAL</b>, <b>G2C_ENOMEM</b>, <b>G2C_ENOTEMPLATE</b>, <b>G2C_MAX_GDS_TEMPLATE</b>, <b>G2C_NOERROR</b>, and <b>templatesgrid</b>.</p> <h3><b>g2int</b> getgridindex (<b>g2int</b> number) [static]</h3>
<p>This function returns the index of specified Grid Definition Template in array templates for [Section 3 - the Grid Definition Section (GDS)](https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_sect3.shtml).</p>
<p><b>Parameters</b></p>
<p><i>number</i> The number of the Grid Definition Template being requested.</p>
<p><b>Returns</b></p>
<p>Index of the Grid Definition Template(GDT) in array templates, if template exists. -1, otherwise.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2001-06-28</p>
<p>Definition at line <b>155</b> of file <b>gridtemplates.c</b>.</p>
<p>References <b>G2C_MAX_GDS_TEMPLATE</b>, <b>getgridindex()</b>, and <b>templatesgrid</b>.</p>
<p>Referenced by <b>extgridtemplate()</b>, <b>getgridindex()</b>, and <b>getgridtemplate()</b>.</p> <h3><b>gtemplate</b> * getgridtemplate (<b>g2int</b> number)</h3>
<p>This subroutine returns grid template information for a specified Grid Definition Template for [Section 3 - the Grid Definition Section (GDS)](https://www.nco.ncep.noaa.gov/pmb/docs/grib2/grib2_doc/grib2_sect3.shtml). The number of entries in the template is returned along with a map of the number of octets occupied by each entry. Also, a flag is returned to indicate whether the template would need to be extended.</p>

<p>This function allocates storage for the template. The returned pointer must be freed by the caller.</p>

<p><b>Parameters</b></p>
<p><i>number</i> The number of the Grid Definition Template that is being requested.</p>
<p><b>Returns</b></p>
<p>Pointer to the returned template struct (must be freed by caller). Returns NULL pointer, if template not found.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2000-05-09</p>
<p>Definition at line <b>193</b> of file <b>gridtemplates.c</b>.</p>
<p>References <b>getgridindex()</b>, and <b>templatesgrid</b>.</p>
<p>Referenced by <b>extgridtemplate()</b>, <b>g2_addgrid()</b>, and <b>g2_unpack3()</b>.</p> <h2>Variable Documentation</h2> <h3>const struct gridtemplate templatesgrid[<b>G2C_MAX_GDS_TEMPLATE</b>] [static]</h3>
<p>Templates grid.</p>
<p>Definition at line <b>58</b> of file <b>gridtemplates.c</b>.</p>
<p>Referenced by <b>g2c_get_gdt_len()</b>, <b>g2c_get_grid_template()</b>, <b>g2c_get_grid_template_extension()</b>, <b>getgridindex()</b>, and <b>getgridtemplate()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
