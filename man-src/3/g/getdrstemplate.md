---
title: "getdrstemplate(3)"
name: "getdrstemplate"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdrstemplate/"
description: "drstemplates.c – Functions, Structures, and Data for Data Representation Templates (DRT)."
---

<p>drstemplates.c – Functions, Structures, and Data for Data Representation Templates (DRT).</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'</code></pre><h3>Functions</h3><p>gtemplate * extdrstemplate (g2int number, g2int *list) This subroutine generates the remaining octet map for a given Data Representation Template, if required. int g2c_get_drs_template (int drs_template_num, int *maplen, int *map, int *needext) Get DRS template information. static g2int getdrsindex (g2int number) This function returns the index of specified Data Representation Template. gtemplate * getdrstemplate (g2int number) This subroutine returns DRS template information for a specified Data Representation Template.</p><h3>Variables</h3><p>static const struct drstemplate templatesdrs [G2C_MAX_DRS_TEMPLATE] Stuct holding data for GRIB2 Data Representation Section (DRS) template.</p><h2>Detailed Description</h2>
<p>Functions, Structures, and Data for Data Representation Templates (DRT).</p>
<p>Each Template has three parts:</p>
<dl> 
<dt>1.</dt> 
<dd>The number of entries in the template (mapdrslen).</dd> 
<dt>2.</dt> 
<dd>A map of the template (mapdrs), which contains the number of octets in which to pack each of the template values.</dd> 
<dt>3.</dt> 
<dd>A logical value (needext) that indicates whether the Template needs to be extended. In some cases the number of entries in a template can vary depending upon values specified in the &quot;static&quot; part of the template. (See Template 5.1 as an example.)</dd>
</dl>
<p><b>Note</b></p>
<p>Array mapdrs contains the number of octets in which the corresponding template values will be stored. A negative value in mapdrs is used to indicate that the corresponding template entry can contain negative values. This information is used later when packing (or unpacking) the template data values. Negative data values in GRIB are stored with the left most bit set to one, and a negative number of octets value in mapdrs indicates that this possibility should be considered. The number of octets used to store the data value in this case would be the absolute value of the negative value in mapdrs.</p> <h3>Program History Log</h3>
<p>Date Programmer Comments 2001-06-28 Gilbert Initial 2009-01-14 Vuong Changed structure name template to gtemplate 2022-10-18 Hartnett Added <b>g2c_get_drs_template()</b>. 2023-09-08 Engle Added template 5.42. 2025-01-06 Stahl Added template 5.53</p>

<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2001-06-28</p>
<p>Definition in file <b>drstemplates.c</b>.</p> <h2>Function Documentation</h2> <h3><b>gtemplate</b> * extdrstemplate (<b>g2int</b> number, <b>g2int</b> * list)</h3>
<p>This subroutine generates the remaining octet map for a given Data Representation Template, if required. Some Templates can vary depending on data values given in an earlier part of the Template, and it is necessary to know some of the earlier entry values to generate the full octet map of the Template.</p>

<p><b>Parameters</b></p>
<p><i>number</i> The number of the Data Representation Template that is being requested.
<br/>
<i>list</i> The list of values for each entry in the the Data Representation Template.</p>
<p><b>Returns</b></p>
<p>Pointer to the returned template struct. Returns NULL pointer, if template not found.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2000-05-11</p>
<p>Definition at line <b>218</b> of file <b>drstemplates.c</b>.</p>
<p>References <b>getdrsindex()</b>, and <b>getdrstemplate()</b>.</p>
<p>Referenced by <b>g2_unpack5()</b>.</p> <h3>int g2c_get_drs_template (int drs_template_num, int * maplen, int * map, int * needext)</h3>
<p>Get DRS template information. The DRS template consists of a template map, and its length. There are no supported DRS templates with extensions.</p>

<p><b>Parameters</b></p>
<p><i>drs_template_num</i> The DRS template number.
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
<p>10/18/22</p>
<p>Definition at line <b>266</b> of file <b>drstemplates.c</b>.</p>
<p>References <b>G2C_ENOTEMPLATE</b>, <b>G2C_MAX_DRS_TEMPLATE</b>, <b>G2C_NOERROR</b>, and <b>templatesdrs</b>.</p>
<p>Referenced by <b>g2c_rw_section5_metadata()</b>.</p> <h3><b>g2int</b> getdrsindex (<b>g2int</b> number) [static]</h3>
<p>This function returns the index of specified Data Representation Template.</p>
<p><b>Parameters</b></p>
<p><i>number</i> The number of the Data Representation Template that is being requested.</p>
<p><b>Returns</b></p>
<p>Index of the DRT in array gtemplates, if it exists. -1, otherwise.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2001-06-28</p>
<p>Definition at line <b>140</b> of file <b>drstemplates.c</b>.</p>
<p>References <b>G2C_MAX_DRS_TEMPLATE</b>, <b>getdrsindex()</b>, and <b>templatesdrs</b>.</p>
<p>Referenced by <b>extdrstemplate()</b>, <b>getdrsindex()</b>, and <b>getdrstemplate()</b>.</p> <h3><b>gtemplate</b> * getdrstemplate (<b>g2int</b> number)</h3>
<p>This subroutine returns DRS template information for a specified Data Representation Template. The number of entries in the template is returned along with a map of the number of octets occupied by each entry. Also, a flag is returned to indicate whether the template would need to be extended.</p>

<p><b>Parameters</b></p>
<p><i>number</i> The number of the Data Representation Template that is being requested.</p>
<p><b>Returns</b></p>
<p>Pointer to the returned template struct. Returns NULL if template not found.</p>
<p><b>Author</b></p>
<p>Stephen Gilbert</p>
<p><b>Date</b></p>
<p>2000-05-11</p>
<p>Definition at line <b>172</b> of file <b>drstemplates.c</b>.</p>
<p>References <b>getdrsindex()</b>, and <b>templatesdrs</b>.</p>
<p>Referenced by <b>extdrstemplate()</b>, <b>g2_addfield()</b>, and <b>g2_unpack5()</b>.</p> <h2>Variable Documentation</h2> <h3>const struct drstemplate templatesdrs[<b>G2C_MAX_DRS_TEMPLATE</b>] [static]</h3>
<p>Stuct holding data for GRIB2 Data Representation Section (DRS) template.</p>
<p>Definition at line <b>54</b> of file <b>drstemplates.c</b>.</p>
<p>Referenced by <b>g2c_get_drs_template()</b>, <b>getdrsindex()</b>, and <b>getdrstemplate()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
